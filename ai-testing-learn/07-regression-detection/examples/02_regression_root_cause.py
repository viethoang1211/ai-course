"""
Module 07 - Example 2: Regression Root Cause Analysis
=====================================================
Demonstrates using AI to correlate test failures with recent
code changes to find the commit that caused a regression.

Pain Point Solved: "Finding what broke and why requires deep investigation"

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
# STEP 1: Define the regression scenario
# ============================================================

REGRESSION = {
    "failing_tests": [
        {
            "test": "test_login_returns_token",
            "error": "AssertionError: Expected response to contain 'session_id', "
                     "got keys: ['access_token', 'refresh_token']",
        },
        {
            "test": "test_authenticated_endpoint_access",
            "error": "HTTP 401 Unauthorized. Header 'Cookie: session_id=...' "
                     "not recognized by server.",
        },
        {
            "test": "test_logout_destroys_session",
            "error": "AttributeError: 'Authenticator' object has no attribute "
                     "'destroy_session'. Did you mean 'revoke_token'?",
        },
    ],
    "recent_commits": [
        {
            "hash": "abc1234",
            "author": "alice",
            "date": "2025-03-14",
            "message": "Update product image thumbnails",
            "files": ["src/services/image_service.py", "templates/product_card.html"],
        },
        {
            "hash": "def5678",
            "author": "bob",
            "date": "2025-03-14",
            "message": "Refactor auth from sessions to JWT tokens",
            "files": [
                "src/auth/authenticator.py",
                "src/auth/token_manager.py",
                "src/middleware/auth_middleware.py",
                "src/config/auth.py",
            ],
        },
        {
            "hash": "ghi9012",
            "author": "carol",
            "date": "2025-03-15",
            "message": "Add caching to search results",
            "files": ["src/services/search_service.py", "src/cache/redis_client.py"],
        },
        {
            "hash": "jkl3456",
            "author": "dave",
            "date": "2025-03-15",
            "message": "Fix typos in email templates",
            "files": ["templates/emails/welcome.html", "templates/emails/reset.html"],
        },
    ],
}

# ============================================================
# STEP 2: Ask AI to find the root cause
# ============================================================

ROOT_CAUSE_PROMPT = """You are a senior QA engineer investigating a regression. The following
tests started failing after a deployment. Analyze the test failures and recent commits
to identify the most likely root cause.

**Failing Tests:**
{failures}

**Recent Commits (newest first):**
{commits}

Provide:
1. **Primary Suspect**: Which commit most likely caused the regression and why
2. **Confidence**: High/Medium/Low with explanation
3. **Evidence**: Specific correlations between the failures and the commit
4. **Recommended Fix**: What should the developer do
5. **Secondary Investigation**: Any other commits worth checking"""


def find_regression_cause(regression: dict) -> str:
    """Use AI to find the root cause of a regression."""
    failures_text = "\n".join(
        f"- {f['test']}: {f['error']}" for f in regression["failing_tests"]
    )
    commits_text = "\n".join(
        f"- [{c['hash']}] {c['date']} by {c['author']}: {c['message']}\n"
        f"  Files: {', '.join(c['files'])}"
        for c in regression["recent_commits"]
    )

    messages = [
        {
            "role": "user",
            "content": ROOT_CAUSE_PROMPT.format(
                failures=failures_text, commits=commits_text
            ),
        },
    ]

    response = get_response(
        mock_file="07-regression-detection/examples/mock_data/02_regression_root_cause_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=1500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔎 REGRESSION ROOT CAUSE ANALYSIS")
    print("=" * 60)

    print(f"\n❌ {len(REGRESSION['failing_tests'])} tests failing:")
    for f in REGRESSION["failing_tests"]:
        print(f"  • {f['test']}")
        print(f"    Error: {f['error'][:70]}...")

    print(f"\n📝 {len(REGRESSION['recent_commits'])} recent commits:")
    for c in REGRESSION["recent_commits"]:
        print(f"  [{c['hash']}] {c['message']} ({len(c['files'])} files)")

    print("\n⏳ Analyzing regression with AI...")
    analysis = find_regression_cause(REGRESSION)

    print("\n📋 Root Cause Analysis:")
    print("-" * 60)
    print(analysis)

    print("\n" + "=" * 60)
    print("💡 Key Insight: AI correlates 'session_id' in test errors")
    print("   with the 'sessions to JWT' commit — pinpointing the exact")
    print("   commit without manual git bisect.")
    print("=" * 60)
