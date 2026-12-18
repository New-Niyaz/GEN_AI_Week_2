import time
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
    "Name the Largest Country in the World.",
    "Explain what an API is in two simple sentences.",
    "Write a detailed 5-step guide for a beginner to build a simple Python REST API using FastAPI, including code snippets for each step.",
]

for i, prompt in enumerate(prompts, start=1):
    print(f"\n--- Run {i} ---")
    print(f"Prompt: {prompt}")

    start = time.perf_counter()
    response = llm.invoke(prompt)
    latency = time.perf_counter() - start

    usage = response.usage_metadata or {}
    in_tok = usage.get("input_tokens", 0)
    out_tok = usage.get("output_tokens", 0)
    total_tok = usage.get("total_tokens", 0)

    print(f"Answer:\n{response.content}")
    print(f"\n[Latency: {latency:.2f}s | Input: {in_tok} | Output: {out_tok} | Total tokens: {total_tok}]")