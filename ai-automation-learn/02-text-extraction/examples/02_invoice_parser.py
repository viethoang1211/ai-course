"""
Module 02 - Example 2: Invoice Parser
=======================================
Parse invoices from different vendors, handling varying formats.

Pain Point Solved: "Extracting structured data from unstructured documents is brittle"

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
# STEP 1: Invoices from different vendors (different formats)
# ============================================================

INVOICES = [
    """INVOICE
Acme Corp | Invoice #INV-2024-789
Bill To: TechStart Inc, 456 Oak Ave, Austin TX
Date: Nov 15, 2024 | Due: Dec 15, 2024
-----
Web Development Services    40 hrs @ $150/hr    $6,000.00
Cloud Hosting (Nov)         1 month             $  299.00
SSL Certificate             1 year              $   49.99
-----
Subtotal: $6,348.99
Tax (8.25%): $523.79
TOTAL DUE: $6,872.78""",

    """---- TAX INVOICE ----
From: Digital Solutions Ltd
Inv No: DS-00123
Issue: 2024/11/10
Payment terms: Net 30

Client: TechStart Inc
       456 Oak Ave, Austin TX

Description                 Qty    Rate      Amount
Mobile App Development       1    $12,000   $12,000.00
QA Testing                   1     $3,500    $3,500.00
Project Management           1     $2,000    $2,000.00
                                   --------  ----------
                                   Subtotal  $17,500.00
                                   GST 10%    $1,750.00
                                   Total     $19,250.00""",
]

INVOICE_PROMPT = """Parse this invoice and extract:
- Vendor name
- Invoice number
- Invoice date
- Due date or payment terms
- Line items (description, quantity, unit price, total)
- Subtotal, tax, and total amount

Invoice:
{invoice}
"""

# ============================================================
# STEP 2: Parse invoices
# ============================================================


def parse_invoice(invoice_text: str) -> str:
    """Parse an invoice into structured fields."""
    messages = [
        {"role": "user", "content": INVOICE_PROMPT.format(invoice=invoice_text)},
    ]

    response = get_response(
        mock_file="02-text-extraction/examples/mock_data/02_invoice_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=600,
        ),
    )
    return get_mock_content(response)


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Invoice Parser Demo")
    print("=" * 60)

    for i, inv in enumerate(INVOICES, 1):
        print(f"\n{'='*40}")
        print(f"Invoice #{i} (different format)")
        print(f"{'='*40}")
        result = parse_invoice(inv)
        print(result)

    print("\n💡 Notice: Same extraction works for completely different invoice formats!")
    print("✅ Module 02 Example 2 complete!")
