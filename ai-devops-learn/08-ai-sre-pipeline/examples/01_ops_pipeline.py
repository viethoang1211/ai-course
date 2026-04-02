"""
Module 08 - Example 1: Ops Pipeline
====================================
Chain multiple AI-powered DevOps tools into a single pipeline:
detect → classify → diagnose → recommend — processing incidents end-to-end.

Pain Point Solved: "Each tool works in isolation — no connected flow from alert to resolution"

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
# STEP 1: Raw incident input
# ============================================================

RAW_INCIDENT = {
    "alerts": [
        {"ts": "15:30", "msg": "payment-api: error rate 18%", "severity": "critical"},
        {"ts": "15:30", "msg": "payment-api: p99 latency 4.2s", "severity": "critical"},
        {"ts": "15:31", "msg": "order-service: timeout to payment-api", "severity": "warning"},
        {"ts": "15:31", "msg": "checkout-frontend: 503 errors", "severity": "warning"},
    ],
    "logs": (
        "[15:29:55] ERROR [payment-api] ConnectionPool: all connections busy (max=50)\n"
        "[15:29:56] ERROR [payment-api] Unable to acquire DB connection within 5s\n"
        "[15:29:57] WARN  [payment-api] Falling back to read replica\n"
        "[15:30:01] ERROR [payment-api] Read replica also saturated\n"
        "[15:30:05] INFO  [payment-api] Recent deploy: v5.1.0 (15:25)\n"
    ),
    "environment": "Kubernetes / AWS / PostgreSQL RDS",
}

# ============================================================
# STEP 2: Pipeline stages
# ============================================================

def stage_classify(incident: dict) -> str:
    """Stage 1: Classify the incident type and severity."""
    messages = [
        {"role": "system", "content": (
            "You are stage 1 of an ops pipeline. Classify the incident:\n"
            "- Type: infrastructure / application / database / network\n"
            "- Severity: SEV-1 / SEV-2 / SEV-3\n"
            "- Blast radius: which services affected\n"
            "- Urgency: immediate / within-1h / next-business-day\n"
            "Output JSON only."
        )},
        {"role": "user", "content": json.dumps(incident, indent=2)},
    ]
    response = get_response(
        mock_file="08-ai-sre-pipeline/examples/mock_data/01_ops_pipeline_classify.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.1, max_tokens=300,
        ),
    )
    return get_mock_content(response)


def stage_diagnose(incident: dict, classification: str) -> str:
    """Stage 2: Diagnose root cause based on classification + data."""
    messages = [
        {"role": "system", "content": (
            "You are stage 2 of an ops pipeline. Given incident data and "
            "classification from stage 1, diagnose the root cause.\n"
            "- Identify the root cause with evidence\n"
            "- Rank alternative hypotheses\n"
            "- Note what additional data would confirm\n"
            "Output JSON only."
        )},
        {"role": "user", "content": (
            f"Classification:\n{classification}\n\n"
            f"Incident Data:\n{json.dumps(incident, indent=2)}"
        )},
    ]
    response = get_response(
        mock_file="08-ai-sre-pipeline/examples/mock_data/01_ops_pipeline_diagnose.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=400,
        ),
    )
    return get_mock_content(response)


def stage_recommend(diagnosis: str, environment: str) -> str:
    """Stage 3: Recommend remediation actions."""
    messages = [
        {"role": "system", "content": (
            "You are stage 3 of an ops pipeline. Given diagnosis and environment, "
            "recommend remediation:\n"
            "- Immediate action (stop the bleeding)\n"
            "- Short-term fix\n"
            "- Long-term prevention\n"
            "- Specific commands for the environment\n"
            "Be actionable and specific."
        )},
        {"role": "user", "content": (
            f"Diagnosis:\n{diagnosis}\n\n"
            f"Environment: {environment}"
        )},
    ]
    response = get_response(
        mock_file="08-ai-sre-pipeline/examples/mock_data/01_ops_pipeline_recommend.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 08 · Example 1: Ops Pipeline")
    print("=" * 60)

    print(f"\n📥 Incoming: {len(RAW_INCIDENT['alerts'])} alerts")

    print("\n─── Stage 1: CLASSIFY ───")
    classification = stage_classify(RAW_INCIDENT)
    print(classification)

    print("\n─── Stage 2: DIAGNOSE ───")
    diagnosis = stage_diagnose(RAW_INCIDENT, classification)
    print(diagnosis)

    print("\n─── Stage 3: RECOMMEND ───")
    recommendation = stage_recommend(diagnosis, RAW_INCIDENT["environment"])
    print(recommendation)

    print("\n✅ Module 08 Example 1 complete — full pipeline executed!")
