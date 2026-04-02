# ⚡ AI for Data Processing & Automation

A hands-on course for developers and data analysts — learn to automate data extraction, classification, cleaning, and reporting using AI, from single tasks to full automation pipelines.

---

## 📋 Course Overview

```
    The AI Automation Pipeline

    Basics ──▶ Extract ──▶ Structure ──▶ Classify ──▶ Clean ──▶ Summarize ──▶ Chain ──▶ Pipeline

    Module: 01      02         03          04         05         06          07         08
```

---

## 📚 Modules

| # | Module | Pain Point Solved | Key Concepts |
|---|--------|-------------------|-------------|
| 01 | [**AI Basics for Automation**](01-ai-basics-for-automation/README.md) | "I want to automate tasks with AI but don't know the approach" | First AI call, task prompt patterns |
| 02 | [**Text Extraction**](02-text-extraction/README.md) | "Extracting structured data from unstructured documents is brittle" | Document parsing, invoice extraction |
| 03 | [**Structured Output**](03-structured-output/README.md) | "AI outputs are unpredictable text — hard to use programmatically" | JSON output, schema validation, typed extraction |
| 04 | [**Classification & Routing**](04-classification-and-routing/README.md) | "Manually categorizing and routing data doesn't scale" | Document classifier, email router |
| 05 | [**Data Cleaning**](05-data-cleaning/README.md) | "Messy data requires custom rules for every format" | Data cleaner, address normalization |
| 06 | [**Summarization & Reporting**](06-summarization-and-reporting/README.md) | "Reading through large volumes of data/docs is too slow" | Document summarizer, report generator |
| 07 | [**Multi-Step Workflows**](07-multi-step-workflows/README.md) | "Single AI calls can't handle complex multi-step processes" | Chained processing, validated pipelines |
| 08 | [**Automation Pipeline**](08-automation-pipeline/README.md) | "Individual automation steps don't compose into reliable pipelines" | ETL pipeline, batch processor |

---

## 🎯 Target Audience

- **Developers** building data processing tools
- **Data Analysts** automating report generation
- **Operations Teams** automating document workflows

No AI/ML expertise required — just basic Python and familiarity with data formats (JSON, CSV).

## 📋 Prerequisites

- Python 3.11+
- Basic understanding of data formats (JSON, CSV)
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
cd ai-automation-learn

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
cd 03-structured-output
python examples/01_json_output.py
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
| Document processing | Module 02 | Module 03, 04 |
| Data quality | Module 05 | Module 03 |
| Reporting | Module 06 | Module 02, 07 |
| Pipeline building | Module 07 | Module 08 |
| Quick wins | Module 01 | Module 02, 04 |
