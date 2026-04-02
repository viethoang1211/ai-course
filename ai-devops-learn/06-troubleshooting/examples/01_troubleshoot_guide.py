"""
Module 06 - Example 1: Troubleshooting Guide Generator
=======================================================
Given a symptom or error, AI generates a step-by-step troubleshooting
guide with commands to run, things to check, and escalation criteria.

Pain Point Solved: "Junior on-call doesn't know where to start debugging"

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
# STEP 1: Define an incident context
# ============================================================

INCIDENT_CONTEXT = {
    "symptom": "Kubernetes pods for 'catalog-service' stuck in CrashLoopBackOff",
    "environment": {
        "cluster": "production / us-east-1 / EKS 1.29",
        "namespace": "ecommerce",
        "recent_changes": "Deployed catalog-service:v4.2.0 (30 min ago)",
        "runtime": "Java 21 / Spring Boot 3.2",
    },
    "initial_observations": [
        "kubectl get pods shows 3/3 pods in CrashLoopBackOff",
        "Last restart was 2 minutes ago, backoff delay increasing",
        "Previous version (v4.1.9) was running fine for 2 weeks",
    ],
}


# ============================================================
# STEP 2: Generate troubleshooting guide
# ============================================================

def generate_troubleshoot_guide(context: dict) -> str:
    """Generate a context-aware troubleshooting guide."""
    ctx_text = (
        f"Symptom: {context['symptom']}\n"
        f"Cluster: {context['environment']['cluster']}\n"
        f"Namespace: {context['environment']['namespace']}\n"
        f"Runtime: {context['environment']['runtime']}\n"
        f"Recent changes: {context['environment']['recent_changes']}\n"
        f"Observations:\n"
        + "\n".join(f"  - {o}" for o in context["initial_observations"])
    )

    messages = [
        {"role": "system", "content": (
            "You are a senior SRE. Generate a TROUBLESHOOTING GUIDE for the on-call "
            "engineer. Include:\n\n"
            "1. **Quick Assessment** (30s): commands to confirm the issue\n"
            "2. **Diagnosis Steps** (ordered): specific kubectl/CLI commands with "
            "   what to look for in the output\n"
            "3. **Common Root Causes**: ranked by likelihood given the context\n"
            "4. **Fix Actions**: for each root cause, the remediation command\n"
            "5. **Escalation Criteria**: when to wake up the next person\n"
            "6. **Rollback Plan**: how to safely revert if needed\n\n"
            "Make commands copy-pasteable. Use the actual namespace and service names."
        )},
        {"role": "user", "content": f"Generate troubleshooting guide:\n\n{ctx_text}"},
    ]

    response = get_response(
        mock_file="06-troubleshooting/examples/mock_data/01_troubleshoot_guide_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=1000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 06 · Example 1: Troubleshooting Guide Generator")
    print("=" * 60)

    print(f"\n🔴 Symptom: {INCIDENT_CONTEXT['symptom']}")
    print(f"   Cluster: {INCIDENT_CONTEXT['environment']['cluster']}")
    print(f"   Recent:  {INCIDENT_CONTEXT['environment']['recent_changes']}")

    print("\n📋 AI-Generated Troubleshooting Guide:")
    guide = generate_troubleshoot_guide(INCIDENT_CONTEXT)
    print(guide)

    print("\n✅ Module 06 Example 1 complete!")
