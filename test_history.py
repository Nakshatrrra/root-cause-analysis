from agents.history_agent import analyze_history

alert = """
Payment API latency increased to 5 seconds.
Database connection timeout detected.
"""

result = analyze_history(alert)

print("\n--- PAST INCIDENT FINDINGS ---\n")
print(result)