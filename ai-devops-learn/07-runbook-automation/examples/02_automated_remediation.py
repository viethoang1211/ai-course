"""
Module 07 - Example 2: Automated Remediation
=============================================
AI decides and executes remediation actions based on alert context
and predefined safety rules — a first step toward self-healing.

Pain Point Solved: "Simple, repetitive incidents could be auto-remediated but we do it manually"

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
# STEP 1: Safety rules and allowed actions
# ============================================================

SAFETY_RULES = {
    "allowed_actions": [
        "restart_pod",
        "scale_deployment",
        "rollback_deployment",
        "cordon_node",
        "flush_cache",
    ],
    "forbidden_actions": [
        "delete_namespace",
        "delete_pvc",
        "modify_secrets",
        "drain_node",
    ],
    "constraints": [
        "Max 1 rollback per service per hour",
        "Max scale-up: 2x current replicas",
        "Never auto-remediate in 'kube-system' namespace",
        "Require human approval for actions affecting > 3 services",
    ],
}

# ============================================================
# STEP 2: Incoming alert scenarios
# ============================================================

ALERT_SCENARIOS = [
    {
        "id": "S1",
        "alert": "Pod cache-redis-0 OOMKilled",
        "namespace": "ecommerce",
        "context": "Redis cache pod hit memory limit. Single replica. No recent deploy.",
    },
    {
        "id": "S2",
        "alert": "Deployment search-service has 0/3 available replicas",
        "namespace": "ecommerce",
        "context": "Deployed search-service:v1.8.0 15 minutes ago. Previous version v1.7.9 was stable.",
    },
    {
        "id": "S3",
        "alert": "Node k8s-worker-12 disk usage > 95%",
        "namespace": "kube-system",
        "context": "Node running system workloads. Disk filled by container logs.",
    },
]

# ============================================================
# STEP 3: AI decides remediation action
# ============================================================

def decide_remediation(scenario: dict, safety_rules: dict) -> str:
    """AI decides the best remediation action within safety constraints."""
    messages = [
        {"role": "system", "content": (
            "You are an automated remediation engine. Given an alert and safety rules, "
            "decide the best action.\n\n"
            "For each scenario, output:\n"
            "1. **Decision**: AUTO-REMEDIATE / REQUIRE-APPROVAL / ESCALATE\n"
            "2. **Action**: the specific action to take (from allowed list)\n"
            "3. **Command**: the exact command to execute\n"
            "4. **Safety Check**: which rules apply and are satisfied\n"
            "5. **Risk**: LOW / MEDIUM / HIGH\n"
            "6. **Fallback**: what to do if the action fails\n\n"
            "IMPORTANT: Never suggest forbidden actions. If unsure, escalate.\n\n"
            f"Safety Rules:\n{json.dumps(safety_rules, indent=2)}"
        )},
        {"role": "user", "content": (
            f"Alert: {scenario['alert']}\n"
            f"Namespace: {scenario['namespace']}\n"
            f"Context: {scenario['context']}"
        )},
    ]

    response = get_response(
        mock_file="07-runbook-automation/examples/mock_data/02_automated_remediation_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.1, max_tokens=600,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 07 · Example 2: Automated Remediation")
    print("=" * 60)

    print("\n🛡️  Safety Rules:")
    print(f"  Allowed:   {', '.join(SAFETY_RULES['allowed_actions'])}")
    print(f"  Forbidden: {', '.join(SAFETY_RULES['forbidden_actions'])}")

    for scenario in ALERT_SCENARIOS:
        print(f"\n{'─' * 50}")
        print(f"🚨 Scenario {scenario['id']}: {scenario['alert']}")
        print(f"   Namespace: {scenario['namespace']}")

        result = decide_remediation(scenario, SAFETY_RULES)
        print(f"\n🤖 AI Decision:\n{result}")

    print("\n✅ Module 07 Example 2 complete!")
