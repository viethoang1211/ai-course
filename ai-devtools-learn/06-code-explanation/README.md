# Module 06: Code Explanation & Onboarding

## 🎯 Learning Objectives
- Use AI to explain complex code in plain language
- Navigate unfamiliar codebases with AI-guided exploration
- Generate explanations at different levels of detail
- Accelerate developer onboarding with AI assistance

---

## 🔴 Pain Point: "Understanding unfamiliar codebases takes too long"

You join a new team or pick up a ticket in a service you've never touched. The code has no comments, minimal docs, and the original author left six months ago. You spend three days reading code, drawing diagrams on a whiteboard, and asking teammates questions before you can make a confident change.

AI can explain any code snippet in seconds — what it does, why it's structured that way, and what the tricky parts are. It turns a three-day onboarding into a three-hour exploration.

---

## 📖 AI-Powered Code Understanding

### The Explanation Pipeline

```
Unfamiliar Code
       │
       ▼
┌────────────────┐     ┌────────────────┐     ┌────────────────┐
│ AI Reads Code  │────▶│ AI Explains    │────▶│ Developer      │
│ & Structure    │     │ In Plain       │     │ Asks Follow-up │
│                │     │ Language       │     │ Questions      │
└────────────────┘     └────────────────┘     └────────────────┘
  Parses logic,         "This function        "What happens if
  identifies            validates JWT          the token is
  patterns,             tokens by..."          expired?"
  traces flow
```

### Explanation Levels

| Level | Audience | Example |
|-------|----------|---------|
| High-level | Manager / PM | "This module handles user authentication" |
| Intermediate | Developer on team | "JWT tokens are validated, decoded, and claims are checked against role permissions" |
| Deep-dive | Debugger / Maintainer | "Line 42 uses HMAC-SHA256 to verify the signature, falling back to RS256 for legacy tokens" |

---

## 🔴 Limitations

- AI explains code structure but may miss business intent
- Complex state machines or side effects can confuse explanations
- AI doesn't know runtime behavior, only static code
- Explanations of obfuscated or minified code may be unreliable
- AI can't tell you *why* a workaround was added (only what it does)

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_explain_code.py`](examples/01_explain_code.py) | Get plain-language explanations of complex code |
| [`02_codebase_navigator.py`](examples/02_codebase_navigator.py) | Navigate an unfamiliar codebase with AI guidance |

---

## 🧠 Key Takeaways

- AI code explanation dramatically reduces onboarding time
- Ask for explanations at the right level for your audience
- Use AI as a starting point, then verify with tests and runtime behavior
- Codebase navigation with AI is like having a senior engineer on call
- The best use is when you combine AI explanation with your own exploration
