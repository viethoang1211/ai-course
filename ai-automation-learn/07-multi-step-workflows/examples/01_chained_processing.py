"""
Module 07 - Example 1: Chained Processing
=============================================
Chain multiple AI calls into a sequential processing pipeline.

Pain Point Solved: "Single AI calls can't handle complex multi-step processes"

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
# STEP 1: Input document for multi-step processing
# ============================================================

RAW_EMAIL = """
From: angry.customer@example.com
Subject: BROKEN PRODUCT!!!

Your stupid widget broke after ONE week!! I paid $89.99 for this
garbage and it just stopped working. The screen went black and
won't turn on. I want my money back NOW or I'm posting negative
reviews everywhere. This is the worst purchase I've ever made.
Order #ORD-9876. Fix this immediately!!!

- Dave
"""

# ============================================================
# STEP 2: Pipeline step functions
# ============================================================


def step_classify(text: str) -> str:
    """Step 1: Classify the email."""
    messages = [
        {"role": "user", "content": f"Classify this email as: complaint, inquiry, praise, or other. Just respond with the category.\n\nEmail: {text}"},
    ]
    response = get_response(
        mock_file="07-multi-step-workflows/examples/mock_data/01_chain_classify_response.json",
        api_call_fn=lambda: client.chat.completions.create(model=model, messages=messages, temperature=0.1, max_tokens=50),
    )
    return get_mock_content(response).strip()


def step_extract(text: str) -> str:
    """Step 2: Extract key details."""
    messages = [
        {"role": "user", "content": f"Extract: customer name, order number, product issue, and desired resolution from this email. Brief format.\n\nEmail: {text}"},
    ]
    response = get_response(
        mock_file="07-multi-step-workflows/examples/mock_data/01_chain_extract_response.json",
        api_call_fn=lambda: client.chat.completions.create(model=model, messages=messages, temperature=0.2, max_tokens=200),
    )
    return get_mock_content(response)


def step_draft_response(category: str, details: str) -> str:
    """Step 3: Draft a response based on classification and extracted details."""
    messages = [
        {"role": "user", "content": f"Draft a professional, empathetic customer service response.\nCategory: {category}\nDetails: {details}\n\nKeep it under 100 words."},
    ]
    response = get_response(
        mock_file="07-multi-step-workflows/examples/mock_data/01_chain_response_response.json",
        api_call_fn=lambda: client.chat.completions.create(model=model, messages=messages, temperature=0.5, max_tokens=200),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Run the pipeline
# ============================================================


def process_email(email_text: str) -> dict:
    """Run the full email processing pipeline."""
    results = {}

    # Step 1: Classify
    print("   🔄 Step 1: Classifying...")
    results["category"] = step_classify(email_text)
    print(f"      → {results['category']}")

    # Step 2: Extract
    print("   🔄 Step 2: Extracting details...")
    results["details"] = step_extract(email_text)
    print(f"      → Done")

    # Step 3: Draft response
    print("   🔄 Step 3: Drafting response...")
    results["response"] = step_draft_response(results["category"], results["details"])
    print(f"      → Done")

    return results


# ============================================================
# Main Demo
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Chained Processing Pipeline Demo")
    print("=" * 60)

    print(f"\n📧 Input email from angry.customer@example.com")
    print("\n🔗 Running 3-step pipeline:")
    result = process_email(RAW_EMAIL)

    print(f"\n📋 Results:")
    print(f"   Category: {result['category']}")
    print(f"\n   Extracted Details:")
    print(f"   {result['details']}")
    print(f"\n   Drafted Response:")
    print(f"   {result['response']}")

    print("\n✅ Module 07 Example 1 complete!")
