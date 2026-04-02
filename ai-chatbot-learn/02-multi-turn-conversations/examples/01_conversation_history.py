"""
Module 02 - Example 1: Conversation History
=============================================
Build a chatbot that maintains context across multiple turns by
accumulating the messages array.

Pain Point Solved: "Single-turn Q&A loses context between messages"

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
# STEP 1: Define chatbot with conversation memory
# ============================================================

SYSTEM_PROMPT = """You are a helpful travel planning assistant.
Remember all details the user shares during the conversation
and reference them when relevant."""


class ConversationBot:
    """A chatbot that maintains conversation history."""

    def __init__(self):
        self.messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]
        self.turn_count = 0

    def chat(self, user_message: str) -> str:
        """Send a message and get a response, maintaining full history."""
        self.messages.append({"role": "user", "content": user_message})
        self.turn_count += 1

        mock_file = f"02-multi-turn-conversations/examples/mock_data/01_history_turn{self.turn_count}_response.json"
        response = get_response(
            mock_file=mock_file,
            api_call_fn=lambda: client.chat.completions.create(
                model=model,
                messages=self.messages,
                temperature=0.7,
                max_tokens=500,
            ),
        )

        assistant_msg = get_mock_content(response)
        self.messages.append({"role": "assistant", "content": assistant_msg})
        return assistant_msg


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Multi-Turn Conversation Demo")
    print("=" * 60)

    bot = ConversationBot()

    # 3-turn conversation where context matters
    conversation = [
        "I'm planning a trip to Japan in April.",
        "What should I pack for that time of year?",
        "Any restaurant recommendations near where the cherry blossoms are?",
    ]

    for msg in conversation:
        print(f"\n👤 User: {msg}")
        reply = bot.chat(msg)
        print(f"🤖 Bot:  {reply}")

    print(f"\n📊 Conversation stats:")
    print(f"   Turns: {bot.turn_count}")
    print(f"   Messages in history: {len(bot.messages)}")

    print("\n✅ Module 02 Example 1 complete!")
    print("💡 Notice how the bot references 'Japan' and 'April' even")
    print("   though later messages don't repeat those details.")
