"""
Module 02 - Example 2: Generate Test Cases from Spec Document
=============================================================
Demonstrates how to transform a structured specification document
into a full test suite with requirement traceability.

Pain Point Solved: "Writing test cases manually is slow and misses edge cases"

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
# STEP 1: Define a structured specification document
# ============================================================

SPEC_DOCUMENT = """
# Password Reset Specification

## REQ-001: Initiate Password Reset
- User clicks "Forgot Password" on the login page
- System displays a form requesting the registered email address
- User submits their email address
- System sends a password reset email within 60 seconds
- Reset link is valid for 24 hours
- If email is not registered, system shows the same success message (no user enumeration)

## REQ-002: Reset Link Validation
- Reset link contains a unique, cryptographically random token
- Each token can only be used once
- Expired tokens show a "link expired" page with option to request a new one
- Tokens from previous reset requests are invalidated when a new one is generated

## REQ-003: Set New Password
- User clicks the valid reset link and sees a "Set New Password" form
- New password must meet complexity requirements (8+ chars, uppercase, number, special char)
- User must enter the new password twice for confirmation
- Passwords must match before submission is allowed
- After successful reset, user is redirected to login page with success message
- All existing sessions for the user are terminated after password reset

## REQ-004: Rate Limiting
- Maximum 3 reset requests per email per hour
- Maximum 10 reset requests per IP per hour
- After limit is reached, return HTTP 429 with retry-after header
"""

# ============================================================
# STEP 2: Extract requirements and generate tests per requirement
# ============================================================

SPEC_TO_TEST_PROMPT = """You are a senior QA engineer creating a test suite from a specification.

For EACH requirement (REQ-001 through REQ-004), generate test cases that provide
full coverage. Use this exact format for each test case:

**{REQ-ID} - TC{number}**: {scenario}
- **Priority**: High/Medium/Low
- **Type**: Positive/Negative/Boundary/Security
- **Precondition**: {setup needed}
- **Steps**:
  1. {step}
  2. {step}
- **Expected**: {expected result}
- **Traceability**: {REQ-ID}

Generate at least 3 test cases per requirement. Focus on:
- Happy paths AND failure paths
- Security implications
- Boundary conditions (timing, rate limits)

Specification:
{spec}"""


def generate_test_suite_from_spec(spec: str) -> str:
    """Generate a full test suite with requirement traceability."""
    messages = [
        {
            "role": "user",
            "content": SPEC_TO_TEST_PROMPT.format(spec=spec),
        },
    ]

    response = get_response(
        mock_file="02-ai-generated-test-cases/examples/mock_data/02_test_case_from_spec_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=3000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# STEP 3: Build a traceability matrix
# ============================================================

def build_traceability_matrix(test_suite: str, requirements: list) -> dict:
    """Map test cases back to requirements for coverage tracking."""
    matrix = {}
    for req in requirements:
        # Count how many test cases reference this requirement
        count = test_suite.count(req)
        matrix[req] = count
    return matrix


REQUIREMENTS = ["REQ-001", "REQ-002", "REQ-003", "REQ-004"]


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("📄 TEST SUITE FROM SPEC DOCUMENT")
    print("=" * 60)

    print(f"\n📝 Specification: Password Reset ({len(REQUIREMENTS)} requirements)")
    for req in REQUIREMENTS:
        # Extract requirement title from spec
        for line in SPEC_DOCUMENT.split("\n"):
            if req in line:
                print(f"  {line.strip()}")
                break

    print("\n⏳ Generating test suite with requirement traceability...")
    test_suite = generate_test_suite_from_spec(SPEC_DOCUMENT)

    print("\n📋 Generated Test Suite:")
    print("-" * 60)
    print(test_suite)

    print("\n" + "=" * 60)
    print("🔗 Requirement Traceability Matrix:")
    print("-" * 60)
    matrix = build_traceability_matrix(test_suite, REQUIREMENTS)
    for req, count in matrix.items():
        status = "✅" if count >= 3 else "⚠️"
        print(f"  {status} {req}: {count} test cases")

    covered = sum(1 for c in matrix.values() if c >= 3)
    print(f"\n  Coverage: {covered}/{len(REQUIREMENTS)} requirements fully covered")
    print("=" * 60)

    print("\n💡 Tip: The traceability matrix helps ensure no requirement")
    print("   is left untested. Review and add domain-specific cases.")
