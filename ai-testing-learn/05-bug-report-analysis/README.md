# Module 05: Bug Report Analysis

## 🎯 Learning Objectives
- Use AI to classify and prioritize bug reports automatically
- Detect duplicate bug reports using semantic similarity
- Understand how AI can enrich bug reports with missing information
- Learn patterns for integrating AI into bug triage workflows

---

## 🔴 Pain Point: "Triaging and deduplicating bug reports wastes QA time"

Your bug tracker has 200 open issues. Half are duplicates phrased differently. Priority is inconsistent — "critical" means different things to different reporters. You spend the first hour of every day just sorting through new reports before actual testing begins.

AI can classify, prioritize, and deduplicate bug reports in seconds, letting you focus on the bugs that matter.

---

## 📖 AI-Powered Bug Triage

### The Triage Pipeline

```
New Bug Report
      │
      ▼
┌─────────────┐     ┌──────────────┐     ┌──────────────┐
│ Classify     │────▶│ Check for    │────▶│ Prioritize   │
│ (component,  │     │ duplicates   │     │ (severity,   │
│  type)       │     │              │     │  impact)     │
└─────────────┘     └──────────────┘     └──────────────┘
                                                │
                                                ▼
                                         ┌──────────────┐
                                         │ Assign to    │
                                         │ team/owner   │
                                         └──────────────┘
```

### What AI Can Do With Bug Reports

| Task | Manual Time | AI-Assisted Time | Accuracy |
|------|-------------|------------------|----------|
| Classify by component | 2-3 min/bug | Instant | ~90% |
| Detect duplicates | 5-10 min/bug | Instant | ~85% |
| Assess severity | 1-2 min/bug | Instant | ~80% |
| Suggest assignment | 3-5 min/bug | Instant | ~75% |

---

## 🔴 Limitations

- AI doesn't have access to your codebase to verify bug validity
- Classification accuracy depends on clear component definitions
- Duplicate detection may miss bugs with very different descriptions of the same issue
- AI can't reproduce bugs — it can only analyze report text

These drive Module 06 (test result analysis) and Module 07 (regression detection).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_classify_bugs.py`](examples/01_classify_bugs.py) | Classify bug reports by severity and component |
| [`02_deduplicate_reports.py`](examples/02_deduplicate_reports.py) | Detect duplicate bug reports using AI |

---

## 🧠 Key Takeaways

- AI can automate the mechanical parts of bug triage
- Classification works best with well-defined categories
- Duplicate detection saves significant QA time
- AI triage should assist, not replace, human judgment on edge cases
- Combining classification + deduplication + prioritization creates a powerful pipeline
- Start with classification (highest accuracy) before tackling deduplication
