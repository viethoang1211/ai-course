"""
Module 08 - Example 1: End-to-End AI Testing Pipeline
=====================================================
Demonstrates composing multiple AI testing tools into a single
pipeline that analyzes changes, predicts impact, and generates
a test strategy.

Pain Point Solved: "Individual AI testing tools don't work together"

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
# STEP 1: Define pipeline input — a code change scenario
# ============================================================

PIPELINE_INPUT = {
    "commit": {
        "hash": "abc123",
        "author": "alice",
        "message": "Add discount code validation to checkout",
        "diff": """
+def validate_discount_code(code, cart_total):
+    if not code or len(code) > 20:
+        return {"valid": False, "error": "Invalid code format"}
+    discount = db.get_discount(code)
+    if not discount:
+        return {"valid": False, "error": "Code not found"}
+    if discount.min_purchase and cart_total < discount.min_purchase:
+        return {"valid": False, "error": f"Minimum purchase ${discount.min_purchase}"}
+    if discount.expiry < datetime.now():
+        return {"valid": False, "error": "Code expired"}
+    return {"valid": True, "discount_percent": discount.percent}
""",
        "files": ["src/checkout/discount.py", "src/checkout/cart.py"],
    },
    "existing_tests": [
        "test_checkout_happy_path",
        "test_checkout_empty_cart",
        "test_payment_processing",
        "test_cart_total_calculation",
    ],
}

# ============================================================
# STEP 2: Pipeline Stage 1 — Impact Analysis
# ============================================================

def stage_impact_analysis(commit: dict) -> str:
    """Analyze the code change and predict what's affected."""
    prompt = f"""Analyze this code change for testing impact. Be concise.

Commit: {commit['message']}
Files: {', '.join(commit['files'])}
Diff:
{commit['diff']}

Return JSON with:
- risk_level: low/medium/high
- affected_features: list of features
- suggested_test_areas: list of test areas to focus on"""

    response = get_response(
        mock_file="08-ai-testing-pipeline/examples/mock_data/01_testing_pipeline_impact_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=500,
        ),
    )
    return get_mock_content(response)

# ============================================================
# STEP 3: Pipeline Stage 2 — Generate Test Cases
# ============================================================

def stage_generate_tests(commit: dict, impact: str) -> str:
    """Generate targeted test cases based on the change and impact."""
    prompt = f"""Generate 5 test cases for this code change:

Change: {commit['message']}
Code:
{commit['diff']}

Impact Assessment: {impact}

For each test case, provide: ID, scenario, steps (brief), expected result.
Focus on the discount validation logic — positive, negative, and boundary tests."""

    response = get_response(
        mock_file="08-ai-testing-pipeline/examples/mock_data/01_testing_pipeline_tests_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=800,
        ),
    )
    return get_mock_content(response)

# ============================================================
# STEP 4: Pipeline Stage 3 — Generate Summary Report
# ============================================================

def stage_summary_report(commit: dict, impact: str, tests: str) -> str:
    """Generate a summary report combining all pipeline outputs."""
    prompt = f"""Create a brief QA summary report (under 200 words):

## Change
{commit['message']} by {commit['author']}

## Impact Analysis
{impact}

## Generated Tests
{tests}

Format as a concise report a QA lead can scan in 30 seconds."""

    response = get_response(
        mock_file="08-ai-testing-pipeline/examples/mock_data/01_testing_pipeline_summary_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO - Run the full pipeline
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔄 END-TO-END AI TESTING PIPELINE")
    print("=" * 60)

    commit = PIPELINE_INPUT["commit"]
    print(f"\n📝 Input: Commit [{commit['hash']}] {commit['message']}")

    # Stage 1
    print("\n" + "─" * 60)
    print("🔍 Stage 1: Impact Analysis...")
    impact = stage_impact_analysis(commit)
    print(impact)

    # Stage 2
    print("\n" + "─" * 60)
    print("🧪 Stage 2: Generate Test Cases...")
    tests = stage_generate_tests(commit, impact)
    print(tests)

    # Stage 3
    print("\n" + "─" * 60)
    print("📊 Stage 3: Summary Report...")
    summary = stage_summary_report(commit, impact, tests)
    print(summary)

    print("\n" + "=" * 60)
    print("✅ Pipeline complete! 3 stages executed:")
    print("   1. Impact Analysis → Risk assessment")
    print("   2. Test Generation → 5 targeted test cases")
    print("   3. Summary Report → Ready for QA lead review")
    print("=" * 60)
