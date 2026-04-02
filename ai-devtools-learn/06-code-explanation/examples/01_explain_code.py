"""
Module 06 - Example 1: Explain Code
====================================
Use AI to explain complex code in plain language — perfect for
onboarding or understanding unfamiliar codebases.

Pain Point Solved: "Understanding unfamiliar codebases takes too long"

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
# STEP 1: Complex code to explain
# ============================================================

COMPLEX_CODE = '''
class RateLimiter:
    def __init__(self, max_requests, window_seconds):
        self._max = max_requests
        self._window = window_seconds
        self._requests = defaultdict(list)

    def allow(self, client_id):
        now = time.time()
        cutoff = now - self._window
        self._requests[client_id] = [
            t for t in self._requests[client_id] if t > cutoff
        ]
        if len(self._requests[client_id]) >= self._max:
            return False
        self._requests[client_id].append(now)
        return True

    def reset(self, client_id):
        self._requests.pop(client_id, None)
'''

EXPLAIN_PROMPT = """Explain this code to a developer who is new to the codebase.
Use plain language. Include:
1. **Purpose**: What does this code do?
2. **How It Works**: Step-by-step logic explanation
3. **Key Design Decisions**: Why was it written this way?
4. **Usage Example**: How would you use this in practice?

Code:
```python
{code}
```"""


def explain_code(code: str) -> str:
    messages = [{"role": "user", "content": EXPLAIN_PROMPT.format(code=code)}]
    response = get_response(
        mock_file="06-code-explanation/examples/mock_data/01_explain_code_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.3, max_tokens=1000,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("🔍 CODE EXPLANATION")
    print("=" * 60)
    print("\n📝 Code to explain:")
    print(COMPLEX_CODE)
    print("⏳ Generating explanation...")
    result = explain_code(COMPLEX_CODE)
    print("\n📋 Explanation:")
    print("-" * 60)
    print(result)
    print("=" * 60)
