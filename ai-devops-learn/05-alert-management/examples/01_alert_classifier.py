"""
Module 05 - Example 1: Alert Classifier
========================================
Classify incoming alerts by urgency, category, and ownership so
on-call engineers can prioritize the most important ones first.

Pain Point Solved: "Alert fatigue — too many alerts, hard to know which matter"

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
# STEP 1: Simulated alert stream
# ============================================================

ALERTS = [
    {
        "id": "ALR-001",
        "source": "prometheus",
        "severity": "critical",
        "message": "Pod payment-svc-abc123 CrashLoopBackOff for 10m",
        "labels": {"service": "payment", "namespace": "prod", "cluster": "us-east-1"},
    },
    {
        "id": "ALR-002",
        "source": "cloudwatch",
        "severity": "warning",
        "message": "RDS disk usage at 82% on db-analytics",
        "labels": {"service": "analytics", "env": "prod", "region": "us-east-1"},
    },
    {
        "id": "ALR-003",
        "source": "prometheus",
        "severity": "critical",
        "message": "Node k8s-worker-07 NotReady for 5m",
        "labels": {"cluster": "us-east-1", "node_pool": "general"},
    },
    {
        "id": "ALR-004",
        "source": "sentry",
        "severity": "warning",
        "message": "New unhandled exception in checkout-frontend: TypeError null reference",
        "labels": {"service": "checkout", "env": "prod"},
    },
    {
        "id": "ALR-005",
        "source": "prometheus",
        "severity": "info",
        "message": "Container memory usage > 70% on cache-redis-0",
        "labels": {"service": "cache", "namespace": "prod"},
    },
    {
        "id": "ALR-006",
        "source": "pagerduty",
        "severity": "critical",
        "message": "SSL certificate expires in 3 days for api.example.com",
        "labels": {"domain": "api.example.com", "env": "prod"},
    },
]


# ============================================================
# STEP 2: Classify alerts with AI
# ============================================================

def classify_alerts(alerts: list) -> str:
    """Use AI to classify and prioritize a batch of alerts."""
    alerts_text = json.dumps(alerts, indent=2)

    messages = [
        {"role": "system", "content": (
            "You are an alert triage system for an SRE team. For each alert:\n"
            "1. **Priority**: P1 (act now) / P2 (act within 1h) / P3 (act today) / P4 (informational)\n"
            "2. **Category**: infrastructure / application / security / capacity / reliability\n"
            "3. **Owner**: platform-team / app-team / security-team / dba-team\n"
            "4. **Action**: one-line recommended action\n"
            "5. **Noise?**: flag if this is likely a false positive or non-actionable\n\n"
            "Sort output by priority (P1 first). Output as a structured list."
        )},
        {"role": "user", "content": f"Classify these alerts:\n\n{alerts_text}"},
    ]

    response = get_response(
        mock_file="05-alert-management/examples/mock_data/01_alert_classifier_response.json",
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
    print("Module 05 · Example 1: Alert Classifier")
    print("=" * 60)

    print(f"\n🚨 Incoming alerts: {len(ALERTS)}")
    for a in ALERTS:
        print(f"  [{a['severity']:8s}] {a['id']}: {a['message'][:60]}")

    print("\n🏷️  AI Classification:")
    result = classify_alerts(ALERTS)
    print(result)

    print("\n✅ Module 05 Example 1 complete!")
