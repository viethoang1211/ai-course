"""
Module 05 - Example 1: PR Summary
==================================
Generate a human-readable summary of a large pull request,
highlighting key changes, impact, and areas needing attention.

Pain Point Solved: "Large PRs are hard to review and understand"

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
# STEP 1: Simulate a large PR
# ============================================================

PR_DATA = {
    "title": "feat: Add user notifications system",
    "author": "alice",
    "files_changed": 12,
    "additions": 450,
    "deletions": 30,
    "files": [
        "src/notifications/service.py (+180)",
        "src/notifications/templates.py (+85)",
        "src/notifications/channels.py (+120)",
        "src/models/notification.py (+45)",
        "src/api/notification_routes.py (+60)",
        "src/config/notifications.py (+25)",
        "src/models/user.py (+8, -3)",
        "src/api/user_routes.py (+12, -5)",
        "tests/test_notifications.py (+95)",
        "requirements.txt (+2, -0)",
        "docs/api.md (+18, -2)",
        "alembic/versions/add_notifications.py (+20)",
    ],
    "description": "Adds a notification system supporting email and SMS channels. "
                   "Users can configure preferences. Includes database migration.",
}

SUMMARY_PROMPT = """Summarize this pull request for a reviewer. Include:
1. **Overview**: What this PR does in 2 sentences
2. **Key Changes**: Most important changes grouped by area
3. **Review Focus**: What needs the most careful review
4. **Risk Assessment**: Potential risks or concerns

PR: {title} by {author}
{files_changed} files changed, +{additions} -{deletions}

Files:
{files}

Description: {description}"""


def summarize_pr(pr: dict) -> str:
    files_text = "\n".join(f"  {f}" for f in pr["files"])
    messages = [{"role": "user", "content": SUMMARY_PROMPT.format(
        files=files_text, **{k: v for k, v in pr.items() if k != "files"}
    )}]
    response = get_response(
        mock_file="05-pr-analysis/examples/mock_data/01_pr_summary_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=1000,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("📋 PR SUMMARY GENERATOR")
    print("=" * 60)
    print(f"\n🔀 PR: {PR_DATA['title']}")
    print(f"   {PR_DATA['files_changed']} files, +{PR_DATA['additions']} -{PR_DATA['deletions']}")
    print("\n⏳ Generating summary...")
    result = summarize_pr(PR_DATA)
    print("\n📋 Summary:")
    print("-" * 60)
    print(result)
    print("=" * 60)
