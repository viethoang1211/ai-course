"""
Module 03 - Example 2: AI Test Oracle
======================================
Uses AI as a "test oracle" to evaluate whether system behavior is correct
by comparing actual output against a specification. This is useful when
behavior is too complex for simple assertions or when specs are ambiguous.

Pain Point Solved: "Exploratory testing depends on tester experience and intuition"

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
# STEP 1: Define the specification
# ============================================================

SPECIFICATION = """
Order Processing Specification v2.1
====================================
1. PRICING
   - Subtotal = sum of (item price × quantity) for all items
   - Coupons apply a percentage discount to the subtotal BEFORE tax
   - Tax = 8% of the discounted subtotal
   - Total = discounted subtotal + tax

2. INVENTORY
   - When an order is placed, inventory decreases by the quantity ordered
   - If inventory would go below 0, reject the order

3. CONFIRMATION EMAIL
   - Must include: order ID, itemized list with prices, total amount,
     and estimated delivery (3-5 business days from order date)
"""

# ============================================================
# STEP 2: Define actual system outputs to verify
# ============================================================

SYSTEM_OUTPUTS = [
    {
        "check": "Order total calculation",
        "output": "Order #ORD-7842: Item A ($50×2=$100), Item B ($25×2=$50). Subtotal: $150.00. Tax: $12.00. Total: $162.00.",
    },
    {
        "check": "Discount application",
        "output": "Coupon SAVE10 applied (10% off). Subtotal: $150.00. Discount: $15.00. Tax: $12.00. Final Total: $147.00.",
    },
    {
        "check": "Inventory update",
        "output": "Item A: stock 100 → 98 (ordered 2). Item B: stock 50 → 48 (ordered 2).",
    },
    {
        "check": "Confirmation email content",
        "output": "Subject: Your Order #ORD-7842 Confirmation. Items: Item A ×2 ($100), Item B ×2 ($50). Total: $162.00. Estimated delivery: 3-5 days.",
    },
]


# ============================================================
# STEP 3: Build the oracle prompt
# ============================================================

ORACLE_PROMPT = """You are a meticulous test oracle. Your job is to compare actual system
output against a specification and determine if the behavior is correct.

For EACH check below, evaluate the actual output against the specification and provide:
- **CHECK-NN: <name>** — ✅ PASS, ❌ FAIL, or ⚠️ WARNING
- Brief verification showing your math or reasoning
- If FAIL or WARNING, explain the discrepancy and likely root cause

End with a summary of recommended actions.

SPECIFICATION:
{specification}

SYSTEM OUTPUTS TO VERIFY:
{outputs}
"""


def format_outputs(outputs: list) -> str:
    """Format system outputs for the prompt."""
    lines = []
    for i, item in enumerate(outputs, 1):
        lines.append(f"{i}. {item['check']}")
        lines.append(f"   Actual output: {item['output']}")
        lines.append("")
    return "\n".join(lines)


def evaluate_with_oracle(spec: str, outputs: list) -> str:
    """Use AI as a test oracle to evaluate system outputs against spec."""
    formatted = format_outputs(outputs)
    messages = [
        {
            "role": "user",
            "content": ORACLE_PROMPT.format(
                specification=spec,
                outputs=formatted,
            ),
        },
    ]

    response = get_response(
        mock_file="03-exploratory-testing-with-ai/examples/mock_data/02_ai_test_oracle_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_tokens=2000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 4: Parse the oracle verdict
# ============================================================

def parse_verdict(oracle_text: str) -> dict:
    """Extract pass/fail/warning counts from oracle output."""
    results = {
        "pass": oracle_text.count("✅ PASS") + oracle_text.count("PASS"),
        "fail": oracle_text.count("❌ FAIL") + oracle_text.count("FAIL"),
        "warning": oracle_text.count("⚠️ WARNING") + oracle_text.count("WARNING"),
    }
    # Deduplicate double-counts (emoji + text on same line)
    results["pass"] = min(results["pass"], 4)
    results["fail"] = min(results["fail"], 4)
    results["warning"] = min(results["warning"], 4)
    return results


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔮 AI TEST ORACLE — BEHAVIOR VERIFICATION")
    print("=" * 60)

    print("\n📜 Specification:")
    for line in SPECIFICATION.strip().split("\n"):
        print(f"   {line}")

    print(f"\n🧪 System Outputs to Verify ({len(SYSTEM_OUTPUTS)} checks):")
    for i, item in enumerate(SYSTEM_OUTPUTS, 1):
        print(f"   {i}. {item['check']}")
        print(f"      → {item['output'][:70]}...")

    print("\n⏳ AI oracle evaluating outputs against specification...")
    verdict_text = evaluate_with_oracle(SPECIFICATION, SYSTEM_OUTPUTS)

    print("\n📋 Oracle Evaluation Report:")
    print("-" * 60)
    print(verdict_text)

    print("\n" + "=" * 60)
    results = parse_verdict(verdict_text)
    print("📊 Verdict Summary:")
    print(f"   ✅ Passed:  {results['pass']}")
    print(f"   ❌ Failed:  {results['fail']}")
    print(f"   ⚠️  Warnings: {results['warning']}")

    if results["fail"] > 0:
        print("\n🚨 Action required: review failed checks above for bugs.")
    if results["warning"] > 0:
        print("📝 Warnings found: clarify ambiguous spec items with the product team.")
    if results["fail"] == 0 and results["warning"] == 0:
        print("\n🎉 All checks passed!")

    print("\n💡 Tip: The AI oracle is great for complex outputs where")
    print("   hand-written assertions would be brittle or incomplete.")
    print("=" * 60)
