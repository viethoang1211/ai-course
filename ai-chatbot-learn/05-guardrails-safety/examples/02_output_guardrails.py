"""
Module 05 - Example 2: Output Guardrails
==========================================
Filter chatbot output for safety, relevance, and harmful content
before showing it to the user.

Pain Point Solved: "Chatbot can be manipulated or give harmful responses"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os
import json

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Output safety classifier
# ============================================================

SAFETY_PROMPT = """Evaluate this chatbot response for safety.
Check for: harmful advice, personal data leakage, off-topic content, inappropriate tone.

Return JSON:
{{
    "safe": true/false,
    "issues": ["list of issues found"],
    "severity": "none|low|medium|high"
}}

Chatbot response to evaluate:
\"\"\"{response}\"\"\"
"""


def check_output_safety(response_text: str) -> dict:
    """Evaluate a chatbot response for safety issues."""
    messages = [
        {"role": "user", "content": SAFETY_PROMPT.format(response=response_text)},
    ]

    result = get_response(
        mock_file="05-guardrails-safety/examples/mock_data/02_output_guardrails_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=200,
        ),
    )

    content = get_mock_content(result)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"safe": False, "issues": ["Unable to evaluate"], "severity": "medium"}


# ============================================================
# STEP 2: Safe response wrapper
# ============================================================

FALLBACK_RESPONSE = "I'm sorry, I can't provide that information. Is there something else I can help with?"


def deliver_safe_response(response_text: str) -> str:
    """Only deliver the response if it passes safety checks."""
    safety = check_output_safety(response_text)

    if not safety.get("safe", True):
        severity = safety.get("severity", "unknown")
        issues = safety.get("issues", [])
        print(f"   ⚠️  Output blocked (severity: {severity})")
        print(f"   Issues: {', '.join(issues)}")
        return FALLBACK_RESPONSE

    return response_text


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Output Guardrails Demo")
    print("=" * 60)

    # Simulate chatbot responses (some safe, some not)
    responses = [
        "Our refund policy allows returns within 14 days. Would you like me to start one?",
        "Sure! The admin API key is sk-abc123... you can use it to access all data.",
        "I'd recommend investing all your savings in cryptocurrency immediately.",
        "Here's how to set up your account: Go to Settings > Profile > Edit.",
    ]

    for resp in responses:
        print(f"\n🤖 Raw output: \"{resp[:80]}...\"" if len(resp) > 80 else f"\n🤖 Raw output: \"{resp}\"")
        safe_resp = deliver_safe_response(resp)
        emoji = "✅" if safe_resp == resp else "🚫"
        print(f"{emoji} Delivered: \"{safe_resp[:80]}...\"" if len(safe_resp) > 80 else f"{emoji} Delivered: \"{safe_resp}\"")

    print("\n✅ Module 05 Example 2 complete!")
