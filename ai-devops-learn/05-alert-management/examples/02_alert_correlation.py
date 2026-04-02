"""
Module 05 - Example 2: Alert Correlation
=========================================
Group related alerts into incidents — reducing noise from dozens of
individual alerts into one coherent incident picture.

Pain Point Solved: "One failure triggers 20 alerts — which ones are actually the same problem?"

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
# STEP 1: Simulated alert burst (one root cause, many symptoms)
# ============================================================

ALERT_BURST = [
    {"ts": "14:20:00", "id": "A1", "svc": "api-gateway",     "msg": "5xx rate > 5% on /api/v2/*"},
    {"ts": "14:20:05", "id": "A2", "svc": "user-service",     "msg": "Connection pool exhausted — 0 available connections"},
    {"ts": "14:20:08", "id": "A3", "svc": "user-service",     "msg": "Pod user-svc-abc OOMKilled"},
    {"ts": "14:20:10", "id": "A4", "svc": "order-service",    "msg": "Timeout calling user-service (30s)"},
    {"ts": "14:20:12", "id": "A5", "svc": "checkout-frontend","msg": "Error rate > 10% on /checkout"},
    {"ts": "14:20:15", "id": "A6", "svc": "user-service",     "msg": "Pod user-svc-def OOMKilled"},
    {"ts": "14:20:18", "id": "A7", "svc": "api-gateway",      "msg": "Circuit breaker OPEN for user-service"},
    {"ts": "14:20:20", "id": "A8", "svc": "notification-svc", "msg": "Failed to fetch user preferences"},
    {"ts": "14:20:25", "id": "A9", "svc": "user-service",     "msg": "0/3 replicas available"},
    {"ts": "14:20:30", "id": "A10","svc": "monitoring",       "msg": "SLO burn rate critical: user-service availability"},
]


# ============================================================
# STEP 2: Correlate alerts into incidents
# ============================================================

def correlate_alerts(alerts: list) -> str:
    """Use AI to group alerts into correlated incidents."""
    alerts_text = json.dumps(alerts, indent=2)

    messages = [
        {"role": "system", "content": (
            "You are an alert correlation engine. Given a burst of alerts, "
            "group them into INCIDENTS:\n\n"
            "For each incident group:\n"
            "1. **Incident Title**: descriptive name\n"
            "2. **Root Alert**: the alert most likely to be the root cause\n"
            "3. **Symptom Alerts**: alerts that are downstream effects\n"
            "4. **Correlation Reason**: why these alerts belong together\n"
            "5. **Suggested Root Cause**: what probably went wrong\n"
            "6. **Noise Reduction**: how many alerts does this grouping eliminate?\n\n"
            "Goal: reduce alert count by grouping related alerts.\n"
            "An alert should appear in exactly one group."
        )},
        {"role": "user", "content": f"Correlate these alerts:\n\n{alerts_text}"},
    ]

    response = get_response(
        mock_file="05-alert-management/examples/mock_data/02_alert_correlation_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.1, max_tokens=800,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 05 · Example 2: Alert Correlation")
    print("=" * 60)

    print(f"\n🚨 Alert burst: {len(ALERT_BURST)} alerts in 30 seconds")
    for a in ALERT_BURST:
        print(f"  [{a['ts']}] {a['id']} ({a['svc']}): {a['msg'][:55]}")

    print("\n🔗 AI Alert Correlation:")
    result = correlate_alerts(ALERT_BURST)
    print(result)

    print("\n✅ Module 05 Example 2 complete!")
