"""
Module 08 - Example 2: AI SRE Assistant
========================================
A conversational SRE assistant that maintains context across a
multi-turn debugging session — combining all previous module skills.

Pain Point Solved: "I need an assistant that remembers the incident context while I debug"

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
# STEP 1: SRE Assistant with conversation memory
# ============================================================

SRE_SYSTEM_PROMPT = """You are an AI SRE Assistant. You help on-call engineers debug
and resolve production incidents in real-time.

Your capabilities:
- Analyze logs, metrics, and alerts
- Suggest troubleshooting steps with copy-pasteable commands
- Correlate events across services
- Recommend remediations within safety constraints
- Maintain context across the debugging session

Rules:
- Always ask what environment (prod/staging) before suggesting mutating commands
- Mark commands as [SAFE] (read-only) or [CAUTION] (mutating)
- If you don't have enough data, ask for specific diagnostic output
- Track what's been tried to avoid repeating steps
"""

# Simulated multi-turn conversation
CONVERSATION_TURNS = [
    {
        "user": "We have a SEV-2: users can't complete checkout. payment-service seems down.",
        "mock_file": "08-ai-sre-pipeline/examples/mock_data/02_sre_assistant_turn1.json",
    },
    {
        "user": (
            "Here's what kubectl shows:\n"
            "payment-svc-abc: CrashLoopBackOff (5 restarts)\n"
            "payment-svc-def: CrashLoopBackOff (4 restarts)\n"
            "payment-svc-ghi: Running (but high memory: 480MB/512MB)\n"
            "Last deploy was payment-service:v3.9.0 about 20 min ago."
        ),
        "mock_file": "08-ai-sre-pipeline/examples/mock_data/02_sre_assistant_turn2.json",
    },
    {
        "user": (
            "Logs show:\n"
            "ERROR java.lang.OutOfMemoryError: Java heap space\n"
            "  at com.acme.payment.CacheWarmer.loadAll(CacheWarmer.java:89)\n"
            "The CacheWarmer is new in v3.9.0."
        ),
        "mock_file": "08-ai-sre-pipeline/examples/mock_data/02_sre_assistant_turn3.json",
    },
]


# ============================================================
# STEP 2: Run multi-turn conversation
# ============================================================

def run_sre_session(turns):
    """Simulate a multi-turn SRE debugging session."""
    messages = [{"role": "system", "content": SRE_SYSTEM_PROMPT}]
    results = []

    for i, turn in enumerate(turns, 1):
        messages.append({"role": "user", "content": turn["user"]})

        response = get_response(
            mock_file=turn["mock_file"],
            api_call_fn=lambda msgs=list(messages): client.chat.completions.create(
                model=model, messages=msgs, temperature=0.3, max_tokens=600,
            ),
        )
        assistant_reply = get_mock_content(response)
        messages.append({"role": "assistant", "content": assistant_reply})

        results.append({"turn": i, "user": turn["user"], "assistant": assistant_reply})

    return results


# ============================================================
# DEMO
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Module 08 · Example 2: AI SRE Assistant")
    print("=" * 60)

    print("\n💬 Starting SRE debugging session...\n")

    results = run_sre_session(CONVERSATION_TURNS)

    for r in results:
        print(f"{'─' * 50}")
        print(f"👤 Engineer (Turn {r['turn']}):")
        print(f"   {r['user'][:80]}{'...' if len(r['user']) > 80 else ''}")
        print(f"\n🤖 SRE Assistant:")
        print(r["assistant"])
        print()

    print(f"📊 Session: {len(results)} turns, context maintained throughout")
    print("\n✅ Module 08 Example 2 complete!")
