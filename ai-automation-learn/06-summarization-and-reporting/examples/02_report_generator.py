"""
Module 06 - Example 2: Report Generator
==========================================
Generate structured reports from raw data using AI.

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
# STEP 1: Raw data to report on
# ============================================================

SALES_DATA = """
Sales Data - November 2024:
- Product A: 1,234 units sold, $61,700 revenue, 12% return rate
- Product B: 856 units sold, $42,800 revenue, 3% return rate
- Product C: 2,100 units sold, $31,500 revenue, 8% return rate
- Product D: 445 units sold, $89,000 revenue, 1% return rate
- Total revenue: $225,000 (up 18% from October)
- Top region: West Coast (42% of sales)
- Customer satisfaction: 4.2/5 average
- New customers: 340 (up 25% MoM)
"""

REPORT_TEMPLATE = """Generate a structured monthly sales report from this data.
Use these sections:
1. Executive Summary (2-3 sentences)
2. Key Metrics (top 5 numbers that matter)
3. Product Performance (brief analysis of each product)
4. Recommendations (2-3 actionable suggestions)

Data:
{data}
"""

# ============================================================
# STEP 2: Generate report
# ============================================================


def generate_report(data: str) -> str:
    """Generate a structured report from raw data."""
    messages = [
        {"role": "user", "content": REPORT_TEMPLATE.format(data=data)},
    ]

    response = get_response(
        mock_file="06-summarization-and-reporting/examples/mock_data/02_report_generator_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=800,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Report Generator Demo")
    print("=" * 60)

    print("\n📊 Input: Raw sales data")
    print(SALES_DATA.strip())

    print("\n" + "=" * 60)
    print("📋 Generated Report:")
    print("=" * 60)
    report = generate_report(SALES_DATA)
    print(report)

    print("\n✅ Module 06 Example 2 complete!")
