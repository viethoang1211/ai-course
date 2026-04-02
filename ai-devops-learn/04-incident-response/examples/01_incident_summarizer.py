"""
Module 04 - Example 1: Incident Summarizer
==========================================
Automatically generate concise, structured incident summaries from
noisy alert streams and log snippets — faster than writing them by hand.

Pain Point Solved: "Writing incident summaries is tedious and happens under pressure"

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
# STEP 1: Raw incident data (alerts + logs + chat snippets)
# ============================================================

INCIDENT_DATA = """
--- ALERTS (PagerDuty) ---
[09:52 UTC] CRITICAL  payment-service: Error rate > 5% (current: 23%)
[09:53 UTC] WARNING   api-gateway: p99 latency > 1s (current: 3.2s)
[09:54 UTC] CRITICAL  payment-service: Pod restarts > 3 in 5m (current: 5)
[09:55 UTC] WARNING   order-service: Timeout connecting to payment-service
[09:57 UTC] CRITICAL  payment-service: 0/3 pods ready

--- LOGS (payment-service) ---
09:51:44 ERROR  [PaymentProcessor] java.lang.OutOfMemoryError: Java heap space
09:51:44 ERROR  [PaymentProcessor]   at com.acme.payment.CardProcessor.process(CardProcessor.java:142)
09:52:01 WARN   [HealthCheck] Liveness probe failed: OOM detected
09:52:15 INFO   [Kubelet] Killing container: payment-svc-7b4d (reason: OOMKilled)
09:52:18 INFO   [Kubelet] Pulling image: payment-service:2.14.3
09:52:45 ERROR  [PaymentProcessor] java.lang.OutOfMemoryError: Java heap space
09:53:02 INFO   [Kubelet] Killing container: payment-svc-8c5e (reason: OOMKilled)

--- SLACK (#incidents) ---
alice [09:55]: payment-service keeps OOM crashing, looking into it
bob   [09:56]: we deployed v2.14.3 at 09:45, could be related?
alice [09:58]: confirmed — new batch processor has unbounded queue
alice [10:02]: rolling back to v2.14.2
alice [10:05]: rollback complete, pods stabilizing
"""

# ============================================================
# STEP 2: Generate structured summary
# ============================================================

def summarize_incident(data: str) -> str:
    """Generate a structured incident summary from raw data."""
    messages = [
        {"role": "system", "content": (
            "You are an SRE incident manager. Given raw incident data "
            "(alerts, logs, chat messages), produce a structured summary:\n\n"
            "## Incident Summary\n"
            "- **Title**: one-line title\n"
            "- **Severity**: SEV-1/2/3/4\n"
            "- **Duration**: start → end\n"
            "- **Impact**: user-facing impact\n"
            "- **Root Cause**: technical root cause\n"
            "- **Resolution**: what fixed it\n"
            "- **Timeline**: key events with timestamps\n"
            "- **Action Items**: follow-up tasks\n\n"
            "Be concise, factual, blameless."
        )},
        {"role": "user", "content": f"Generate incident summary:\n\n{data}"},
    ]

    response = get_response(
        mock_file="04-incident-response/examples/mock_data/01_incident_summarizer_response.json",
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
    print("Module 04 · Example 1: Incident Summarizer")
    print("=" * 60)

    print("\n📋 Raw Incident Data:")
    print(INCIDENT_DATA[:200] + "...")

    print("\n📝 AI-Generated Incident Summary:")
    summary = summarize_incident(INCIDENT_DATA)
    print(summary)

    print("\n✅ Module 04 Example 1 complete!")
