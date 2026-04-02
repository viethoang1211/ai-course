"""
Module 07 - Example 1: Runbook Executor
========================================
AI interprets a human-readable runbook and generates the exact
commands to execute for the current incident context.

Pain Point Solved: "Runbooks exist but on-call still has to translate them to actual commands"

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
# STEP 1: Human-readable runbook + current incident context
# ============================================================

RUNBOOK = """
# Runbook: High Memory Usage on Application Pods

## Trigger
- Alert: container_memory_usage > 85% of limit for > 5 minutes

## Steps
1. Check which pods are affected and their current memory usage
2. Check if there was a recent deployment
3. Capture a heap dump (if Java) or memory profile before restarting
4. If a single pod: restart the pod and monitor
5. If multiple pods: check for memory leak patterns in logs
6. If caused by recent deploy: rollback to previous version
7. If no recent deploy: increase memory limit temporarily and create a ticket

## Escalation
- If issue persists after rollback → escalate to app team lead
- If cluster-wide → escalate to platform team
"""

INCIDENT_CONTEXT = {
    "alert": "container_memory_usage > 85% for cart-service pods",
    "namespace": "ecommerce",
    "service": "cart-service",
    "current_version": "v2.5.0",
    "previous_version": "v2.4.8",
    "affected_pods": ["cart-svc-abc12", "cart-svc-def34"],
    "runtime": "Node.js 20",
    "deployed_ago": "45 minutes",
}


# ============================================================
# STEP 2: AI generates executable commands
# ============================================================

def generate_runbook_commands(runbook: str, context: dict) -> str:
    """Translate a runbook into executable commands for this incident."""
    ctx_text = "\n".join(f"  {k}: {v}" for k, v in context.items())

    messages = [
        {"role": "system", "content": (
            "You are a runbook automation assistant. Given a human-readable "
            "runbook and current incident context, generate:\n\n"
            "1. The EXACT commands to execute for each runbook step\n"
            "2. Adapt commands to the specific service, namespace, and runtime\n"
            "3. For each command, explain what to look for in the output\n"
            "4. Add decision points: 'If you see X, do Y; otherwise do Z'\n"
            "5. Mark which steps are SAFE (read-only) vs DANGEROUS (mutating)\n\n"
            "Commands must be copy-pasteable."
        )},
        {"role": "user", "content": (
            f"Runbook:\n{runbook}\n\n"
            f"Current Incident Context:\n{ctx_text}"
        )},
    ]

    response = get_response(
        mock_file="07-runbook-automation/examples/mock_data/01_runbook_executor_response.json",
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
    print("Module 07 · Example 1: Runbook Executor")
    print("=" * 60)

    print(f"\n📕 Runbook: High Memory Usage on Application Pods")
    print(f"🔴 Alert:  {INCIDENT_CONTEXT['alert']}")
    print(f"   Service: {INCIDENT_CONTEXT['service']} ({INCIDENT_CONTEXT['runtime']})")
    print(f"   Pods:    {len(INCIDENT_CONTEXT['affected_pods'])} affected")

    print("\n⚡ AI-Generated Executable Commands:")
    result = generate_runbook_commands(RUNBOOK, INCIDENT_CONTEXT)
    print(result)

    print("\n✅ Module 07 Example 1 complete!")
