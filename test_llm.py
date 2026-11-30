from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

response = llm.invoke(
    "Explain database connection pool exhaustion in 2 lines."
)

print(response.content)