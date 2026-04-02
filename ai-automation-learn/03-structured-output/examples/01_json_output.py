"""
Module 03 - Example 1: JSON Output
=====================================
Get reliable JSON output from AI for programmatic use.

Pain Point Solved: "AI outputs are unpredictable text — hard to use programmatically"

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
# STEP 1: Define input data
# ============================================================

PRODUCT_REVIEW = """
I bought this laptop last month and it's been amazing for development work.
The 32GB RAM handles Docker containers without breaking a sweat. Battery
lasts about 6-7 hours with heavy use. Only downside is the trackpad is
a bit small and the speakers are mediocre. Overall, great value at $1,299.
Would definitely recommend for developers.
"""

JSON_PROMPT = """Analyze this product review and return a JSON object with these fields:
- product_type (string)
- sentiment (positive/negative/mixed)
- rating_estimate (1-5)
- pros (array of strings)
- cons (array of strings)
- price_mentioned (number or null)
- would_recommend (boolean)

Return ONLY valid JSON, no other text.

Review: "{review}"
"""

# ============================================================
# STEP 2: Get structured JSON output
# ============================================================


def analyze_review(review: str) -> dict:
    """Analyze a product review and return structured JSON."""
    messages = [
        {"role": "user", "content": JSON_PROMPT.format(review=review)},
    ]

    response = get_response(
        mock_file="03-structured-output/examples/mock_data/01_json_output_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=300,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"error": "Failed to parse JSON", "raw": content}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("JSON Output Demo")
    print("=" * 60)

    print("\n📝 Input review:")
    print(f"   \"{PRODUCT_REVIEW.strip()[:100]}...\"")

    result = analyze_review(PRODUCT_REVIEW)

    print("\n🤖 Structured output:")
    print(json.dumps(result, indent=2))

    print(f"\n📊 Key metrics:")
    print(f"   Sentiment: {result.get('sentiment')}")
    print(f"   Rating: {result.get('rating_estimate')}/5")
    print(f"   Recommend: {result.get('would_recommend')}")
    print(f"   Pros: {len(result.get('pros', []))}, Cons: {len(result.get('cons', []))}")

    print("\n✅ Module 03 Example 1 complete!")
