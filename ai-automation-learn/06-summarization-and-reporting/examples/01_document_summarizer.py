"""
Module 06 - Example 1: Document Summarizer
=============================================
Summarize long documents into key points using AI.

Pain Point Solved: "Reading through large volumes of data/docs is too slow"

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
# STEP 1: Long document to summarize
# ============================================================

LONG_DOCUMENT = """
Q3 2024 Engineering Report

Project Alpha launched successfully on September 15 after a 6-month development
cycle. The team delivered all 12 planned features, with 3 additional features
added during development based on beta feedback. User adoption reached 15,000
active users within the first month, exceeding the target of 10,000.

Performance metrics show the system handles 500 requests/second with p99
latency under 200ms. Database queries were optimized in Sprint 8, reducing
average response time by 40%. Zero critical incidents were reported in
production during Q3.

The frontend team completed the React migration from Angular, achieving a
30% reduction in bundle size and 25% improvement in Lighthouse scores.
The mobile app beta launched on iOS with Android following in October.

Infrastructure costs decreased by 15% after migration to spot instances
for non-critical workloads. The DevOps team automated 90% of deployment
processes, reducing deploy time from 45 minutes to 8 minutes.

Key challenges included an unexpected dependency vulnerability (CVE-2024-1234)
requiring an emergency patch, and a 3-day delay in the payment integration
due to API changes from the payment provider.

Headcount: Team grew from 12 to 16 engineers. Two senior hires started in
August focusing on platform reliability. Attrition: one engineer departed
in July (backfilled in September).

Q4 priorities: Scale to 50,000 users, launch Android app, implement
real-time collaboration features, and complete SOC 2 compliance audit.
"""

SUMMARY_PROMPT = """Summarize this report in {style}.

Report:
{document}
"""

# ============================================================
# STEP 2: Summarize with different styles
# ============================================================

STYLES = {
    "bullet_points": "5-7 bullet points highlighting key metrics and decisions",
    "executive": "a 2-3 sentence executive summary for leadership",
}


def summarize(document: str, style: str) -> str:
    """Summarize a document in the specified style."""
    messages = [
        {
            "role": "user",
            "content": SUMMARY_PROMPT.format(style=STYLES[style], document=document),
        },
    ]

    response = get_response(
        mock_file="06-summarization-and-reporting/examples/mock_data/01_summarizer_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=400,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Document Summarizer Demo")
    print("=" * 60)

    print(f"\n📄 Input: Q3 Engineering Report ({len(LONG_DOCUMENT.split())} words)")

    for style_name in STYLES:
        print(f"\n--- {style_name.replace('_', ' ').title()} ---")
        result = summarize(LONG_DOCUMENT, style_name)
        print(result)

    print("\n✅ Module 06 Example 1 complete!")
