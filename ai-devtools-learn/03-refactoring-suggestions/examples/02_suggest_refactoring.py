"""
Module 03 - Example 2: Suggest Refactoring
==========================================
Get AI-powered refactoring suggestions with before/after code
examples and explanations of the patterns applied.

Pain Point Solved: "Identifying refactoring opportunities requires deep expertise"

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
# STEP 1: Code that needs refactoring
# ============================================================

CODE_TO_REFACTOR = '''
def send_notification(user, event_type):
    if event_type == "signup":
        subject = "Welcome!"
        body = f"Hi {user['name']}, welcome to our platform."
        send_email(user["email"], subject, body)
        if user.get("phone"):
            send_sms(user["phone"], f"Welcome {user['name']}!")
        log_event("notification_sent", {"user": user["id"], "type": "signup"})
    elif event_type == "purchase":
        subject = "Order Confirmed"
        body = f"Hi {user['name']}, your order has been confirmed."
        send_email(user["email"], subject, body)
        if user.get("phone"):
            send_sms(user["phone"], f"Order confirmed, {user['name']}!")
        log_event("notification_sent", {"user": user["id"], "type": "purchase"})
    elif event_type == "password_reset":
        subject = "Password Reset"
        body = f"Hi {user['name']}, click here to reset your password."
        send_email(user["email"], subject, body)
        log_event("notification_sent", {"user": user["id"], "type": "password_reset"})
'''

REFACTOR_PROMPT = """Refactor this Python code. Apply appropriate design patterns.
Show the refactored code and explain each change.

Original code:
```python
{code}
```

Provide:
1. **Refactored Code**: The improved version
2. **Patterns Applied**: Which refactoring patterns you used
3. **Benefits**: Why the refactored version is better"""


def suggest_refactoring(code: str) -> str:
    """Ask AI for refactoring suggestions."""
    messages = [{"role": "user", "content": REFACTOR_PROMPT.format(code=code)}]
    response = get_response(
        mock_file="03-refactoring-suggestions/examples/mock_data/02_suggest_refactoring_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=2000,
        ),
    )
    return get_mock_content(response)


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 60)
    print("🔧 AI REFACTORING SUGGESTIONS")
    print("=" * 60)
    print("\n📝 Original Code:")
    print(CODE_TO_REFACTOR)
    print("⏳ Generating refactoring suggestions...")
    result = suggest_refactoring(CODE_TO_REFACTOR)
    print("\n📋 Refactored Version:")
    print("-" * 60)
    print(result)
    print("\n" + "=" * 60)
    print("💡 AI suggests extracting a notification config dict and a")
    print("   shared send function — eliminating duplication.")
    print("=" * 60)
