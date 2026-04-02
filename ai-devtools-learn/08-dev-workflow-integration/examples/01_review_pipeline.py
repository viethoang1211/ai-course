"""
Module 08 - Example 1: Review Pipeline
=======================================
Chain code review, refactoring suggestions, and documentation
into a single automated pipeline.

Pain Point Solved: "Individual AI dev tools don't compose into a smooth workflow"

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
# STEP 1: Code to run through the pipeline
# ============================================================

CODE_INPUT = '''
def proc(d):
    r = []
    for i in d:
        if i["status"] == "active":
            r.append({"n": i["name"], "e": i["email"]})
    return r
'''

# ============================================================
# STEP 2: Pipeline stages
# ============================================================

def stage_review(code: str) -> str:
    messages = [{"role": "user", "content": f"Review this code briefly. List top 3 issues:\n```python\n{code}\n```"}]
    response = get_response(
        mock_file="08-dev-workflow-integration/examples/mock_data/01_review_pipeline_review_response.json",
        api_call_fn=lambda: client.chat.completions.create(model=model, messages=messages, temperature=0.2, max_tokens=500),
    )
    return get_mock_content(response)

def stage_refactor(code: str, review: str) -> str:
    messages = [{"role": "user", "content": f"Refactor this code based on the review feedback.\nCode:\n```python\n{code}\n```\nReview: {review}\nReturn only the refactored code."}]
    response = get_response(
        mock_file="08-dev-workflow-integration/examples/mock_data/01_review_pipeline_refactor_response.json",
        api_call_fn=lambda: client.chat.completions.create(model=model, messages=messages, temperature=0.2, max_tokens=500),
    )
    return get_mock_content(response)

def stage_document(code: str) -> str:
    messages = [{"role": "user", "content": f"Add a Google-style docstring to this function:\n```python\n{code}\n```"}]
    response = get_response(
        mock_file="08-dev-workflow-integration/examples/mock_data/01_review_pipeline_docs_response.json",
        api_call_fn=lambda: client.chat.completions.create(model=model, messages=messages, temperature=0.2, max_tokens=500),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("🔄 AI DEV REVIEW PIPELINE")
    print("=" * 60)
    print("\n📝 Input:")
    print(CODE_INPUT)
    print("─" * 60)
    print("🔍 Stage 1: Review...")
    review = stage_review(CODE_INPUT)
    print(review)
    print("─" * 60)
    print("🔧 Stage 2: Refactor...")
    refactored = stage_refactor(CODE_INPUT, review)
    print(refactored)
    print("─" * 60)
    print("📝 Stage 3: Document...")
    documented = stage_document(refactored)
    print(documented)
    print("=" * 60)
    print("✅ Pipeline complete: Review → Refactor → Document")
