from agents.log_agent import analyze_logs

alert = """
Payment API latency increased to 5 seconds.
Database connection timeout detected.
"""

result = analyze_logs(alert)

print("\n--- LOG ANALYST FINDINGS ---\n")
print(result)