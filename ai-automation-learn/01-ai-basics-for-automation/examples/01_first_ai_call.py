"""
Module 01 - Example 1: First AI Call for Automation
====================================================
Make your first LLM API call to automate a data processing task.

Pain Point Solved: "I want to automate tasks with AI but don't know the approach"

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
# STEP 1: Define a simple automation task
# ============================================================

RAW_TEXT = """
Meeting Notes - Q4 Planning
Date: November 15, 2024
Attendees: Sarah Chen, Mike Johnson, Lisa Park

Discussed Q4 budget allocation. Agreed to increase marketing spend
by 15%. Sarah will prepare the updated budget by Nov 22.
Mike to finalize the product roadmap by end of month.
Lisa will coordinate with external vendors for the holiday campaign.
Next meeting scheduled for November 29.
"""

EXTRACTION_PROMPT = """Extract the following from these meeting notes:
1. Meeting date
2. List of attendees
3. Key decisions made
4. Action items (who, what, deadline)
5. Next meeting date

Meeting Notes:
{text}
"""

# ============================================================
# STEP 2: Call AI to extract structured info
# ============================================================


def extract_meeting_info(text: str) -> str:
    """Use AI to extract structured information from meeting notes."""
    messages = [
        {"role": "user", "content": EXTRACTION_PROMPT.format(text=text)},
    ]

    response = get_response(
        mock_file="01-ai-basics-for-automation/examples/mock_data/01_first_ai_call_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("First AI Automation Call")
    print("=" * 60)

    print("\n📄 Input: Meeting notes (raw text)")
    print("-" * 40)
    print(RAW_TEXT.strip())

    print("\n🤖 AI Extraction:")
    print("-" * 40)
    result = extract_meeting_info(RAW_TEXT)
    print(result)

    print("\n✅ Module 01 Example 1 complete!")
