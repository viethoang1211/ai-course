"""
Module 07 - Example 1: Conversation Scoring
=============================================
Score chatbot conversations using AI-as-judge on multiple
quality dimensions.

Pain Point Solved: "Don't know if chatbot is good or how to improve it"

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
# STEP 1: Define evaluation criteria
# ============================================================

EVAL_PROMPT = """You are a chatbot quality evaluator. Score this conversation
on each dimension (1-5 scale) and provide brief justification.

Dimensions:
1. Relevance: Did the bot answer the actual question?
2. Accuracy: Is the information factually correct?
3. Helpfulness: Was the response useful and actionable?
4. Tone: Was the tone appropriate and professional?

Return valid JSON:
{{
    "relevance": {{"score": <1-5>, "reason": "<brief>"}},
    "accuracy": {{"score": <1-5>, "reason": "<brief>"}},
    "helpfulness": {{"score": <1-5>, "reason": "<brief>"}},
    "tone": {{"score": <1-5>, "reason": "<brief>"}},
    "overall": <1-5>,
    "improvement_suggestion": "<one actionable suggestion>"
}}

Conversation:
User: {user_message}
Bot: {bot_response}
"""

# ============================================================
# STEP 2: Score a conversation
# ============================================================

SAMPLE_CONVERSATIONS = [
    {
        "user": "How do I reset my password?",
        "bot": "Go to Settings > Security > Change Password. Enter your current password, then your new one twice. Click Save. If you forgot your current password, click 'Forgot Password' on the login page.",
    },
    {
        "user": "How do I reset my password?",
        "bot": "Passwords are important for security. You should use a strong password with uppercase, lowercase, numbers, and symbols. Consider using a password manager.",
    },
    {
        "user": "My order hasn't arrived yet",
        "bot": "I'd be happy to help! Could you share your order number so I can look into the delivery status for you?",
    },
]


def score_conversation(user_msg: str, bot_resp: str) -> dict:
    """Score a conversation exchange on quality dimensions."""
    messages = [
        {
            "role": "user",
            "content": EVAL_PROMPT.format(user_message=user_msg, bot_response=bot_resp),
        },
    ]

    response = get_response(
        mock_file="07-evaluation-improvement/examples/mock_data/01_scoring_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=500,
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"error": "Failed to parse evaluation"}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Conversation Scoring Demo")
    print("=" * 60)

    for i, conv in enumerate(SAMPLE_CONVERSATIONS, 1):
        print(f"\n--- Conversation {i} ---")
        print(f"👤 User: {conv['user']}")
        print(f"🤖 Bot:  {conv['bot'][:80]}...")
        scores = score_conversation(conv["user"], conv["bot"])
        if "error" not in scores:
            print(f"   📊 Overall: {scores.get('overall', '?')}/5")
            for dim in ["relevance", "accuracy", "helpfulness", "tone"]:
                d = scores.get(dim, {})
                print(f"      {dim}: {d.get('score', '?')}/5 — {d.get('reason', '')}")
            print(f"   💡 Suggestion: {scores.get('improvement_suggestion', '')}")

    print("\n✅ Module 07 Example 1 complete!")
