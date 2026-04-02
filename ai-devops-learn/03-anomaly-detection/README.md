# Module 03: Anomaly Detection

## 🎯 Learning Objectives
- Detect anomalies in metrics and log data using AI
- Distinguish normal variation from genuine issues
- Build threshold-free anomaly detection
- Combine statistical and AI-based approaches

---

## 🔴 Pain Point: "Identifying unusual patterns in metrics requires manual threshold tuning"

You set alert thresholds manually: CPU > 80%, latency > 500ms. But normal varies by time of day, day of week, and season. Too many false positives means alert fatigue; too few means missed issues.

---

## 📖 AI-Powered Anomaly Detection

### Static Thresholds vs. AI Detection

```
Static: "CPU > 80% = alert"          AI: "CPU at 75% is unusual for
  │                                       this time on a Tuesday"
  ├── 3am: CPU 85% → ALERT (false)        ✅ Contextual detection
  ├── 2pm: CPU 85% → ALERT (real)
  └── Too many false positives
```

---

## 🔴 Limitations

- Detecting anomalies is only half the battle
- During an actual incident, you need fast summaries, not analysis
- Need incident-specific summarization

These drive Module 04 (incident summarization).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_metric_anomaly.py`](examples/01_metric_anomaly.py) | Detect anomalies in time-series metrics |
| [`02_log_anomaly.py`](examples/02_log_anomaly.py) | Find unusual patterns in log data |

---

## 🧠 Key Takeaways

- AI anomaly detection adapts to patterns without manual thresholds
- Context matters: the same metric value can be normal or anomalous
- Combine statistical baselines with AI reasoning for best results
