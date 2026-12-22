import os
from dotenv import load_dotenv
from langsmith import traceable
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# Load OPENAI_API_KEY and LANGSMITH_API_KEY from .env file
load_dotenv()

# Enable LangSmith tracing (make sure LANGSMITH_API_KEY is valid in your .env)
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "RAG"
os.environ["LANGSMITH_ENDPOINT"] = "https://aws.api.smith.langchain.com"


@traceable(name="First_RAG_Pipeline")
def run_rag(question: str):
    # Step 1: Load Text Document
    loader = TextLoader("Sports.txt")
    document = loader.load()

    # Step 2: Split Document into Chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(document)

    # Step 3: Create Embeddings
    embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

    # Step 4: Store in FAISS Vector Store
    vectorstore = FAISS.from_documents(chunks, embedding)

    # Step 5: Retrieve Relevant Chunks & Generate Answer with LLM
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    relevant_docs = retriever.invoke(question)

    # Combine the retrieved chunks into a single context string
    context = "\n\n".join(doc.page_content for doc in relevant_docs)

    # Build the prompt
    prompt = ChatPromptTemplate.from_template(
        """Answer the question using only the context below.
If the answer is not in the context, say "I don't know based on the provided document."

Context:
{context}

Question: {question}
"""
    )

    # Call OpenAI LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    chain = prompt | llm
    response = chain.invoke({"context": context, "question": question})
    return response.content

if __name__ == "__main__":
    question = "Who won India's first individual Olympic gold medal and in which year?"
    answer = run_rag(question)
    print("Answer:", answer)