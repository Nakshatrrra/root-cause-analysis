
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from agents.log_agent import analyze_logs
from agents.runbook_agent import analyze_runbooks
from agents.history_agent import analyze_history
from agents.rca_agent import analyze_root_cause


class IncidentState(TypedDict, total=False):
    alert: str
    selected_agents: list
    log_findings: str
    runbook_findings: str
    history_findings: str
    rca_report: dict


def supervisor(state: IncidentState):
    return {
        "selected_agents": [
            "log_agent",
            "runbook_agent",
            "history_agent"
        ]
    }


def log_node(state: IncidentState):
    return {
        "log_findings": analyze_logs(state["alert"])
    }


def runbook_node(state: IncidentState):
    return {
        "runbook_findings": analyze_runbooks(state["alert"])
    }


def history_node(state: IncidentState):
    return {
        "history_findings": analyze_history(state["alert"])
    }
    
def rca_node(state: IncidentState):

    report = analyze_root_cause(state)

    return {
        "rca_report": report.model_dump()
    }

builder = StateGraph(IncidentState)

builder.add_node("supervisor", supervisor)
builder.add_node("log_agent", log_node)
builder.add_node("runbook_agent", runbook_node)
builder.add_node("history_agent", history_node)

builder.add_edge(START, "supervisor")

builder.add_edge(
    "supervisor",
    "log_agent"
)

builder.add_edge(
    "supervisor",
    "runbook_agent"
)

builder.add_edge(
    "supervisor",
    "history_agent"
)

builder.add_node(
    "collect_results",
    lambda state: {}
)

builder.add_node("rca_analyzer", rca_node)

builder.add_edge("log_agent", "collect_results")
builder.add_edge("runbook_agent", "collect_results")
builder.add_edge("history_agent", "collect_results")

builder.add_edge("collect_results", "rca_analyzer")
builder.add_edge("rca_analyzer", END)

graph = builder.compile()
