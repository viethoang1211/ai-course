"""
Module 02 - Example 1: AI Log Parser
=====================================
Use AI to parse and summarise messy, unstructured log files — extracting
errors, warnings, and notable events into a structured report.

Pain Point Solved: "Searching through thousands of log lines for issues is painful"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Simulate a noisy application log
# ============================================================

SAMPLE_LOGS = """
2026-03-28 10:00:01 INFO  [main] Application started on port 8080
2026-03-28 10:00:02 INFO  [http] Listening on 0.0.0.0:8080
2026-03-28 10:01:15 INFO  [http] GET /api/health 200 2ms
2026-03-28 10:02:33 WARN  [pool] Connection pool nearing limit: 45/50
2026-03-28 10:02:45 INFO  [http] POST /api/orders 201 85ms
2026-03-28 10:03:01 WARN  [pool] Connection pool nearing limit: 48/50
2026-03-28 10:03:12 ERROR [pool] Connection pool exhausted — request queued
2026-03-28 10:03:12 ERROR [http] POST /api/orders 503 5002ms  timeout
2026-03-28 10:03:15 ERROR [pool] Connection pool exhausted — request queued
2026-03-28 10:03:15 ERROR [http] GET /api/products 503 5001ms  timeout
2026-03-28 10:03:30 INFO  [pool] Connection returned, pool: 49/50
2026-03-28 10:03:31 WARN  [gc] Major GC pause: 320ms
2026-03-28 10:04:00 INFO  [http] GET /api/health 200 3ms
2026-03-28 10:04:10 ERROR [db] Slow query detected: SELECT * FROM orders WHERE ... (2340ms)
2026-03-28 10:04:15 WARN  [pool] Connection pool nearing limit: 47/50
2026-03-28 10:05:00 INFO  [scheduler] Running cleanup job
2026-03-28 10:05:01 INFO  [http] GET /api/health 200 2ms
2026-03-28 10:05:22 ERROR [auth] JWT validation failed for user_id=4521 — token expired
2026-03-28 10:06:00 INFO  [http] GET /api/health 200 1ms
""".strip()

# ============================================================
# STEP 2: Ask AI to parse and summarise the logs
# ============================================================

def parse_logs(log_text: str) -> str:
    """Send raw logs to AI for structured analysis."""
    messages = [
        {"role": "system", "content": (
            "You are a log analysis expert. Given raw application logs, produce a "
            "structured summary:\n"
            "1. CRITICAL ISSUES (errors that need immediate attention)\n"
            "2. WARNINGS (potential problems)\n"
            "3. TIMELINE (key events in order)\n"
            "4. RECOMMENDATIONS (what to investigate next)\n"
            "Be concise. Use bullet points."
        )},
        {"role": "user", "content": f"Analyse these logs:\n\n{log_text}"},
    ]

    response = get_response(
        mock_file="02-log-analysis/examples/mock_data/01_log_parser_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=800,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 02 · Example 1: AI Log Parser")
    print("=" * 60)

    print(f"\n📄 Raw Logs ({SAMPLE_LOGS.count(chr(10)) + 1} lines):")
    for line in SAMPLE_LOGS.split("\n")[:5]:
        print(f"  {line}")
    print("  ...")

    print("\n🤖 AI Log Analysis:")
    result = parse_logs(SAMPLE_LOGS)
    print(result)

    print("\n✅ Module 02 Example 1 complete!")
