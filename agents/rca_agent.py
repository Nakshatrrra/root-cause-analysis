
from pydantic import BaseModel, Field
from typing import List
from langchain_ollama import ChatOllama


class RCAReport(BaseModel):
    root_cause: str
    supporting_evidence: List[str]
    recommended_actions: List[str]
    confidence: int = Field(ge=0, le=100)


llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0
)

structured_llm = llm.with_structured_output(RCAReport)


def analyze_root_cause(state):

    
    prompt = f"""
You are a senior Site Reliability Engineer performing Root Cause Analysis.

ALERT:
{state['alert']}

LOG FINDINGS:
{state['log_findings']}

RUNBOOK FINDINGS:
{state['runbook_findings']}

HISTORICAL INCIDENTS:
{state['history_findings']}

IMPORTANT DISTINCTIONS:

- Symptoms are not root causes.
- "Payment processing failed" is a symptom.
- "Database connection pool exhausted" is a possible root cause.
- Historical incidents are supporting context, not proof.
- Recommendations must come from available runbooks.
- Never invent technical evidence.

Your tasks:

1. Identify the most likely underlying technical cause.
2. Explain the causal relationship between the evidence and the failure.
3. List only evidence found in the agent outputs.
4. Recommend actions supported by the runbooks.
5. If evidence is insufficient, explicitly mention it.
6. Assign a confidence score between 0 and 100.

Do not confuse the incident symptom with its root cause.

Return a structured RCA report.
"""

    result = structured_llm.invoke(prompt)

    return result
