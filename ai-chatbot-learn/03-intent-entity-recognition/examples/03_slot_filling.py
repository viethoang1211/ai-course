"""
Module 03 - Example 3: Slot Filling
=====================================
Build a multi-step conversation that tracks required information
and asks for missing pieces naturally.

Pain Point Solved: "Chatbot can't understand what the user actually wants"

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
# STEP 1: Define required slots for a booking
# ============================================================

REQUIRED_SLOTS = {
    "origin": None,
    "destination": None,
    "date": None,
    "passengers": None,
}

SLOT_FILLING_PROMPT = """You are a flight booking assistant. Given the conversation so far,
extract any booking details mentioned. Return valid JSON:

{{
    "origin": "<departure city or null>",
    "destination": "<arrival city or null>",
    "date": "<travel date or null>",
    "passengers": "<number or null>"
}}

Also determine what to ask next. Add a "next_question" field with a natural
question asking for the most important missing piece.

Conversation so far:
{conversation}

Latest user message: "{message}"
"""

# ============================================================
# STEP 2: Slot filling chatbot
# ============================================================


class SlotFillingBot:
    """A chatbot that fills required slots through conversation."""

    def __init__(self):
        self.slots = dict(REQUIRED_SLOTS)
        self.conversation = []
        self.turn = 0

    def process(self, user_message: str) -> str:
        """Process user message: extract entities and ask for missing slots."""
        self.conversation.append(f"User: {user_message}")
        self.turn += 1

        conv_text = "\n".join(self.conversation)
        messages = [
            {
                "role": "user",
                "content": SLOT_FILLING_PROMPT.format(
                    conversation=conv_text, message=user_message
                ),
            },
        ]

        response = get_response(
            mock_file=f"03-intent-entity-recognition/examples/mock_data/03_slot_turn{self.turn}_response.json",
            api_call_fn=lambda: client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.2,
                max_tokens=300,
            ),
        )

        content = get_mock_content(response)
        try:
            result = json.loads(content)
        except json.JSONDecodeError:
            return "I'm having trouble understanding. Could you rephrase?"

        # Update slots with new information
        for key in self.slots:
            if result.get(key) and result[key] != "null":
                self.slots[key] = result[key]

        next_q = result.get("next_question", "")
        self.conversation.append(f"Assistant: {next_q}")

        # Check if all slots are filled
        if all(self.slots.values()):
            return self._confirm_booking()

        return next_q

    def _confirm_booking(self) -> str:
        """Generate booking confirmation when all slots are filled."""
        return (
            f"Great! Let me confirm your booking:\n"
            f"  ✈️  {self.slots['origin']} → {self.slots['destination']}\n"
            f"  📅 {self.slots['date']}\n"
            f"  👥 {self.slots['passengers']} passenger(s)\n"
            f"Shall I proceed with booking?"
        )

    def get_status(self) -> str:
        """Show which slots are filled and which are missing."""
        filled = {k: v for k, v in self.slots.items() if v}
        missing = [k for k, v in self.slots.items() if not v]
        return f"Filled: {filled} | Missing: {missing}"


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Slot Filling Demo — Flight Booking")
    print("=" * 60)

    bot = SlotFillingBot()

    # Simulate a multi-turn booking conversation
    user_turns = [
        "I want to fly to Tokyo",
        "I'll be leaving from San Francisco on March 15th",
        "Just me, one passenger",
    ]

    for msg in user_turns:
        print(f"\n👤 User: {msg}")
        reply = bot.process(msg)
        print(f"🤖 Bot:  {reply}")
        print(f"   📋 {bot.get_status()}")

    print("\n✅ Module 03 Example 3 complete!")
