import json
from pathlib import Path
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

def analyze_history(alert):

    path = Path(__file__).resolve().parents[1] / "data" / "incidents.json"

    with open(path) as file:
        incidents = json.load(file)

    prompt = f"""
    You are a Past Incident Agent.

    Current Incident:
    {alert}

    Historical Incidents:
    {json.dumps(incidents, indent=2)}

    Tasks:
    1. Identify similar historical incidents.
    2. Explain why they are relevant.
    3. Return their previous root causes and resolutions.
    4. Do not invent historical incidents.

    Return concise findings.
    """

    response = llm.invoke(prompt)

    return response.content