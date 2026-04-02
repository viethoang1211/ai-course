"""
Module 02 - Example 1: Basic AI Code Review
============================================
Send code to AI for review and get structured feedback
covering security, quality, and style issues.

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
# STEP 1: Define code to review (with deliberate issues)
# ============================================================

CODE_TO_REVIEW = '''
def get_user(user_id):
    conn = sqlite3.connect("prod.db")
    query = f"SELECT * FROM users WHERE id = {user_id}"
    result = conn.execute(query).fetchone()
    conn.close()
    return {"name": result[0], "email": result[1], "password": result[2]}

def process_payment(amount, card_number):
    print(f"Processing payment: card={card_number}, amount={amount}")
    if amount > 0:
        response = requests.post("http://payment-api.com/charge",
                                 json={"amount": amount, "card": card_number})
        return response.json()
    return None
'''

# ============================================================
# STEP 2: Ask AI to review the code
# ============================================================

REVIEW_PROMPT = """Review this Python code and provide feedback as a structured list.
For each issue found, include:
- **Severity**: Critical / High / Medium / Low
- **Category**: Security / Bug / Performance / Style / Maintainability
- **Line/Area**: Where the issue is
- **Issue**: What's wrong
- **Fix**: How to fix it

Code:
```python
{code}
```

List all issues found, ordered by severity (critical first)."""


def review_code(code: str) -> str:
    """Submit code for AI review."""
    messages = [{"role": "user", "content": REVIEW_PROMPT.format(code=code)}]
    response = get_response(
        mock_file="02-ai-code-review/examples/mock_data/01_basic_code_review_response.json",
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
    print("🔍 AI CODE REVIEW")
    print("=" * 60)
    print("\n📝 Code to review:")
    print(CODE_TO_REVIEW)
    print("⏳ Reviewing with AI...")
    result = review_code(CODE_TO_REVIEW)
    print("\n📋 Review Results:")
    print("-" * 60)
    print(result)
    print("\n" + "=" * 60)
    print("💡 AI catches SQL injection, credential logging, and HTTP")
    print("   insecurity in seconds — issues that tired reviewers miss.")
    print("=" * 60)
