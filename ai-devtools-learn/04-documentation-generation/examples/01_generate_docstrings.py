"""
Module 04 - Example 1: Generate Docstrings
==========================================
Auto-generate Python docstrings for undocumented functions
using AI code analysis.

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
# STEP 1: Undocumented functions
# ============================================================

UNDOCUMENTED_CODE = '''
def retry(max_attempts=3, delay=1.0, backoff=2.0, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            current_delay = delay
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempts += 1
                    if attempts == max_attempts:
                        raise
                    time.sleep(current_delay)
                    current_delay *= backoff
        return wrapper
    return decorator

def paginate(query_fn, page_size=100):
    offset = 0
    while True:
        batch = query_fn(limit=page_size, offset=offset)
        if not batch:
            break
        yield from batch
        offset += page_size
'''

DOCSTRING_PROMPT = """Generate Google-style Python docstrings for each function.
Include: summary, Args, Returns, Raises (if applicable), and a usage Example.

Code:
```python
{code}
```

Return the complete code with docstrings added."""


def generate_docstrings(code: str) -> str:
    messages = [{"role": "user", "content": DOCSTRING_PROMPT.format(code=code)}]
    response = get_response(
        mock_file="04-documentation-generation/examples/mock_data/01_generate_docstrings_response.json",
        api_call_fn=lambda: client.chat.completions.create(
            model=model, messages=messages, temperature=0.2, max_tokens=1500,
        ),
    )
    return get_mock_content(response)


if __name__ == "__main__":
    print("=" * 60)
    print("📝 AUTO-GENERATE DOCSTRINGS")
    print("=" * 60)
    print("\nOriginal (undocumented):")
    print(UNDOCUMENTED_CODE)
    print("⏳ Generating docstrings...")
    result = generate_docstrings(UNDOCUMENTED_CODE)
    print("\n📋 With Docstrings:")
    print("-" * 60)
    print(result)
    print("=" * 60)
