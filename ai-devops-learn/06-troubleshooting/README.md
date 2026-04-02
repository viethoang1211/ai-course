# Module 06: Troubleshooting

## 🎯 Learning Objectives
- Generate context-aware troubleshooting guides with copy-pasteable commands
- Perform AI-assisted root cause analysis from diagnostic data
- Build causal chains from symptoms to root causes
- Produce ranked fix options (immediate, short-term, long-term)

---

## 🔴 Pain Point: "Junior on-call doesn't know where to start debugging"

Your alert management told you the `catalog-service` has pods in CrashLoopBackOff — classified as P1, assigned to app-team. Now what? The junior on-call engineer stares at the terminal. They know the symptom but not the next command to run. A senior SRE would know to check logs, describe the pod, inspect events, and correlate with recent deploys. AI can act as that senior SRE — generating a step-by-step troubleshooting guide instantly.

---

## 📖 AI-Powered Troubleshooting

### Troubleshooting Guide Generation

```
Symptom + Context ──▶ AI Guide Generator ──▶ Step-by-Step Guide
      │                                            │
  "CrashLoopBackOff"                    1. Quick Assessment (30s)
  EKS 1.29 / Java 21                   2. Diagnosis Steps + commands
  Deployed v4.2.0 30m ago              3. Common Root Causes (ranked)
                                        4. Fix Actions per cause
                                        5. Escalation Criteria
                                        6. Rollback Plan
```

### Root Cause Analysis

| Input | AI Output |
|-------|-----------|
| Pod describe (Exit 137, OOMKilled) | Root cause: OOM from in-memory search index |
| Logs (heap 490MB / 512MB) | Evidence: memory ramps to limit at startup |
| Git diff (v4.1.9→v4.2.0) | Contributing factor: new embedding index preload |
| Metrics (v4.1.9: 280MB steady) | Causal chain: new feature → large index → OOM |

### From Diagnosis to Fix

```
Root Cause Found ──▶ AI Fix Recommendations
                          │
                    Immediate: increase memory limit to 1Gi
                    Short-term: lazy-load index instead of preload
                    Long-term: external search service (Elasticsearch)
                    Prevention: add memory load tests to CI pipeline
```

---

## 🔴 Limitations

- Generates guides and analysis but the engineer still runs commands manually
- Troubleshooting steps need a human to copy-paste and execute each one
- Need automated runbook execution

These drive Module 07 (runbook automation).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_troubleshoot_guide.py`](examples/01_troubleshoot_guide.py) | Generate step-by-step troubleshooting guides with commands |
| [`02_root_cause_analysis.py`](examples/02_root_cause_analysis.py) | Perform root cause analysis from diagnostic output |

---

## 🧠 Key Takeaways

- AI troubleshooting guides give junior engineers a senior SRE's playbook
- Root cause analysis narrows from symptoms to specific causes with evidence
- Always include rollback plans and escalation criteria in troubleshooting guides
