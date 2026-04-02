# 💬 AI Chatbots & Assistants

A hands-on course for full-stack developers — learn to build AI-powered chatbots from a simple Q&A bot to a production-ready assistant with memory, tools, guardrails, and evaluation.

---

## 📋 Course Overview

```
    The Chatbot Evolution

    First Bot ──▶ Memory ──▶ Intent ──▶ Knowledge ──▶ Safety ──▶ Tools ──▶ Eval ──▶ Production

    Module: 01       02        03         04           05        06        07         08
```

---

## 📚 Modules

| # | Module | Pain Point Solved | Key Concepts |
|---|--------|-------------------|-------------|
| 01 | [**Your First Chatbot**](01-your-first-chatbot/README.md) | "I want to build a chatbot but don't know the basics" | System prompts, user input loop, personality |
| 02 | [**Multi-Turn Conversations**](02-multi-turn-conversations/README.md) | "Single-turn Q&A loses context between messages" | Messages array, conversation history, summarization |
| 03 | [**Intent & Entity Recognition**](03-intent-entity-recognition/README.md) | "Chatbot can't understand what the user actually wants" | Intent classification, entity extraction, slot filling |
| 04 | [**Knowledge-Grounded Responses**](04-knowledge-grounded-responses/README.md) | "Chatbot hallucinates or gives outdated information" | FAQ grounding, RAG pattern, source attribution |
| 05 | [**Guardrails & Safety**](05-guardrails-safety/README.md) | "Chatbot can be manipulated or give harmful responses" | Input validation, injection detection, topic boundaries |
| 06 | [**Tool-Using Assistants**](06-tool-using-assistants/README.md) | "Chatbot can only talk — can't take actions" | Function calling, tool selection, multi-tool assistant |
| 07 | [**Evaluation & Improvement**](07-evaluation-improvement/README.md) | "Don't know if chatbot is good or how to improve it" | AI-as-judge scoring, A/B testing, quality metrics |
| 08 | [**Production Patterns**](08-production-patterns/README.md) | "Prototype works but won't scale to production" | Layered architecture, full assistant, error handling |

---

## 🎯 Target Audience

- **Full-Stack Developers** building conversational interfaces
- **Backend Developers** creating API-backed chatbots
- **Product Engineers** integrating AI assistants into products

No AI/ML expertise required — just basic Python and familiarity with APIs.

## 📋 Prerequisites

- Python 3.11+
- Basic understanding of APIs and web development
- A text editor or IDE

## ⏱️ Estimated Time

- **Full course**: 7–9 hours
- **Per module**: ~50–70 minutes

---

## 🚀 Getting Started

### Setup

```bash
# Clone the repository
git clone <repo-url>
cd ai-chatbot-learn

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
cd 01-your-first-chatbot
python examples/01_simple_chatbot.py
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

Follow modules 01 → 08 sequentially. Each module builds directly on the previous one.

### By Interest Area

| Interest | Start With | Then |
|----------|-----------|------|
| Quick prototype | Module 01 | Module 02, 04 |
| Customer support bot | Module 04 | Module 05, 06 |
| Safety & compliance | Module 05 | Module 01, 04 |
| Production deployment | Module 08 | Module 02, 05 |
| Quality measurement | Module 07 | Module 01, 02 |
