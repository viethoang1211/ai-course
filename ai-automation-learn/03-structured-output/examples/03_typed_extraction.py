"""
Module 03 - Example 3: Typed Extraction
=========================================
Build type-safe extraction with parsing and conversion.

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
# STEP 1: Define typed extraction schema
# ============================================================

ORDER_TEXT = """
Customer: John Smith (john@example.com)
Order placed: November 20, 2024
Items:
  - Wireless Mouse x2 @ $29.99
  - USB-C Hub x1 @ $45.00
  - Monitor Stand x1 @ $89.99
Shipping: Express ($12.99)
Discount: 10% off (code: SAVE10)
"""

TYPED_PROMPT = """Extract order details from this text. Return JSON with these typed fields:
{{
    "customer_name": "string",
    "customer_email": "string",
    "order_date": "YYYY-MM-DD string",
    "items": [
        {{"name": "string", "quantity": integer, "unit_price": float}}
    ],
    "shipping_cost": float,
    "discount_percent": integer,
    "discount_code": "string"
}}

Return ONLY valid JSON.

Order text: "{text}"
"""

# ============================================================
# STEP 2: Parse with type coercion
# ============================================================


def coerce_types(data: dict) -> dict:
    """Coerce extracted values to expected types."""
    if "shipping_cost" in data:
        data["shipping_cost"] = float(data["shipping_cost"])
    if "discount_percent" in data:
        data["discount_percent"] = int(data["discount_percent"])
    if "items" in data:
        for item in data["items"]:
            item["quantity"] = int(item.get("quantity", 1))
            item["unit_price"] = float(item.get("unit_price", 0))
    return data


def calculate_total(data: dict) -> float:
    """Calculate order total from extracted data."""
    subtotal = sum(
        item["quantity"] * item["unit_price"] for item in data.get("items", [])
    )
    discount = subtotal * data.get("discount_percent", 0) / 100
    shipping = data.get("shipping_cost", 0)
    return round(subtotal - discount + shipping, 2)


def extract_order(text: str) -> dict:
    """Extract typed order data from text."""
    messages = [
        {"role": "user", "content": TYPED_PROMPT.format(text=text)},
    ]

    response = get_response(
        mock_file="03-structured-output/examples/mock_data/03_typed_extraction_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=400,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        data = json.loads(content)
        return coerce_types(data)
    except (json.JSONDecodeError, ValueError) as e:
        return {"error": str(e)}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Typed Extraction Demo")
    print("=" * 60)

    print("\n📦 Order text:")
    print(ORDER_TEXT.strip())

    result = extract_order(ORDER_TEXT)

    print("\n🤖 Extracted (typed) data:")
    print(json.dumps(result, indent=2))

    if "error" not in result:
        total = calculate_total(result)
        print(f"\n💰 Calculated total: ${total}")
        print(f"   Items: {len(result.get('items', []))}")
        print(f"   Discount: {result.get('discount_percent', 0)}%")

    print("\n✅ Module 03 Example 3 complete!")
