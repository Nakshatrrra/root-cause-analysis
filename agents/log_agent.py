import json
from pathlib import Path
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

def analyze_logs(alert):

    path = Path(__file__).resolve().parents[1] / "data" / "logs.json"

    with open(path) as file:
        logs = json.load(file)

    prompt = f"""
    You are a Log Analyst Agent.

    Analyze the following incident:
    {alert}

    Application logs:
    {logs}

    Identify:
    1. Important errors
    2. Suspicious patterns
    3. Possible technical causes

    Return concise findings.
    """

    response = llm.invoke(prompt)

    return response.content