# Module 07: Regression Detection

## 🎯 Learning Objectives
- Use AI to analyze code changes and predict their test impact
- Perform root cause analysis on regressions
- Understand how to correlate code diffs with test failures
- Learn patterns for change impact analysis

---

## 🔴 Pain Point: "Finding what broke and why requires deep investigation"

A deployment went out yesterday and now the checkout flow is broken. The release included 15 commits from 4 developers. Which commit caused the regression? Which tests should have caught it? Manually bisecting through commits and reviewing diffs takes hours.

AI can analyze code changes, correlate them with test failures, and point you to the likely culprit.

---

## 📖 AI-Powered Regression Detection

### The Investigation Pipeline

```
Test Failure
      │
      ▼
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│ Get recent   │────▶│ AI analyzes  │────▶│ Rank commits │
│ code changes │     │ each change  │     │ by likelihood│
│ (git log)    │     │ vs failure   │     │ of causing   │
│              │     │              │     │ the bug      │
└──────────────┘     └──────────────┘     └──────────────┘
                                                │
                                                ▼
                                         ┌──────────────┐
                                         │ Suggest root  │
                                         │ cause + fix   │
                                         └──────────────┘
```

### What AI Adds to Regression Analysis

| Traditional Approach | AI-Enhanced Approach |
|---------------------|---------------------|
| `git bisect` (manual, slow) | AI analyzes all changes at once |
| Read every diff line by line | AI highlights risky changes |
| Guess which files matter | AI correlates changed files with failing tests |
| Ask the author "did you break it?" | AI explains why a change likely caused the issue |

---

## 🔴 Limitations

- AI can't run the tests itself to verify its hypothesis
- Complex regressions spanning multiple commits are harder to diagnose
- Build/infrastructure regressions may not be visible in code diffs
- AI may miss regressions caused by configuration changes

These drive Module 08 where we compose all tools into a full testing pipeline.

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_change_impact_analysis.py`](examples/01_change_impact_analysis.py) | Analyze code changes for potential test impact |
| [`02_regression_root_cause.py`](examples/02_regression_root_cause.py) | Find the root cause of a regression from git history |

---

## 🧠 Key Takeaways

- AI can analyze multiple commits simultaneously for regression candidates
- Code change risk scoring helps prioritize investigation
- Correlating diffs with test failures narrows down root causes fast
- Always verify AI's hypothesis by actually running targeted tests
- Change impact analysis is also useful before deployment to predict risks
- Combining AI analysis with git blame/log creates a powerful debugging workflow
