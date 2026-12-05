from agents.log_agent import analyze_logs
from agents.runbook_agent import analyze_runbooks

alert = """
Payment API latency increased to 5 seconds.
Database connection timeout detected.
"""

log_findings = analyze_logs(alert)

runbook_findings = analyze_runbooks(
    alert,
    log_findings
)

print("\n--- RUNBOOK AGENT FINDINGS ---\n")
print(runbook_findings)
