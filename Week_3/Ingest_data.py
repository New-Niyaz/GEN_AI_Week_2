import json
import os
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_neo4j import Neo4jGraph

load_dotenv()

DATA_FILE = os.path.join("data", "tn_schemes.json")
FAISS_DIR = "faiss_index"


def main():
    # 1. Load scraped JSON data
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    full_text = raw_data.get("full_text", "").strip()
    if not full_text:
        raise ValueError("No text found in data/tn_schemes.json")

    docs = [
        Document(
            page_content=full_text,
            metadata={"source": raw_data.get("source_url", "")},
        )
    ]

    # 2. Split into chunks (500 / 50 keeps scheme details intact)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = splitter.split_documents(docs)
    print(f"Created {len(chunks)} text chunks.")

    # 3. Embed & Store in FAISS (Vector DB)
    print("Building FAISS vector store...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(FAISS_DIR)
    print(f"FAISS index saved to ./{FAISS_DIR}/")

    # 4. Extract Knowledge Graph & Store in Neo4j
    print("Connecting to Neo4j...")
    graph = Neo4jGraph(
        url=os.getenv("NEO4J_URI"),
        username=os.getenv("NEO4J_USERNAME"),
        password=os.getenv("NEO4J_PASSWORD"),
        database=os.getenv("NEO4J_DATABASE", "3938c71e"),
    )

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    llm_transformer = LLMGraphTransformer(
        llm=llm,
        allowed_nodes=["Scheme", "Department", "Beneficiary", "Benefit", "Eligibility"],
        allowed_relationships=[
            "OFFERED_BY",
            "FOR_BENEFICIARY",
            "PROVIDES_BENEFIT",
            "REQUIRES_ELIGIBILITY",
        ],
    )

    print("Extracting entities and relationships with LLM...")
    graph_documents = llm_transformer.convert_to_graph_documents(chunks)

    print("Writing graph documents to Neo4j...")
    graph.add_graph_documents(graph_documents, include_source=True)
    print("Done! Knowledge Graph loaded into Neo4j.")


if __name__ == "__main__":
    main()