# Module 01: AI Basics for Developers

## 🎯 Learning Objectives
- Understand how to make a basic LLM API call from Python
- Learn how AI can assist your day-to-day development workflow
- See the difference between manually searching docs vs. asking AI
- Set up the development environment for the rest of the course

---

## 🔴 Pain Point: "I want to use AI in my dev workflow but don't know where to start"

Everyone on your team is talking about AI-assisted development. You've used ChatGPT in a browser to ask a few questions, maybe even pasted some code in. But you don't know how to move beyond that — how to integrate AI into your scripts, your editor, your CI pipeline. The gap between "I tried asking ChatGPT" and "AI is part of my development process" feels huge.

The truth? It starts with a single API call. Once you can programmatically talk to an LLM from Python, you can build code review bots, documentation generators, refactoring assistants, and more. Everything in this course builds on that foundation.

---

## 📖 From Chat Window to Development Tool

### What You're Actually Doing When You "Use AI"

When you type into ChatGPT, you're sending an HTTP request to an API. The response comes back as structured data. That means you can do the same thing from your own code:

```
┌──────────────────┐          ┌──────────────────┐
│   Your Python    │  ──────▶ │   LLM API        │
│   Script         │          │   (OpenAI, etc.)  │
│                  │  ◀────── │                   │
│   Process the    │          │   Returns JSON    │
│   response       │          │   with answer     │
└──────────────────┘          └──────────────────┘
```

### The Basic Pattern for Developer Tools

Every AI-powered dev tool in this course follows the same pattern:

```
1. Prepare context    →  "Here's a code snippet / PR diff / error log..."
2. Ask a question     →  "What does this do? / Review this / Fix this bug"
3. Get a response     →  AI returns structured answer
4. Use the result     →  Display to developer, write to file, post to PR
```

### Where AI Fits in the Developer Workflow

```
┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│   WRITE     │   │   REVIEW    │   │    TEST     │   │   DEPLOY    │
│   CODE      │──▶│   CODE      │──▶│   CODE      │──▶│   CODE      │
└──────┬──────┘   └──────┬──────┘   └──────┬──────┘   └──────┬──────┘
       │                 │                 │                 │
       ▼                 ▼                 ▼                 ▼
  AI suggests       AI reviews        AI analyzes       AI checks
  completions,      diffs, finds      test results,     configs,
  explains code     bugs, suggests    generates         suggests
                    refactors         test cases         fixes
```

### Why This Matters for Developers

| Manual Approach | AI-Assisted Approach |
|----------------|---------------------|
| Read unfamiliar code line by line | AI explains what a function does in seconds |
| Search Stack Overflow for patterns | AI suggests idiomatic solutions in context |
| Manually write boilerplate docs | AI generates docstrings from code |
| Review PRs by reading every line | AI highlights risky changes and suggests improvements |

The key insight: **AI doesn't replace developers — it gives every developer a tireless pair-programming partner.**

---

## 🔴 Limitations

- A single LLM call has no memory of previous conversations
- The AI doesn't know your specific codebase, conventions, or architecture
- Responses can be inconsistent — same prompt, different answers
- AI may hallucinate APIs, libraries, or patterns that don't exist
- Generated code still needs human review for correctness and security

These limitations drive everything we'll solve in Modules 02–08.

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_first_ai_call.py`](examples/01_first_ai_call.py) | Make your first LLM API call in a developer context |
| [`02_ai_as_dev_assistant.py`](examples/02_ai_as_dev_assistant.py) | Use AI as a development assistant for code and architecture advice |

---

## 🧠 Key Takeaways

- An LLM API call is just an HTTP request — nothing magical
- AI can assist with code explanation, review, and generation from day one
- The `openai` Python package makes integration straightforward
- Mock mode lets you explore examples without an API key
- Every subsequent module builds on this basic call pattern
- AI augments your development expertise — it doesn't replace it
