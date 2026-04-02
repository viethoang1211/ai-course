# Module 05: Alert Management

## 🎯 Learning Objectives
- Classify alerts by priority, category, and ownership
- Correlate related alerts into unified incidents
- Reduce alert noise by grouping symptom alerts under root causes
- Build an AI-powered alert triage pipeline

---

## 🔴 Pain Point: "Alert fatigue — too many alerts, hard to know which matter"

One pod OOMs in `user-service` and suddenly you have 10 alerts: the pod crash, downstream timeouts, frontend 503s, circuit breakers opening, SLO burn rate critical. Your PagerDuty is on fire. Which alert is the root cause? Which are just symptoms? On-call spends 10 minutes per alert just figuring out what matters. AI can classify and correlate in seconds.

---

## 📖 AI-Powered Alert Management

### Alert Classification

```
Incoming Alerts ──▶ AI Classifier ──▶ Prioritized Queue
     │                                     │
  6 alerts,                          P1: payment CrashLoop
  all "critical"                     P1: Node NotReady
                                     P2: SSL cert expiring
                                     P3: RDS disk 82%
                                     P4: Redis memory 70%
```

### Classification Dimensions

| Dimension | Values | Purpose |
|-----------|--------|---------|
| Priority | P1 (act now) → P4 (info) | What to work on first |
| Category | infrastructure / application / security / capacity | What kind of problem |
| Owner | platform-team / app-team / security-team / dba-team | Who should respond |
| Noise flag | true / false | Filter non-actionable alerts |

### Alert Correlation

```
10 alerts in 30s ──▶ AI Correlation ──▶ 1 incident group
     │                                       │
  A1: api-gateway 5xx                  Root: user-svc OOMKilled
  A2: connection pool full             Symptoms: A1, A2, A4, A5,
  A3: user-svc OOMKilled  ◄── ROOT              A7, A8, A9, A10
  A4: order-svc timeout                Noise reduction: 10→1
  A5: checkout errors
  ...7 more
```

---

## 🔴 Limitations

- Classifies and correlates alerts but doesn't explain *why* the problem happened
- Tells you what's broken, not how to fix it
- Need troubleshooting guidance and root cause analysis

These drive Module 06 (troubleshooting).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_alert_classifier.py`](examples/01_alert_classifier.py) | Classify alerts by priority, category, and ownership |
| [`02_alert_correlation.py`](examples/02_alert_correlation.py) | Group related alerts into incidents to reduce noise |

---

## 🧠 Key Takeaways

- AI classification turns a wall of alerts into a prioritized queue
- Alert correlation reduces dozens of alerts to a handful of incidents
- Combine classification and correlation for effective on-call triage
