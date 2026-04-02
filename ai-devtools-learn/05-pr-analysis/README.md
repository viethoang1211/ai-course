# Module 05: PR Analysis & Summarization

## 🎯 Learning Objectives
- Use AI to summarize large pull requests into digestible overviews
- Analyze PRs for risk: breaking changes, security issues, complexity
- Learn prompt patterns for consistent PR analysis output
- Understand how AI triage helps reviewers focus on what matters

---

## 🔴 Pain Point: "Large PRs are hard to review and understand"

A teammate opens a 47-file PR with 1,200 lines changed. You're assigned to review it. You scroll through diffs for 45 minutes, lose context, re-read the same file three times, and still aren't sure what the PR actually does at a high level. Critical changes hide in the noise. Risky modifications slip through.

AI can read the entire diff instantly, produce a summary of what changed and why, and flag the files that need the closest human attention.

---

## 📖 AI-Powered PR Analysis

### The PR Review Pipeline

```
PR Opened (47 files, 1200 lines)
        │
        ▼
┌────────────────┐     ┌────────────────┐     ┌────────────────┐
│ AI Summarizes  │────▶│ AI Flags Risks │────▶│ Human Reviews  │
│ Changes        │     │ & Hotspots     │     │ Focused Areas  │
│                │     │                │     │                │
└────────────────┘     └────────────────┘     └────────────────┘
  "Added auth         "Breaking API          Review auth logic,
   middleware,         change in line 42,     verify migration,
   migrated DB,        SQL in new endpoint,   approve
   updated tests"      no test for edge"
```

### What AI Catches in PRs vs. What Humans Catch

| AI Catches | Humans Catch |
|-----------|-------------|
| Breaking API changes | Business logic errors |
| Missing test coverage | Architectural misalignment |
| Security anti-patterns | Performance at scale |
| Inconsistent naming | Team convention violations |
| Large complexity increases | Design intent mismatches |

---

## 🔴 Limitations

- AI doesn't know your deployment pipeline or rollback procedures
- Business impact of changes requires domain knowledge
- AI may miss subtle breaking changes in dynamic languages
- Risk scores are heuristic, not deterministic

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_pr_summary.py`](examples/01_pr_summary.py) | Summarize a large PR diff into a concise overview |
| [`02_pr_risk_analysis.py`](examples/02_pr_risk_analysis.py) | Analyze PR risk: breaking changes, security, complexity |

---

## 🧠 Key Takeaways

- AI PR summaries save reviewers 30+ minutes on large PRs
- Risk analysis highlights the 3 files that matter in a 47-file PR
- Structured prompts produce consistent, actionable PR analysis
- AI triage is a force multiplier — not a replacement for human review
- The best PRs are the ones where AI pre-digests the diff for you
