# 🔧 AI for DevOps & Monitoring

A hands-on course for DevOps engineers, SREs, and platform teams — learn to apply AI for log analysis, anomaly detection, incident response, alert management, troubleshooting, and automated remediation.

---

## 📋 Course Overview

```
    The AI-Powered SRE Pipeline

    Basics ──▶ Logs ──▶ Anomaly ──▶ Incident ──▶ Alerts ──▶ Debug ──▶ Runbook ──▶ Pipeline

    Module: 01      02       03         04         05        06        07          08
```

---

## 📚 Modules

| # | Module | Pain Point Solved | Key Concepts |
|---|--------|-------------------|-------------|
| 01 | [**AI Basics for DevOps**](01-ai-basics-for-devops/README.md) | "I want to use AI for ops but don't know where to start" | First AI call, ops assistant patterns |
| 02 | [**Log Analysis**](02-log-analysis/README.md) | "Reading through thousands of log lines is slow and error-prone" | Log parsing, pattern detection |
| 03 | [**Anomaly Detection**](03-anomaly-detection/README.md) | "Identifying unusual patterns requires manual threshold tuning" | Metric anomalies, log-based anomalies |
| 04 | [**Incident Response**](04-incident-response/README.md) | "Writing incident summaries is tedious and happens under pressure" | Incident summarizer, timeline generator |
| 05 | [**Alert Management**](05-alert-management/README.md) | "Alert fatigue — too many alerts, hard to know which matter" | Alert classification, alert correlation |
| 06 | [**Troubleshooting**](06-troubleshooting/README.md) | "Junior on-call doesn't know where to start debugging" | Troubleshoot guides, root cause analysis |
| 07 | [**Runbook Automation**](07-runbook-automation/README.md) | "Runbooks exist but on-call still manually translates them to commands" | Runbook executor, automated remediation |
| 08 | [**AI SRE Pipeline**](08-ai-sre-pipeline/README.md) | "Each tool works in isolation — no connected flow from alert to resolution" | Ops pipeline, AI SRE assistant |

---

## 🎯 Target Audience

- **DevOps Engineers** building observability and automation
- **SREs** managing incident response and reliability
- **Platform Teams** improving on-call experience

No AI/ML expertise required — just basic Python and familiarity with Kubernetes/cloud infrastructure.

## 📋 Prerequisites

- Python 3.11+
- Basic understanding of Kubernetes, logs, and metrics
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
cd ai-devops-learn

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Run Examples

```bash
# Start with Module 01
cd 01-ai-basics-for-devops/examples
python 01_first_ai_call.py
```

### Mock Mode (No API Key Needed)

All examples work **without an API key** using pre-cached responses. This lets you:
- Learn the concepts and patterns offline
- See realistic AI outputs immediately
- Experiment with the code without cost

To use live AI responses, set your API key:
```bash
export OPENAI_API_KEY="your-key-here"
```

---

## 📂 Project Structure

```
ai-devops-learn/
├── README.md                    ← You are here
├── requirements.txt
├── utils/                       ← Shared utilities
│   ├── llm_client.py           ← OpenAI/Azure client factory
│   └── mock_responses.py       ← Mock mode fallback
├── 01-ai-basics-for-devops/    ← Module 01: First AI call
│   ├── README.md
│   └── examples/
├── 02-log-analysis/            ← Module 02: Log parsing & patterns
│   ├── README.md
│   └── examples/
├── 03-anomaly-detection/       ← Module 03: Metric & log anomalies
│   ├── README.md
│   └── examples/
├── 04-incident-response/       ← Module 04: Summaries & timelines
│   ├── README.md
│   └── examples/
├── 05-alert-management/        ← Module 05: Classify & correlate
│   ├── README.md
│   └── examples/
├── 06-troubleshooting/         ← Module 06: Guides & RCA
│   ├── README.md
│   └── examples/
├── 07-runbook-automation/      ← Module 07: Runbooks & remediation
│   ├── README.md
│   └── examples/
└── 08-ai-sre-pipeline/        ← Module 08: End-to-end pipeline
    ├── README.md
    └── examples/
```

---

## 🧠 Learning Path

Each module builds on the previous one:

1. **Module 01**: Make your first AI call in a DevOps context
2. **Module 02**: Parse and analyze application logs with AI
3. **Module 03**: Detect anomalies without manual thresholds
4. **Module 04**: Auto-generate incident summaries and timelines
5. **Module 05**: Classify and correlate alerts to reduce noise
6. **Module 06**: Generate troubleshooting guides and root cause analysis
7. **Module 07**: Automate runbook execution and remediation
8. **Module 08**: Chain everything into a full AI SRE pipeline

> **Recommended**: Follow the modules in order. Each module's "pain point" motivates the next module's solution.

---

## 📖 Related Courses

- [AI Evolution Learn](../ai-evolution-learn/) — Foundation: LLMs, prompting, RAG, agents
- [AI Testing Learn](../ai-testing-learn/) — AI for QA & test automation
- [AI DevTools Learn](../ai-devtools-learn/) — AI-powered developer tools
- [AI Chatbot Learn](../ai-chatbot-learn/) — Building intelligent chatbots
- [AI Automation Learn](../ai-automation-learn/) — AI for data processing & automation
