"""
Module 02 - Example 2: Context Window Management
==================================================
Demonstrates how to handle long conversations by summarizing
old messages when the history grows too large.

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
# STEP 1: Estimate token count (simple approximation)
# ============================================================

def estimate_tokens(text: str) -> int:
    """Rough token estimation: ~4 characters per token."""
    return len(text) // 4


def messages_token_count(messages: list[dict]) -> int:
    """Estimate total tokens in a messages array."""
    return sum(estimate_tokens(m["content"]) for m in messages)


# ============================================================
# STEP 2: Summarize conversation history
# ============================================================

def summarize_history(messages: list[dict]) -> str:
    """Ask AI to summarize the conversation so far."""
    conversation_text = "\n".join(
        f"{m['role'].upper()}: {m['content']}" for m in messages if m['role'] != 'system'
    )

    summary_response = get_response(
        mock_file="02-multi-turn-conversations/examples/mock_data/02_summary_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=[{
                "role": "user",
                "content": f"Summarize this conversation in 2-3 sentences, preserving key facts and decisions:\n\n{conversation_text}",
            }],
            temperature=0.3,
            max_tokens=200,
        ),
    )
    return get_mock_content(summary_response)


# ============================================================
# STEP 3: Chatbot with context window management
# ============================================================

SYSTEM_PROMPT = "You are a helpful project planning assistant."
MAX_TOKENS = 2000  # Low threshold for demo purposes


class ManagedConversationBot:
    """Chatbot that summarizes history when context grows too large."""

    def __init__(self):
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        self.summary = None

    def _compress_if_needed(self):
        """Summarize old messages if token count exceeds threshold."""
        token_count = messages_token_count(self.messages)
        if token_count > MAX_TOKENS and len(self.messages) > 3:
            print(f"   ⚠️  Context at ~{token_count} tokens, compressing...")
            self.summary = summarize_history(self.messages)
            # Keep system + summary + last 2 messages
            self.messages = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "system", "content": f"Previous conversation summary: {self.summary}"},
                *self.messages[-2:],
            ]
            new_count = messages_token_count(self.messages)
            print(f"   ✅ Compressed to ~{new_count} tokens")

    def chat(self, user_message: str, mock_suffix: str = "") -> str:
        """Chat with automatic context management."""
        self._compress_if_needed()
        self.messages.append({"role": "user", "content": user_message})

        response = get_response(
            mock_file=f"02-multi-turn-conversations/examples/mock_data/02_managed{mock_suffix}_response.json",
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
    print("Context Window Management Demo")
    print("=" * 60)

    bot = ManagedConversationBot()

    # Simulate a longer conversation
    turns = [
        ("We need to plan a new microservices architecture.", "_turn1"),
        ("The main services are: auth, payments, notifications, and inventory.", "_turn2"),
        ("Let's use Python with FastAPI for auth and payments.", "_turn3"),
        ("What tech stack would you suggest for the notifications service?", "_turn4"),
    ]

    for msg, suffix in turns:
        print(f"\n👤 User: {msg}")
        reply = bot.chat(msg, mock_suffix=suffix)
        print(f"🤖 Bot:  {reply}")

    print(f"\n📊 Final state:")
    print(f"   Messages in history: {len(bot.messages)}")
    print(f"   Estimated tokens: ~{messages_token_count(bot.messages)}")
    if bot.summary:
        print(f"   Summary: {bot.summary[:100]}...")

    print("\n✅ Module 02 Example 2 complete!")
