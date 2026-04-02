"""
Module 07 - Example 2: Fix Suggestions
=======================================
Get AI-powered fix suggestions for bugs, including corrected
code snippets and explanations.

Pain Point Solved: "Debugging is trial-and-error when stack traces are cryptic"

Requirements:
    pip install openai

Mock Mode:
    Runs with pre-cached responses when no API key is configured.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from utils.llm_client import get_client, get_model
from utils.mock_responses import get_response, get_mock_content

client = get_client()
model = get_model()

# ============================================================
# STEP 1: Buggy code with context
# ============================================================

BUGGY_CODE = '''
def calculate_discount(items, coupon_code):
    """Apply coupon discount to items."""
    subtotal = sum(item["price"] * item["qty"] for item in items)
    coupon = db.get_coupon(coupon_code)
    discounted = subtotal * (1 - coupon.discount_percent / 100)
    return round(discounted, 2)
'''

BUG_REPORT = """
Bug: calculate_discount crashes with AttributeError: 'NoneType' has no attribute 'discount_percent'
When: User enters invalid coupon code "EXPIRED2024"
Expected: Should return original subtotal or error message
"""

FIX_PROMPT = """Given this buggy code and bug report, suggest a fix.

Code:
```python
{code}
```

Bug Report: {bug}

Provide:
1. **Root Cause**: Why this fails
2. **Fixed Code**: Complete corrected function
3. **What Changed**: Brief explanation
4. **Edge Cases**: Other scenarios to handle"""


def suggest_fix(code: str, bug: str) -> str:
    messages = [{"role": "user", "content": FIX_PROMPT.format(code=code, bug=bug)}]
    response = get_response(
        mock_file="07-ai-assisted-debugging/examples/mock_data/02_fix_suggestions_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=1000,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("🔧 AI FIX SUGGESTIONS")
    print("=" * 60)
    print("\n📝 Buggy Code:")
    print(BUGGY_CODE)
    print(f"🐛 Bug: {BUG_REPORT.strip()}")
    print("\n⏳ Generating fix...")
    result = suggest_fix(BUGGY_CODE, BUG_REPORT)
    print("\n📋 Suggested Fix:")
    print("-" * 60)
    print(result)
    print("=" * 60)
