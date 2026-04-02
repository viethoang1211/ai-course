# Module 01: AI Basics for DevOps

## 🎯 Learning Objectives
- Make your first LLM API call for operations tasks
- Understand how AI can augment DevOps workflows
- Build a simple AI-powered ops assistant
- Learn prompt patterns for infrastructure and monitoring

---

## 🔴 Pain Point: "I want to use AI in my DevOps workflow but where do I start"

You manage infrastructure, respond to incidents, and maintain monitoring — all manually intensive. AI can help analyze logs, triage alerts, and suggest remediations. But where do you start?

---

## 📖 AI for Operations

### Where AI Fits in DevOps

```
Traditional DevOps:           AI-Augmented DevOps:
Alert → Human reads logs      Alert → AI analyzes logs
Human investigates            AI suggests root cause
Human writes summary          AI drafts incident summary
Human follows runbook         AI executes remediation steps
```

### Key Use Cases

| Use Case | Manual Time | AI-Assisted Time | Improvement |
|----------|------------|-------------------|-------------|
| Log analysis | 30 min | 2 min | 15x |
| Incident summary | 20 min | 1 min | 20x |
| Alert triage | 10 min/alert | 10 sec/alert | 60x |

---

## 🔴 Limitations

- AI can describe logs but can't parse them at scale
- Single-query analysis doesn't catch patterns across thousands of lines
- Need specialized log analysis techniques

These drive Module 02 (log analysis).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_first_ai_call.py`](examples/01_first_ai_call.py) | Make your first AI call for DevOps tasks |
| [`02_ai_ops_assistant.py`](examples/02_ai_ops_assistant.py) | Build a simple ops assistant for common questions |

---

## 🧠 Key Takeaways

- AI augments DevOps — it doesn't replace operational expertise
- Start with read-only tasks (analysis, summarization) before automation
- The basic pattern: operational data + task prompt → AI → insight
