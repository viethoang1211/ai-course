"""
Module 05 - Example 2: Address Normalizer
===========================================
Normalize inconsistent address formats using AI.

Pain Point Solved: "Messy data requires custom rules for every format"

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
# STEP 1: Messy addresses
# ============================================================

ADDRESSES = [
    "456 oak ave, ste 200, austin tx 78701",
    "456 Oak Avenue Suite #200 Austin, Texas",
    "456 Oak Ave.\nSuite 200\nAustin, TX  78701-1234",
]

NORMALIZE_PROMPT = """Normalize this address into a standard format.
Return JSON:
{{
    "street": "street number and name",
    "unit": "suite/apt number or null",
    "city": "city name",
    "state": "2-letter state code",
    "zip": "ZIP code or null",
    "formatted": "single-line formatted address"
}}

Address: "{address}"
"""

# ============================================================
# STEP 2: Normalize addresses
# ============================================================


def normalize_address(address: str) -> dict:
    """Normalize an address into standard components."""
    messages = [
        {"role": "user", "content": NORMALIZE_PROMPT.format(address=address)},
    ]

    response = get_response(
        mock_file="05-data-cleaning/examples/mock_data/02_address_normalizer_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=200,
            response_format={"type": "json_object"},
        ),
    )

    content = get_mock_content(response)
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        return {"formatted": address, "error": "normalization failed"}


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Address Normalizer Demo")
    print("=" * 60)

    print("\n3 different formats of the SAME address:\n")
    for i, addr in enumerate(ADDRESSES, 1):
        print(f"--- Format #{i} ---")
        print(f"❌ Input:  \"{addr}\"")
        result = normalize_address(addr)
        print(f"✅ Output: \"{result.get('formatted', '')}\"")
        print(f"   Parts:  {result.get('street')} | {result.get('unit')} | {result.get('city')}, {result.get('state')} {result.get('zip')}")
        print()

    print("💡 All three inputs normalized to the same structured format!")
    print("✅ Module 05 Example 2 complete!")
