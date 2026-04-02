# Module 02: AI Code Review

## 🎯 Learning Objectives
- Use AI to review code and get structured feedback
- Improve review quality with project context and coding standards
- Understand strengths and limitations of AI-assisted code review
- Learn prompt patterns for consistent review output

---

## 🔴 Pain Point: "Code review is time-consuming and inconsistent"

Your team has 8 PRs waiting for review. Each reviewer catches different things. Junior devs miss security issues, senior devs don't comment on style. Reviews take 30-60 minutes per PR and quality depends on who's reviewing.

AI can provide instant, consistent first-pass reviews — catching common issues so human reviewers can focus on architecture and business logic.

---

## 📖 AI-Powered Code Review

### The Review Pipeline

```
Code Submitted
      │
      ▼
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│ AI First     │────▶│ Human Deep   │────▶│ Final        │
│ Pass Review  │     │ Review       │     │ Approval     │
│ (instant)    │     │ (focused)    │     │              │
└──────────────┘     └──────────────┘     └──────────────┘
   Security,            Architecture,         Merge
   Style,               Business logic,
   Common bugs           Design decisions
```

### What AI Reviews Well vs. What Humans Do Better

| AI Excels At | Humans Excel At |
|-------------|----------------|
| Style/formatting consistency | Architecture decisions |
| Common security patterns (SQLi, XSS) | Business logic correctness |
| Missing error handling | Design trade-offs |
| Naming conventions | Team knowledge/context |
| Dead code detection | Performance implications |

---

## 🔴 Limitations

- AI doesn't know your runtime environment or deployment context
- Complex business logic review still needs human judgment
- AI may flag valid patterns as issues (false positives)
- No access to your test suite to verify suggestions

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_basic_code_review.py`](examples/01_basic_code_review.py) | Get structured code review feedback from AI |
| [`02_review_with_context.py`](examples/02_review_with_context.py) | Improve reviews with project-specific context |

---

## 🧠 Key Takeaways

- AI code review is a first pass, not a replacement for human review
- Structured prompts produce more actionable feedback
- Adding project context dramatically improves review quality
- Use AI for the tedious checks, humans for the judgment calls
- Consistent AI reviews catch things tired humans miss at 5pm on Friday
