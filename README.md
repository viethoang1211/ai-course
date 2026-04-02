# 🤖 AI Applied Courses

A collection of hands-on AI courses designed for **developers, QA engineers, DevOps teams, and technical professionals** — focused on practical application, not deep ML theory.

---

## 📚 Course Catalog

| # | Course | Target Audience | Modules | Description |
|---|--------|----------------|---------|-------------|
| 0 | [**AI Evolution Learn**](ai-evolution-learn/) | All technical roles | 10 | Foundation — LLMs, prompt engineering, RAG, function calling, agents, MCP |
| 1 | [**AI Testing Learn**](ai-testing-learn/) | QA Engineers, SDETs | 8 | AI for test generation, bug analysis, API testing, visual testing, CI pipelines |
| 2 | [**AI DevTools Learn**](ai-devtools-learn/) | Developers | 8 | AI-powered code review, debugging, refactoring, documentation, IDE tools |
| 3 | [**AI Chatbot Learn**](ai-chatbot-learn/) | Full-stack Developers | 8 | Building chatbots — from basic Q&A to RAG-powered, multi-turn, production-ready |
| 4 | [**AI Automation Learn**](ai-automation-learn/) | Developers, Data Analysts | 8 | AI for data extraction, classification, cleaning, summarization, ETL pipelines |
| 5 | [**AI DevOps Learn**](ai-devops-learn/) | DevOps, SREs | 8 | AI for log analysis, anomaly detection, incident response, runbook automation |

---

## 🎯 Role-Based Recommendations

### 👨‍💻 Developers
1. **Start here**: AI Evolution Learn (foundation)
2. **Then**: AI DevTools Learn (code review, debugging, refactoring)
3. **Optional**: AI Chatbot Learn (if building user-facing features)

### 🧪 QA Engineers / SDETs
1. **Start here**: AI Evolution Learn (foundation)
2. **Then**: AI Testing Learn (test generation, bug analysis, CI)
3. **Optional**: AI Automation Learn (data processing automation)

### 🔧 DevOps / SRE
1. **Start here**: AI Evolution Learn (foundation)
2. **Then**: AI DevOps Learn (logs, anomalies, incidents, runbooks)
3. **Optional**: AI Automation Learn (data pipeline automation)

### 📊 Data Analysts / Operations
1. **Start here**: AI Evolution Learn (foundation)
2. **Then**: AI Automation Learn (extraction, classification, ETL)
3. **Optional**: AI Chatbot Learn (data Q&A bots)

### 🏗️ Full-stack / Product Teams
1. **Start here**: AI Evolution Learn (foundation)
2. **Then**: AI Chatbot Learn (intelligent features)
3. **Optional**: AI DevTools Learn (developer productivity)

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+**
- Basic programming knowledge
- A text editor or IDE

### Quick Setup

```bash
# Clone the repository
git clone <repo-url>
cd ai-course

# Pick a course and follow its README
cd ai-evolution-learn  # Start with the foundation course
```

### No API Key Required

All courses include **mock mode** with pre-cached AI responses. You can learn every concept without an API key or internet connection. To use live AI:

```bash
export OPENAI_API_KEY="your-key-here"
```

---

## 📐 Course Design Principles

Each course follows the same pedagogical pattern:

1. **Pain-point driven**: Every module starts with a real problem that motivates the solution
2. **Progressive complexity**: Module N's limitation drives Module N+1's topic
3. **Runnable examples**: Every concept has working Python code (100–200 lines per script)
4. **Mock-first**: All examples work offline with realistic pre-cached responses
5. **Minimal dependencies**: Max 3 pip packages per course (typically just `openai`)
6. **Self-contained**: Each course can be taken independently (foundation recommended first)

---

## 📂 Repository Structure

```
ai-course/
├── README.md                   ← You are here (catalog)
├── ai-evolution-learn/         ← Course 0: Foundation (10 modules)
├── ai-testing-learn/           ← Course 1: AI for QA (8 modules)
├── ai-devtools-learn/          ← Course 2: AI for Developers (8 modules)
├── ai-chatbot-learn/           ← Course 3: AI Chatbots (8 modules)
├── ai-automation-learn/        ← Course 4: AI Automation (8 modules)
└── ai-devops-learn/            ← Course 5: AI for DevOps (8 modules)
```

Each course contains:
```
ai-{topic}-learn/
├── README.md                   ← Course overview + learning path
├── requirements.txt            ← Dependencies (≤3 packages)
├── utils/                      ← Shared utilities (LLM client, mocks)
├── 01-{module}/
│   ├── README.md               ← Module theory + pain points
│   └── examples/
│       ├── 01_{example}.py     ← Runnable example
│       ├── 02_{example}.py
│       └── mock_data/          ← Pre-cached AI responses
└── ...08-{module}/
```
