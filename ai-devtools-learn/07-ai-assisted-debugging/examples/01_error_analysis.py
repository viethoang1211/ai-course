"""
Module 07 - Example 1: Error Analysis
======================================
Analyze error messages and stack traces with AI to understand
the root cause and get debugging guidance.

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
# STEP 1: Sample error/stack trace
# ============================================================

STACK_TRACE = """
Traceback (most recent call last):
  File "src/api/orders.py", line 45, in create_order
    order = order_service.create(user_id, items, payment_method)
  File "src/services/order_service.py", line 78, in create
    payment = self.payment_repo.charge(payment_method, total)
  File "src/repositories/payment_repo.py", line 23, in charge
    response = self.gateway.process(method, amount)
  File "src/integrations/stripe_gateway.py", line 56, in process
    result = stripe.PaymentIntent.create(amount=int(amount * 100), currency="usd")
  File "venv/lib/python3.11/site-packages/stripe/api_resources/payment_intent.py", line 89
    raise stripe.error.InvalidRequestError("Amount must be at least 50 cents")
stripe.error.InvalidRequestError: Amount must be at least 50 cents. Request id: req_abc123
"""

ANALYZE_PROMPT = """Analyze this error and provide:
1. **Root Cause**: What actually went wrong
2. **Call Chain**: Simplified explanation of how we got here
3. **Fix Options**: 2-3 ways to fix this
4. **Prevention**: How to prevent this in the future

Error:
{error}"""


def analyze_error(error: str) -> str:
    messages = [{"role": "user", "content": ANALYZE_PROMPT.format(error=error)}]
    response = get_response(
        mock_file="07-ai-assisted-debugging/examples/mock_data/01_error_analysis_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=1000,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("🔥 AI ERROR ANALYSIS")
    print("=" * 60)
    print("\n❌ Error:")
    print(STACK_TRACE)
    print("⏳ Analyzing...")
    result = analyze_error(STACK_TRACE)
    print("📋 Analysis:")
    print("-" * 60)
    print(result)
    print("=" * 60)
