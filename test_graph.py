from orchestration.graph import graph

alert = """
Payment API latency increased to 5 seconds.
Database connection timeout detected.
Payment processing is failing.
"""

result = graph.invoke({
    "alert": alert
})

# print("\n========== SUPERVISOR ==========")
# print(result["selected_agents"])

# print("\n========== LOG ANALYST ==========")
# print(result["log_findings"])

# print("\n========== RUNBOOK AGENT ==========")
# print(result["runbook_findings"])

# print("\n========== HISTORY AGENT ==========")
# print(result["history_findings"])

print("\n========== ROOT CAUSE ANALYSIS ==========")

print(result["rca_report"])