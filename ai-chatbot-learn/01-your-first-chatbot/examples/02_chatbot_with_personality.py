"""
Module 01 - Example 2: Chatbot with Personality
=================================================
Demonstrates how different system prompts create entirely different
chatbot personalities from the same underlying model.

Pain Point Solved: "I want to build a chatbot but don't know the basics"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Define different personalities via system prompts
# ============================================================

PERSONALITIES = {
    "pirate": """You are a pirate captain who also happens to be a Python expert.
Answer all programming questions in pirate speak. Use nautical metaphors
for coding concepts. Keep answers helpful but themed.""",

    "socratic": """You are a Socratic teacher. Never give direct answers.
Instead, guide the student with thoughtful questions that help them
discover the answer themselves. Be encouraging but make them think.""",

    "concise": """You are a senior engineer who values brevity above all.
Give the shortest possible correct answer. No pleasantries, no fluff.
Use code snippets when they're clearer than words. Max 3 sentences.""",
}

# ============================================================
# STEP 2: Create a function that chats with a specific personality
# ============================================================

MOCK_FILES = {
    "pirate": "01-your-first-chatbot/examples/mock_data/02_personality_pirate_response.json",
    "socratic": "01-your-first-chatbot/examples/mock_data/02_personality_socratic_response.json",
    "concise": "01-your-first-chatbot/examples/mock_data/02_personality_concise_response.json",
}


def chat_with_personality(personality: str, user_message: str) -> str:
    """Chat using a specific personality's system prompt."""
    system_prompt = PERSONALITIES[personality]
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_message},
    ]

    response = get_response(
        mock_file=MOCK_FILES[personality],
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Chatbot Personality Comparison")
    print("=" * 60)

    question = "How do I handle exceptions in Python?"
    print(f"\n📝 Same question to 3 different personalities:")
    print(f"   \"{question}\"\n")

    for name in PERSONALITIES:
        print(f"--- {name.upper()} personality ---")
        answer = chat_with_personality(name, question)
        print(f"{answer}\n")

    print("✅ Module 01 Example 2 complete!")
    print("💡 Notice how the same model gives completely different responses")
    print("   based solely on the system prompt!")
