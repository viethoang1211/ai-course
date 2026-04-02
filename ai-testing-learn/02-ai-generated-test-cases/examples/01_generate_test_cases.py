"""
Module 02 - Example 1: Generate Test Cases from Feature Description
===================================================================
Demonstrates how to use AI to generate comprehensive test cases
from a plain-text feature description, organized by category.

Pain Point Solved: "Writing test cases manually is slow and misses edge cases"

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
# STEP 1: Define a feature description
# ============================================================

FEATURE = """
Feature: Shopping Cart
- Users can add products to their cart
- Users can update quantity (1-99) for each item
- Users can remove items from the cart
- Cart displays subtotal, tax (8%), and total
- Users can apply one coupon code for a percentage discount
- Cart persists across browser sessions (stored server-side)
- Empty cart shows a "Continue Shopping" link
"""

# ============================================================
# STEP 2: Create a prompt that generates structured test cases
# ============================================================

TEST_GENERATION_PROMPT = """You are a senior QA engineer. Given the feature description below,
generate test cases organized into these categories:

1. **Positive Tests** (happy path scenarios)
2. **Negative Tests** (invalid inputs, error conditions)
3. **Boundary Tests** (edge values, limits)
4. **Integration Tests** (interactions between features)

For each test case, provide:
- **ID**: TC-{category initial}{number} (e.g., TC-P01, TC-N01, TC-B01, TC-I01)
- **Scenario**: What is being tested
- **Steps**: Numbered steps to execute
- **Expected Result**: What should happen

Feature Description:
{feature}

Generate at least 3 test cases per category."""


def generate_test_cases(feature: str) -> str:
    """Generate structured test cases from a feature description."""
    messages = [
        {
            "role": "user",
            "content": TEST_GENERATION_PROMPT.format(feature=feature),
        },
    ]

    response = get_response(
        mock_file="02-ai-generated-test-cases/examples/mock_data/01_generate_test_cases_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.4,
            max_tokens=2000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Show coverage analysis
# ============================================================

def analyze_coverage(test_cases: str) -> dict:
    """Simple analysis of test case coverage by category."""
    categories = {
        "Positive": test_cases.count("TC-P"),
        "Negative": test_cases.count("TC-N"),
        "Boundary": test_cases.count("TC-B"),
        "Integration": test_cases.count("TC-I"),
    }
    return categories


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🧪 AI-GENERATED TEST CASES FROM FEATURE DESCRIPTION")
    print("=" * 60)

    print(f"\n📝 Feature Description:")
    print(FEATURE)

    print("\n⏳ Generating test cases with AI...")
    test_cases = generate_test_cases(FEATURE)

    print("\n📋 Generated Test Cases:")
    print("-" * 60)
    print(test_cases)

    print("\n" + "=" * 60)
    print("📊 Coverage Analysis:")
    coverage = analyze_coverage(test_cases)
    for category, count in coverage.items():
        bar = "█" * count + "░" * (5 - count)
        print(f"  {category:12s}: {bar} ({count} tests)")

    total = sum(coverage.values())
    print(f"\n  Total test cases generated: {total}")
    print("=" * 60)

    print("\n💡 Tip: Review the AI output and add domain-specific tests")
    print("   that require knowledge of your system's architecture.")
