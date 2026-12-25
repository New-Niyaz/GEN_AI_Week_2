import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
# Verify the API key is set in the environment (never hard-code it)

load_dotenv()
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

# Initialize the model
# temperature=0 gives the most consistent/deterministic output across runs
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = (
    "Give me exactly 5 healthy breakfast ideas. "
    "Here, 'healthy' means high in protein and fiber, low in added sugar, "
    "and under 450 calories. "
    "Format: numbered list (1 to 5), one line each, no preamble, no closing text."
)

# invoke() returns an AIMessage object, NOT a plain string
response = llm.invoke(prompt)

# --- Experiment: Uncomment the line below once to see the full AIMessage object ---
# print(response)

# Print ONLY the text content of the reply
print(response.content)