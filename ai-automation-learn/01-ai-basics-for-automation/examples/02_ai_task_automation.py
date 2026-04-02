"""
Module 01 - Example 2: AI Task Automation
==========================================
Automate a real-world data processing task: converting
customer feedback into structured, actionable insights.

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
# STEP 1: Sample customer feedback data
# ============================================================

FEEDBACK_ENTRIES = [
    "Love the new dashboard! But the export to CSV is broken — it only downloads the first page.",
    "Your app crashes every time I try to upload files larger than 10MB. Very frustrating.",
    "Great customer support! James resolved my issue in under 5 minutes. 5 stars!",
    "The pricing page is confusing. I couldn't tell the difference between Pro and Enterprise.",
]

ANALYSIS_PROMPT = """Analyze this customer feedback and provide:
- Sentiment (positive/negative/mixed)
- Category (bug, feature_request, praise, ux_issue)
- Priority (low/medium/high/critical)
- One-line summary

Feedback: "{feedback}"

Respond in a concise format."""

# ============================================================
# STEP 2: Process each feedback entry
# ============================================================


def analyze_feedback(feedback: str) -> str:
    """Analyze a single piece of customer feedback."""
    messages = [
        {"role": "user", "content": ANALYSIS_PROMPT.format(feedback=feedback)},
    ]

    response = get_response(
        mock_file="01-ai-basics-for-automation/examples/mock_data/02_task_automation_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=200,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Customer Feedback Automation")
    print("=" * 60)

    for i, feedback in enumerate(FEEDBACK_ENTRIES, 1):
        print(f"\n--- Feedback #{i} ---")
        print(f"📝 \"{feedback[:70]}...\"" if len(feedback) > 70 else f"📝 \"{feedback}\"")
        analysis = analyze_feedback(feedback)
        print(f"🤖 {analysis}")

    print(f"\n📊 Processed {len(FEEDBACK_ENTRIES)} feedback entries")
    print("✅ Module 01 Example 2 complete!")
