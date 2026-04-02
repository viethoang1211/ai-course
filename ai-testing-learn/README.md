# 🧪 AI-Powered Testing

A hands-on course for QA engineers and SDETs — learn to use AI in every stage of the testing lifecycle, from test case generation to continuous regression detection.

---

## 📋 Course Overview

```
    The AI Testing Pipeline

    Basics ──▶ Test Cases ──▶ Exploratory ──▶ Test Data ──▶ Bug Triage ──▶ Results ──▶ Regression ──▶ Pipeline

    Module: 01       02          03            04           05           06          07            08
```

---

## 📚 Modules

| # | Module | Pain Point Solved | Key Concepts |
|---|--------|-------------------|-------------|
| 01 | [**AI Basics for Testers**](01-ai-basics-for-testers/README.md) | "I hear about AI but don't know how to use it in QA" | LLM API calls, QA assistant, system prompts |
| 02 | [**AI-Generated Test Cases**](02-ai-generated-test-cases/README.md) | "Writing test cases manually is slow and misses edge cases" | Spec-to-test, structured output, traceability |
| 03 | [**Exploratory Testing with AI**](03-exploratory-testing-with-ai/README.md) | "Exploratory testing depends on tester experience" | UI flow exploration, AI test oracle |
| 04 | [**Test Data Generation**](04-test-data-generation/README.md) | "Creating realistic test data is tedious" | Schema-driven data, edge case generation |
| 05 | [**Bug Report Analysis**](05-bug-report-analysis/README.md) | "Triaging and deduplicating bug reports wastes time" | Classification, deduplication, priority scoring |
| 06 | [**Test Result Analysis**](06-test-result-analysis/README.md) | "Parsing test results and finding patterns is manual" | Failure clustering, flaky test detection |
| 07 | [**Regression Detection**](07-regression-detection/README.md) | "Finding what broke and why requires deep investigation" | Change impact analysis, root cause correlation |
| 08 | [**AI Testing Pipeline**](08-ai-testing-pipeline/README.md) | "Individual AI testing tools don't work together" | End-to-end pipeline, continuous AI testing |

---

## 🎯 Target Audience

- **QA Engineers** looking to integrate AI into their daily workflow
- **SDETs** who want to build AI-powered test automation
- **Test Leads** evaluating AI for their team's testing strategy

No AI/ML expertise required — just basic Python and familiarity with testing concepts.

## 📋 Prerequisites

- Python 3.11+
- Basic understanding of testing (test cases, bug reports, CI/CD)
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
cd ai-testing-learn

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
cd 01-ai-basics-for-testers
python examples/01_first_ai_call.py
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
| Test case writing | Module 02 | Module 03, 04 |
| Bug management | Module 05 | Module 06 |
| CI/CD intelligence | Module 06 | Module 07, 08 |
| Quick wins | Module 01 | Module 02, 05 |
