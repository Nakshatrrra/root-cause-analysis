import json
from pathlib import Path
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

def analyze_runbooks(alert, log_findings=""):

    path = Path(__file__).resolve().parents[1] / "data" / "runbooks.json"

    with open(path) as file:
        runbooks = json.load(file)

    prompt = f"""
You are a Runbook Agent.

Your job is to retrieve relevant troubleshooting steps.

Incident:
{alert}

Log Analyst Findings:
{log_findings}

Available Runbooks:
{json.dumps(runbooks, indent=2)}

Instructions:
1. Identify the matching runbook.
2. Return ONLY troubleshooting steps present in that runbook.
3. Do not invent recommendations.
4. If no matching runbook exists, say "No matching runbook found".
5. Keep the response concise.

Return:
Matching Runbook:
Relevant Steps:
"""
    response = llm.invoke(prompt)

    return response.content