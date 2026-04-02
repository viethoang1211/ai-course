"""
Module 03 - Example 1: Detect Code Smells
==========================================
Use AI to identify code smells in a Python module — long methods,
duplication, poor naming, and complexity issues.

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
# STEP 1: Sample code with code smells
# ============================================================

SMELLY_CODE = '''
def process(data, t, flag1, flag2):
    result = []
    for item in data:
        if t == "A":
            if flag1:
                val = item["price"] * 0.9  # 10% discount
                if flag2:
                    val = val - 5  # extra $5 off
                result.append({"name": item["name"], "final": val, "type": "discounted"})
            else:
                val = item["price"]
                result.append({"name": item["name"], "final": val, "type": "regular"})
        elif t == "B":
            if flag1:
                val = item["price"] * 0.85  # 15% discount
                if flag2:
                    val = val - 5  # extra $5 off
                result.append({"name": item["name"], "final": val, "type": "discounted"})
            else:
                val = item["price"] * 0.95  # 5% discount
                result.append({"name": item["name"], "final": val, "type": "member"})
        elif t == "C":
            val = item["price"]
            result.append({"name": item["name"], "final": val, "type": "regular"})
    return result
'''

SMELL_DETECTION_PROMPT = """Analyze this Python code and identify all code smells.
For each smell, provide:
- **Smell**: Name of the code smell
- **Location**: Where it occurs
- **Severity**: High/Medium/Low
- **Why It's Bad**: Impact on maintainability
- **Quick Fix**: Brief suggestion

Code:
```python
{code}
```"""


def detect_code_smells(code: str) -> str:
    """Ask AI to detect code smells."""
    messages = [{"role": "user", "content": SMELL_DETECTION_PROMPT.format(code=code)}]
    response = get_response(
        mock_file="03-refactoring-suggestions/examples/mock_data/01_detect_code_smells_response.json",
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
    print("👃 CODE SMELL DETECTION")
    print("=" * 60)
    print("\n📝 Code to analyze:")
    print(SMELLY_CODE)
    print("⏳ Sniffing for code smells...")
    result = detect_code_smells(SMELLY_CODE)
    print("\n🔍 Code Smells Found:")
    print("-" * 60)
    print(result)
    print("\n" + "=" * 60)
    print("💡 AI identifies smells humans normalize over time —")
    print("   abbreviations, nested conditionals, magic numbers.")
    print("=" * 60)
