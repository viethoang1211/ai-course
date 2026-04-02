"""
Module 03 - Example 2: Log-Based Anomaly Detection
====================================================
Combine log frequency analysis with AI to detect anomalous patterns
in log streams — sudden bursts, new error types, or missing heartbeats.

Pain Point Solved: "Anomalies in logs are hard to spot without pattern baselines"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Build a log frequency profile (simple baseline)
# ============================================================

LOG_ENTRIES = [
    {"ts": "09:00:01", "level": "INFO",  "svc": "api",    "msg": "Request handled: GET /health -> 200 (12ms)"},
    {"ts": "09:00:02", "level": "INFO",  "svc": "api",    "msg": "Request handled: POST /order -> 201 (85ms)"},
    {"ts": "09:00:03", "level": "INFO",  "svc": "worker", "msg": "Job completed: order-process (42ms)"},
    {"ts": "09:01:01", "level": "INFO",  "svc": "api",    "msg": "Request handled: GET /health -> 200 (10ms)"},
    {"ts": "09:01:02", "level": "INFO",  "svc": "api",    "msg": "Request handled: GET /products -> 200 (55ms)"},
    {"ts": "09:01:03", "level": "INFO",  "svc": "worker", "msg": "Job completed: inventory-sync (120ms)"},
    # --- anomaly window ---
    {"ts": "09:02:01", "level": "ERROR", "svc": "api",    "msg": "Connection refused: upstream db-primary:5432"},
    {"ts": "09:02:01", "level": "ERROR", "svc": "api",    "msg": "Connection refused: upstream db-primary:5432"},
    {"ts": "09:02:01", "level": "ERROR", "svc": "api",    "msg": "Connection refused: upstream db-primary:5432"},
    {"ts": "09:02:02", "level": "WARN",  "svc": "api",    "msg": "Circuit breaker OPEN for db-primary"},
    {"ts": "09:02:02", "level": "ERROR", "svc": "worker", "msg": "Failed to dequeue job: connection lost"},
    {"ts": "09:02:03", "level": "ERROR", "svc": "api",    "msg": "Request failed: POST /order -> 503 (2ms)"},
    {"ts": "09:02:03", "level": "WARN",  "svc": "api",    "msg": "Fallback: serving cached response for GET /products"},
    # --- partial recovery ---
    {"ts": "09:03:01", "level": "WARN",  "svc": "api",    "msg": "Circuit breaker HALF-OPEN for db-primary"},
    {"ts": "09:03:02", "level": "INFO",  "svc": "api",    "msg": "Connection restored: db-primary:5432"},
    {"ts": "09:03:03", "level": "INFO",  "svc": "worker", "msg": "Job completed: order-process (95ms)"},
    {"ts": "09:04:01", "level": "INFO",  "svc": "api",    "msg": "Request handled: GET /health -> 200 (11ms)"},
]


def compute_frequency_profile(entries):
    """Compute per-minute log-level frequencies."""
    buckets = {}
    for e in entries:
        minute = e["ts"][:5]  # "HH:MM"
        level = e["level"]
        buckets.setdefault(minute, {})
        buckets[minute][level] = buckets[minute].get(level, 0) + 1
    return buckets


# ============================================================
# STEP 2: Ask AI to assess the frequency profile + raw logs
# ============================================================

def detect_log_anomalies(entries, profile):
    """Use AI to find anomalous windows."""
    log_text = "\n".join(
        f"[{e['ts']}] {e['level']:5s} [{e['svc']}] {e['msg']}" for e in entries
    )
    profile_text = json.dumps(profile, indent=2)

    messages = [
        {"role": "system", "content": (
            "You are an SRE log analysis expert. You are given:\n"
            "1. Raw log entries\n"
            "2. A per-minute frequency profile (counts of INFO, WARN, ERROR per minute)\n\n"
            "Identify anomalous time windows and explain:\n"
            "- What changed compared to the baseline minutes\n"
            "- The likely incident timeline (onset → impact → recovery)\n"
            "- Blast radius (which services affected)\n"
            "- Confidence level (high/medium/low)\n"
            "Be concise and actionable."
        )},
        {"role": "user", "content": (
            f"== RAW LOGS ==\n{log_text}\n\n"
            f"== FREQUENCY PROFILE (per minute) ==\n{profile_text}"
        )},
    ]

    response = get_response(
        mock_file="03-anomaly-detection/examples/mock_data/02_log_anomaly_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=700,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 03 · Example 2: Log-Based Anomaly Detection")
    print("=" * 60)

    profile = compute_frequency_profile(LOG_ENTRIES)

    print("\n📈 Per-Minute Frequency Profile:")
    for minute, counts in sorted(profile.items()):
        parts = [f"{lvl}={cnt}" for lvl, cnt in sorted(counts.items())]
        print(f"  {minute}  →  {', '.join(parts)}")

    print("\n🔍 AI Anomaly Assessment:")
    result = detect_log_anomalies(LOG_ENTRIES, profile)
    print(result)

    print("\n✅ Module 03 Example 2 complete!")
