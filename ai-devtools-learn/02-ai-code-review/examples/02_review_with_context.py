"""
Module 02 - Example 2: Code Review with Project Context
========================================================
Shows how providing project-specific context (coding standards,
architecture patterns) dramatically improves AI code review quality.

Pain Point Solved: "Code review is time-consuming and inconsistent"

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
# STEP 1: Define project context and coding standards
# ============================================================

PROJECT_CONTEXT = """
Project Coding Standards:
- Use type hints on all function signatures
- Use context managers for database connections (no manual close)
- All database queries must use parameterized queries
- Sensitive data (passwords, tokens) must never be returned in API responses
- Use HTTPS for all external API calls
- All functions must have docstrings
- Use logging module instead of print statements
- Error handling: catch specific exceptions, never bare except
"""

CODE_TO_REVIEW = '''
def get_user(user_id):
    conn = sqlite3.connect("prod.db")
    query = f"SELECT * FROM users WHERE id = {user_id}"
    result = conn.execute(query).fetchone()
    conn.close()
    return {"name": result[0], "email": result[1], "password": result[2]}
'''

# ============================================================
# STEP 2: Review with and without context
# ============================================================

REVIEW_WITH_CONTEXT_PROMPT = """Review this code against our project coding standards.

**Project Standards:**
{standards}

**Code to Review:**
```python
{code}
```

For each violation of our standards, list:
- **Standard Violated**: Which specific standard
- **Issue**: What's wrong
- **Fix**: Corrected code snippet"""


def review_with_context(code: str, standards: str) -> str:
    """Review code with project-specific context."""
    messages = [
        {"role": "user", "content": REVIEW_WITH_CONTEXT_PROMPT.format(
            standards=standards, code=code
        )},
    ]
    response = get_response(
        mock_file="02-ai-code-review/examples/mock_data/02_review_with_context_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=1500,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔍 CODE REVIEW WITH PROJECT CONTEXT")
    print("=" * 60)
    print("\n📏 Project Standards:")
    for line in PROJECT_CONTEXT.strip().split("\n"):
        if line.strip().startswith("-"):
            print(f"  {line.strip()}")
    print(f"\n📝 Code to review:")
    print(CODE_TO_REVIEW)
    print("⏳ Reviewing against project standards...")
    result = review_with_context(CODE_TO_REVIEW, PROJECT_CONTEXT)
    print("\n📋 Standards-Based Review:")
    print("-" * 60)
    print(result)
    print("\n" + "=" * 60)
    print("💡 Context-aware review catches project-specific violations,")
    print("   not just generic code quality issues.")
    print("=" * 60)
