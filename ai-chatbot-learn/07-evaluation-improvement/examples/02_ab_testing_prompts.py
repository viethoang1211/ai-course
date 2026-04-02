"""
Module 07 - Example 2: A/B Testing Prompts
=============================================
Compare two prompt variants systematically to find
which produces better chatbot responses.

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
# STEP 1: Define two prompt variants to compare
# ============================================================

PROMPT_A = """You are a customer support assistant. Answer questions helpfully."""

PROMPT_B = """You are a friendly customer support assistant for TechCorp.
Answer questions concisely (max 3 sentences). Always end with a follow-up
question to ensure the customer's issue is fully resolved.
If you don't know something, say so and offer to connect them with a specialist."""

TEST_QUESTIONS = [
    "My app keeps crashing after the latest update",
    "How do I cancel my subscription?",
    "Can you help me with something that's not working?",
]

# ============================================================
# STEP 2: Generate responses from both variants
# ============================================================


def generate_response(system_prompt: str, question: str, variant: str) -> str:
    """Generate a response using a specific system prompt variant."""
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ]

    response = get_response(
        mock_file=f"07-evaluation-improvement/examples/mock_data/02_ab_{variant}_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=300,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Compare responses using AI judge
# ============================================================

JUDGE_PROMPT = """Compare these two chatbot responses to the same question.
Which is better for customer support? Consider: helpfulness, clarity, professionalism.

Question: "{question}"

Response A: "{response_a}"

Response B: "{response_b}"

Return JSON:
{{"winner": "A" or "B", "reasoning": "<why>", "score_a": <1-5>, "score_b": <1-5>}}
"""


def judge_responses(question: str, resp_a: str, resp_b: str) -> dict:
    """Use AI to judge which response variant is better."""
    messages = [
        {
            "role": "user",
            "content": JUDGE_PROMPT.format(
                question=question, response_a=resp_a, response_b=resp_b
            ),
        },
    ]

    response = get_response(
        mock_file="07-evaluation-improvement/examples/mock_data/02_ab_judge_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=200,
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"winner": "?", "reasoning": "Failed to judge"}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("A/B Testing Prompts Demo")
    print("=" * 60)

    print("\n📋 Prompt A: Generic helpful assistant")
    print("📋 Prompt B: Specific, concise, with follow-up questions\n")

    wins = {"A": 0, "B": 0}

    for q in TEST_QUESTIONS:
        print(f"\n❓ Question: \"{q}\"")
        resp_a = generate_response(PROMPT_A, q, "a")
        resp_b = generate_response(PROMPT_B, q, "b")
        print(f"   A: {resp_a[:80]}...")
        print(f"   B: {resp_b[:80]}...")

        verdict = judge_responses(q, resp_a, resp_b)
        winner = verdict.get("winner", "?")
        wins[winner] = wins.get(winner, 0) + 1
        print(f"   🏆 Winner: {winner} — {verdict.get('reasoning', '')}")

    print(f"\n📊 Final Score: A={wins.get('A', 0)} | B={wins.get('B', 0)}")
    overall = "B" if wins.get("B", 0) > wins.get("A", 0) else "A"
    print(f"   → Prompt {overall} is the overall winner")

    print("\n✅ Module 07 Example 2 complete!")
