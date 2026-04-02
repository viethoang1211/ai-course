# 🛠️ AI for Code Review & DevTools

A hands-on course for developers — learn to use AI for code review, refactoring, documentation, debugging, and building an integrated AI-powered dev workflow.

---

## 📋 Course Overview

```
    The AI DevTools Pipeline

    Basics ──▶ Review ──▶ Refactor ──▶ Docs ──▶ PR Analysis ──▶ Explain ──▶ Debug ──▶ Workflow

    Module: 01      02        03        04         05           06         07         08
```

---

## 📚 Modules

| # | Module | Pain Point Solved | Key Concepts |
|---|--------|-------------------|-------------|
| 01 | [**AI Basics for Developers**](01-ai-basics-for-developers/README.md) | "I want to use AI in my dev workflow but don't know where to start" | LLM API calls, developer assistant, system prompts |
| 02 | [**AI Code Review**](02-ai-code-review/README.md) | "Code review is time-consuming and inconsistent" | Automated review, contextual analysis, review checklists |
| 03 | [**Refactoring Suggestions**](03-refactoring-suggestions/README.md) | "Identifying refactoring opportunities requires deep expertise" | Code smell detection, refactoring patterns, before/after |
| 04 | [**Documentation Generation**](04-documentation-generation/README.md) | "Writing and maintaining docs is tedious and always outdated" | Docstrings, README generation, changelog from commits |
| 05 | [**PR Analysis & Summarization**](05-pr-analysis/README.md) | "Large PRs are hard to review and understand" | PR summary, risk analysis, review focus areas |
| 06 | [**Code Explanation & Onboarding**](06-code-explanation/README.md) | "Understanding unfamiliar codebases takes too long" | Code explanation, codebase navigation, onboarding aid |
| 07 | [**AI-Assisted Debugging**](07-ai-assisted-debugging/README.md) | "Debugging is trial-and-error when stack traces are cryptic" | Error analysis, root cause detection, fix suggestions |
| 08 | [**Dev Workflow Integration**](08-dev-workflow-integration/README.md) | "Individual AI dev tools don't compose into a smooth workflow" | Multi-stage pipeline, AI dev assistant, tool composition |

---

## 🎯 Target Audience

- **Backend & Full-Stack Developers** looking to integrate AI into daily coding
- **Tech Leads** evaluating AI-powered code quality tools
- **SDETs** who want AI-assisted code review and debugging

No AI/ML expertise required — just basic Python and familiarity with git and code review.

## 📋 Prerequisites

- Python 3.11+
- Basic understanding of git and code review workflows
- A text editor or IDE

## ⏱️ Estimated Time

- **Full course**: 6–8 hours
- **Per module**: ~45–60 minutes

---

## 🚀 Getting Started

### Setup

```bash
# Clone the repository
git clone <repo-url>
cd ai-devtools-learn

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Set your API key (Option A: OpenAI)
export OPENAI_API_KEY="your-key-here"

# Or (Option B: Azure OpenAI)
export USE_AZURE_OPENAI=true
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_API_KEY="your-azure-key"
export AZURE_OPENAI_DEPLOYMENT="your-deployment-name"
```

### Running Examples

```bash
# Navigate to a module and run an example
cd 02-ai-code-review
python examples/01_basic_code_review.py
```

### Mock/Offline Mode

All examples work **without an API key** using pre-cached mock responses. This lets you:
- Explore the course without incurring API costs
- Run examples in offline/air-gapped environments
- See expected output before using real API calls

When no `OPENAI_API_KEY` is set, examples automatically load responses from `mock_data/` directories.

---

## 🗺️ Learning Path

### Recommended Order

Follow modules 01 → 08 sequentially. Each module builds on concepts from the previous one.

### By Interest Area

| Interest | Start With | Then |
|----------|-----------|------|
| Code quality | Module 02 | Module 03, 05 |
| Documentation | Module 04 | Module 05 |
| Debugging | Module 07 | Module 06, 08 |
| Onboarding | Module 06 | Module 01, 02 |
| Quick wins | Module 01 | Module 02, 04 |
