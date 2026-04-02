"""
Module 04 - Example 3: Changelog from Commits
==============================================
Generate a structured changelog from git commit messages,
grouping by category and highlighting breaking changes.

Pain Point Solved: "Writing and maintaining docs is tedious and always outdated"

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
# STEP 1: Simulated git log
# ============================================================

GIT_COMMITS = [
    "feat: add user authentication with JWT tokens",
    "fix: resolve cart total rounding error for decimal prices",
    "feat: implement product search with pagination",
    "chore: update dependencies to latest versions",
    "fix: prevent SQL injection in user lookup query",
    "feat!: change API response format from XML to JSON (BREAKING)",
    "docs: update API documentation for new endpoints",
    "perf: optimize database queries with connection pooling",
    "fix: handle null email in user registration",
    "feat: add email notifications for order status changes",
    "refactor: extract payment logic into separate service",
    "test: add integration tests for checkout flow",
]

CHANGELOG_PROMPT = """Generate a changelog from these git commits. Group by:
- 🚀 Features (feat)
- 🐛 Bug Fixes (fix)
- ⚡ Performance (perf)
- 🔧 Maintenance (chore, refactor, docs, test)
- ⚠️ Breaking Changes (marked with !)

Commits:
{commits}

Format as markdown. Highlight breaking changes prominently."""


def generate_changelog(commits: list) -> str:
    commits_text = "\n".join(f"- {c}" for c in commits)
    messages = [{"role": "user", "content": CHANGELOG_PROMPT.format(commits=commits_text)}]
    response = get_response(
        mock_file="04-documentation-generation/examples/mock_data/03_changelog_from_commits_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=1000,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("📋 CHANGELOG FROM GIT COMMITS")
    print("=" * 60)
    print(f"\n📝 {len(GIT_COMMITS)} commits to process:")
    for c in GIT_COMMITS[:5]:
        print(f"  • {c}")
    print(f"  ... and {len(GIT_COMMITS) - 5} more")
    print("\n⏳ Generating changelog...")
    result = generate_changelog(GIT_COMMITS)
    print("\n📋 Generated Changelog:")
    print("-" * 60)
    print(result)
    print("=" * 60)
