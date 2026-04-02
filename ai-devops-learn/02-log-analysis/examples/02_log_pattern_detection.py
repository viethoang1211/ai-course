"""
Module 02 - Example 2: Log Pattern Detection
=============================================
Detect recurring patterns, anomalies, and correlations across log entries
using AI — finding the signal in the noise.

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
# STEP 1: Simulate a larger set of logs with hidden patterns
# ============================================================

LOGS_WITH_PATTERNS = """
2026-03-28 08:00:00 INFO  [cron] Daily backup started
2026-03-28 08:02:30 INFO  [cron] Backup completed: 2.3 GB
2026-03-28 08:15:00 ERROR [app] OOM killed: worker-3 (RSS 2.1 GB)
2026-03-28 08:15:05 INFO  [app] Restarting worker-3
2026-03-28 09:15:00 ERROR [app] OOM killed: worker-1 (RSS 2.0 GB)
2026-03-28 09:15:04 INFO  [app] Restarting worker-1
2026-03-28 10:00:00 INFO  [deploy] Deployment v2.4.1 started
2026-03-28 10:01:00 INFO  [deploy] Rolling update: 1/4 pods
2026-03-28 10:02:00 INFO  [deploy] Rolling update: 2/4 pods
2026-03-28 10:03:00 WARN  [http] Latency spike: p99=1200ms (baseline 80ms)
2026-03-28 10:03:30 ERROR [http] 5xx rate: 12% (threshold 1%)
2026-03-28 10:04:00 INFO  [deploy] Rolling update: 3/4 pods
2026-03-28 10:04:30 WARN  [http] Latency spike: p99=950ms
2026-03-28 10:05:00 INFO  [deploy] Rolling update: 4/4 pods
2026-03-28 10:06:00 INFO  [http] Latency normalised: p99=90ms
2026-03-28 10:15:00 ERROR [app] OOM killed: worker-2 (RSS 2.2 GB)
2026-03-28 10:15:05 INFO  [app] Restarting worker-2
2026-03-28 11:15:00 ERROR [app] OOM killed: worker-4 (RSS 2.0 GB)
2026-03-28 11:15:04 INFO  [app] Restarting worker-4
""".strip()

# ============================================================
# STEP 2: Ask AI to detect patterns
# ============================================================

def detect_patterns(log_text: str) -> str:
    """Use AI to find recurring patterns and correlations in logs."""
    messages = [
        {"role": "system", "content": (
            "You are a log analysis expert specialised in pattern detection. "
            "Given application logs, identify:\n"
            "1. RECURRING PATTERNS (events that repeat on a schedule or trigger)\n"
            "2. CORRELATIONS (events that happen together)\n"
            "3. ANOMALIES (unusual events)\n"
            "4. ROOT CAUSE HYPOTHESIS (what might explain the patterns)\n"
            "Be specific — cite timestamps and log entries as evidence."
        )},
        {"role": "user", "content": f"Detect patterns in these logs:\n\n{log_text}"},
    ]

    response = get_response(
        mock_file="02-log-analysis/examples/mock_data/02_log_pattern_detection_response.json",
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
    print("Module 02 · Example 2: Log Pattern Detection")
    print("=" * 60)

    print(f"\n📄 Logs with hidden patterns ({LOGS_WITH_PATTERNS.count(chr(10)) + 1} lines):")
    for line in LOGS_WITH_PATTERNS.split("\n")[:6]:
        print(f"  {line}")
    print("  ...")

    print("\n🔍 AI Pattern Detection:")
    result = detect_patterns(LOGS_WITH_PATTERNS)
    print(result)

    print("\n✅ Module 02 Example 2 complete!")
