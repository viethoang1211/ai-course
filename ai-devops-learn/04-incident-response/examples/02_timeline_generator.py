"""
Module 04 - Example 2: Incident Timeline Generator
====================================================
Build a time-ordered incident timeline from heterogeneous sources
(alerts, logs, chat, deploys) — correlating events automatically.

Pain Point Solved: "Reconstructing timelines post-incident is slow and error-prone"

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
# STEP 1: Multiple data sources (unsorted, overlapping)
# ============================================================

DEPLOY_LOG = [
    {"ts": "2026-03-28T14:30:00Z", "event": "deploy", "detail": "Started deploy: user-service v3.8.1"},
    {"ts": "2026-03-28T14:32:00Z", "event": "deploy", "detail": "Deploy complete: user-service v3.8.1 (canary 10%)"},
    {"ts": "2026-03-28T14:38:00Z", "event": "deploy", "detail": "Canary promoted to 50%"},
    {"ts": "2026-03-28T14:45:00Z", "event": "deploy", "detail": "Canary promoted to 100%"},
]

ALERTS = [
    {"ts": "2026-03-28T14:40:00Z", "source": "prometheus", "msg": "user-service: 5xx rate > 2% (canary pods)"},
    {"ts": "2026-03-28T14:42:00Z", "source": "prometheus", "msg": "user-service: p99 latency > 500ms (canary pods)"},
    {"ts": "2026-03-28T14:46:00Z", "source": "prometheus", "msg": "user-service: 5xx rate > 10% (all pods)"},
    {"ts": "2026-03-28T14:50:00Z", "source": "pagerduty",  "msg": "SEV-2 incident opened: user-service degraded"},
]

CHAT_MESSAGES = [
    {"ts": "2026-03-28T14:41:00Z", "user": "carol", "msg": "seeing elevated errors on user-service canary — checking"},
    {"ts": "2026-03-28T14:43:00Z", "user": "dave",  "msg": "new version has a DB migration that's locking the users table"},
    {"ts": "2026-03-28T14:47:00Z", "user": "carol", "msg": "rolling back canary to v3.8.0"},
    {"ts": "2026-03-28T14:52:00Z", "user": "carol", "msg": "rollback complete, errors dropping"},
    {"ts": "2026-03-28T14:55:00Z", "user": "dave",  "msg": "confirmed — migration needs to be non-locking, will fix in v3.8.2"},
]

# ============================================================
# STEP 2: Merge and send to AI for timeline generation
# ============================================================

def build_timeline(deploys, alerts, chat):
    """Merge sources and ask AI for a unified, annotated timeline."""
    sources = {
        "deploys": deploys,
        "alerts": alerts,
        "chat": chat,
    }
    raw = json.dumps(sources, indent=2)

    messages = [
        {"role": "system", "content": (
            "You are an SRE timeline analyst. Given events from multiple sources "
            "(deploys, alerts, chat), produce:\n\n"
            "1. A unified chronological timeline with timestamps\n"
            "2. For each event, tag the source and significance\n"
            "3. Mark the TRIGGER event (what started the incident)\n"
            "4. Mark the DETECTION event (when the team became aware)\n"
            "5. Mark the MITIGATION event (what stopped the bleeding)\n"
            "6. Calculate TTD (Time to Detect) and TTM (Time to Mitigate)\n\n"
            "Format as a clean timeline with annotations."
        )},
        {"role": "user", "content": f"Build incident timeline from these sources:\n\n{raw}"},
    ]

    response = get_response(
        mock_file="04-incident-response/examples/mock_data/02_timeline_generator_response.json",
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
    print("Module 04 · Example 2: Incident Timeline Generator")
    print("=" * 60)

    print(f"\n📦 Deploy events:  {len(DEPLOY_LOG)}")
    print(f"🚨 Alerts:         {len(ALERTS)}")
    print(f"💬 Chat messages:  {len(CHAT_MESSAGES)}")

    print("\n🕐 AI-Generated Timeline:")
    timeline = build_timeline(DEPLOY_LOG, ALERTS, CHAT_MESSAGES)
    print(timeline)

    print("\n✅ Module 04 Example 2 complete!")
