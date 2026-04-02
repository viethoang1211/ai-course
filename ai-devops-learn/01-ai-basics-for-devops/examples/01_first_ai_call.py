"""
Module 01 - Example 1: First AI Call for DevOps
================================================
Make your first AI call with real DevOps data — analyzing a server health
check that reports CPU, memory, and disk utilisation.

Pain Point Solved: "I want to use AI in my DevOps workflow but where do I start"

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
# STEP 1: Simulate a server health check output
# ============================================================

HEALTH_CHECK_OUTPUT = """
=== Server: web-prod-01 ===
Timestamp : 2026-03-28 14:32:00 UTC
Uptime    : 47 days 3 hours
CPU Usage : 87%  (8 cores)
Memory    : 14.2 / 16.0 GB used (88.7%)
Disk /    : 42.1 / 50.0 GB used (84.2%)
Disk /data: 189.3 / 200.0 GB used (94.6%)
Load Avg  : 6.8  5.4  4.1
Open FDs  : 48231 / 65536
Network   : RX 320 MB/s  TX 280 MB/s
Swap      : 1.8 / 4.0 GB used (45.0%)
"""

# ============================================================
# STEP 2: Ask the AI to analyze the health check
# ============================================================

def analyze_health_check(health_output: str) -> str:
    """Send the health check to AI for analysis."""
    messages = [
        {"role": "system", "content": (
            "You are a senior DevOps engineer. Analyse the server health check "
            "output and list any concerns, ordered by severity. Be concise."
        )},
        {"role": "user", "content": f"Analyse this server health check:\n{health_output}"},
    ]

    response = get_response(
        mock_file="01-ai-basics-for-devops/examples/mock_data/01_first_ai_call_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=512,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 01 · Example 1: First AI Call for DevOps")
    print("=" * 60)

    print("\n📋 Server Health Check Output:")
    print(HEALTH_CHECK_OUTPUT)

    print("🤖 AI Analysis:")
    result = analyze_health_check(HEALTH_CHECK_OUTPUT)
    print(result)

    print("\n✅ Module 01 Example 1 complete!")
