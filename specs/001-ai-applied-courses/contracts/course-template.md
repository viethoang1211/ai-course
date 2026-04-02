# Contract: Course Template Structure

**Date**: 2026-04-01  
**Feature**: 001-ai-applied-courses  
**Type**: File system structure contract

## Overview

This contract defines the exact file/directory structure that every new course MUST follow. It serves as the template for course creation and the checklist for validation.

## Course Root Structure

```
ai-{topic}-learn/
├── README.md                    # REQUIRED — Course overview (see Course README Contract)
├── requirements.txt             # REQUIRED — Python dependencies (≤3 external)
├── .gitignore                   # REQUIRED — Copy from ai-evolution-learn
├── utils/                       # REQUIRED — Shared utilities
│   ├── __init__.py              # REQUIRED — Empty init
│   ├── llm_client.py            # REQUIRED — Copy from ai-evolution-learn
│   └── mock_responses.py        # REQUIRED — Mock/offline response loader
├── 01-{module-name}/            # REQUIRED — Module 01
│   ├── README.md                # REQUIRED — Module content (see Module README Contract)
│   └── examples/                # REQUIRED — Runnable scripts
│       ├── 01_{example_name}.py # REQUIRED — At least 2 examples
│       ├── 02_{example_name}.py # REQUIRED
│       └── mock_data/           # REQUIRED — At least 1 mock per module
│           └── {example}_response.json
├── 02-{module-name}/            # ... same pattern
├── ...
└── 08-{module-name}/            # 8 modules total
```

## Course README Contract

Every course README.md MUST include these sections in order:

```markdown
# {emoji} {Course Title}

{One-paragraph description}

---

## 📋 Course Overview

{ASCII timeline or flow diagram}

---

## 📚 Modules

| # | Module | Pain Point Solved | Key Concepts |
|---|--------|-------------------|-------------|
| 01 | [**{Title}**]({folder}/README.md) | {pain point} | {concepts} |
| ... | ... | ... | ... |

---

## 🎯 Target Audience

{Who this course is for — roles and experience levels}

## 📋 Prerequisites

{What learners need before starting}

## ⏱️ Estimated Time

- **Full course**: {N} hours
- **Per module**: ~{M} minutes

---

## 🚀 Getting Started

### Setup
{Clone, venv, pip install, API key instructions — copy pattern from ai-evolution-learn}

### Running Examples
{cd into module, python examples/01_*.py}

### Mock/Offline Mode
{Explain: examples run with mock data when no API key is set}

---

## 🗺️ Learning Path

### Recommended Order
{Sequential: 01 → 08}

### By Interest Area
{Topic-based groupings within the course}
```

## Module README Contract

Every module README.md MUST include these sections:

```markdown
# Module {NN}: {Title}

## 🎯 Learning Objectives
- {2-4 concise objectives}

---

## 🔴 Pain Point: {Problem Statement}

{Narrative explaining the problem, with code examples showing the failure}

---

## 📖 {Main Content Section}

{Narrative explanation with ASCII diagrams}
{Tables, comparisons, patterns}

---

## 🔴 Limitations

{What this approach still can't do — drives next module}

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_{name}.py`](examples/01_{name}.py) | {description} |
| [`02_{name}.py`](examples/02_{name}.py) | {description} |

---

## 🧠 Key Takeaways

- {5-6 bullet points}
```

## Code Example Contract

Every Python example MUST follow this template:

```python
"""
Module {NN} - Example {N}: {Title}
{'=' * len(title)}

{Description of what this example demonstrates}

Pain Point Solved: {specific problem}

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
from utils.mock_responses import get_response

client = get_client()
model = get_model()

# ============================================================
# STEP 1: {Description}
# ============================================================

{implementation}

# ============================================================
# STEP 2: {Description}
# ============================================================

{implementation}

# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    {main demo code with emoji-rich output}
```

## Mock Response Contract

Every mock JSON file MUST be a valid OpenAI chat completion response:

```json
{
  "id": "mock-{example_name}",
  "object": "chat.completion",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "{pre-cached response text}"
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 0,
    "completion_tokens": 0,
    "total_tokens": 0
  }
}
```

## Validation Checklist

- [ ] Course directory matches `ai-{topic}-learn` pattern
- [ ] README.md has all required sections
- [ ] 8 module directories, numbered 01–08
- [ ] Each module has README.md + examples/ directory
- [ ] Each module has 2–3 example scripts
- [ ] Each module has at least 1 mock data file
- [ ] requirements.txt has ≤3 external dependencies
- [ ] utils/ contains __init__.py, llm_client.py, mock_responses.py
- [ ] All examples are runnable with `python <path>`
- [ ] All examples use the shared LLM client utility
