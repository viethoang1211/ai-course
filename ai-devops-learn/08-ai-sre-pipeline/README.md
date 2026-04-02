# Module 08: AI SRE Pipeline

## 🎯 Learning Objectives
- Chain AI-powered ops tools into an end-to-end pipeline
- Build a multi-stage pipeline: classify → diagnose → recommend
- Create a conversational SRE assistant with session memory
- Combine all course skills into a unified operations workflow

---

## 🔴 Pain Point: "Each tool works in isolation — no connected flow from alert to resolution"

You have AI that classifies alerts (Module 05), generates troubleshooting guides (Module 06), and executes runbooks (Module 07). But they're separate scripts — someone still has to copy output from one tool and paste it into the next. During a live incident, that glue work costs precious minutes. You need a pipeline that flows from alert to resolution automatically.

---

## 📖 AI-Powered SRE Pipeline

### End-to-End Pipeline

```
Alert ──▶ Classify ──▶ Diagnose ──▶ Recommend ──▶ Action
  │         │            │             │             │
Raw       SEV-2        Root cause    "Scale DB     Execute
alerts    database     = connection   pool +        runbook
          issue        pool full      rollback"     steps
```

### Pipeline Stages

| Stage | Input | Output | AI Role |
|-------|-------|--------|---------|
| Classify | Raw alerts + logs | Type, severity, blast radius | Triage the incident |
| Diagnose | Classification + incident data | Root cause + evidence | Find the problem |
| Recommend | Diagnosis + environment | Remediation steps + commands | Fix the problem |

### Conversational SRE Assistant

```
Turn 1: "payment-service seems down"
  └─▶ AI: Here's what to check first [SAFE commands]

Turn 2: "Here's kubectl output: CrashLoopBackOff, OOM"
  └─▶ AI: Likely OOM from new CacheWarmer. Check logs for heap usage.

Turn 3: "Logs confirm OOMError in CacheWarmer"
  └─▶ AI: Rollback to v3.8.0 [CAUTION] or increase memory [SAFE]
          Here are the exact commands for your environment.

  📝 Context maintained across all turns
```

---

## 🔴 Limitations

- Pipeline is a proof-of-concept — production systems need error handling, retries, and observability
- The conversational assistant runs locally — real deployments need auth, audit logs, and team access
- AI recommendations still require human judgment for high-risk actions

This is the capstone module — go back and revisit earlier modules to deepen your skills.

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_ops_pipeline.py`](examples/01_ops_pipeline.py) | Chain classify → diagnose → recommend into an end-to-end pipeline |
| [`02_ai_sre_assistant.py`](examples/02_ai_sre_assistant.py) | Build a multi-turn SRE assistant that maintains debugging context |

---

## 🧠 Key Takeaways

- Chaining AI stages into a pipeline eliminates manual glue work between tools
- A conversational SRE assistant maintains context across an entire debugging session
- The full pipeline combines every skill from the course: logs, anomalies, incidents, alerts, troubleshooting, and runbooks
