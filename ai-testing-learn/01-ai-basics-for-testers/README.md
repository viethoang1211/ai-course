# Module 01: AI Basics for Testers

## 🎯 Learning Objectives
- Understand how to make a basic LLM API call from Python
- Learn how AI can assist QA workflows right away
- See the difference between asking a human colleague vs. asking AI
- Set up the development environment for the rest of the course

---

## 🔴 Pain Point: "I hear about AI but don't know how to use it in QA"

Every QA team meeting mentions AI these days. Your colleagues talk about "using ChatGPT for testing," but you're not sure how to go beyond copy-pasting into a browser. You want to integrate AI into your actual workflow — scripts, pipelines, automation — but the gap between "I tried ChatGPT" and "I have AI in my test process" feels enormous.

The truth? It starts with a single API call. That's it. Once you can programmatically talk to an LLM, everything else in this course builds on top.

---

## 📖 From Chat Window to API Call

### What You're Actually Doing When You "Use AI"

When you type into ChatGPT, you're sending an HTTP request to an API. The response comes back as structured data. That means you can do the same thing from Python:

```
┌──────────────────┐          ┌──────────────────┐
│   Your Python    │  ──────▶ │   LLM API        │
│   Script         │          │   (OpenAI, etc.)  │
│                  │  ◀────── │                   │
│   Process the    │          │   Returns JSON    │
│   response       │          │   with answer     │
└──────────────────┘          └──────────────────┘
```

### The Basic Pattern

Every AI-powered QA tool in this course follows the same pattern:

```
1. Prepare context    →  "Here's a feature spec..."
2. Ask a question     →  "What test cases should I write?"
3. Get a response     →  AI returns structured answer
4. Use the result     →  Feed into your test framework
```

### Why This Matters for QA

| Manual Approach | AI-Assisted Approach |
|----------------|---------------------|
| Read spec, brainstorm test cases | AI generates initial test cases from spec |
| Manually write bug reports | AI classifies and enriches bug reports |
| Eyeball test results for patterns | AI detects flaky tests and failure clusters |
| Ask senior tester for edge cases | AI suggests edge cases you missed |

The key insight: **AI doesn't replace testers — it gives every tester a tireless assistant.**

---

## 🔴 Limitations

- A single LLM call has no memory of previous conversations
- The AI doesn't know your specific codebase or test history
- Responses can be inconsistent — same prompt, different answers
- AI may hallucinate test scenarios that don't apply to your system

These limitations drive everything we'll solve in Modules 02–08.

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_first_ai_call.py`](examples/01_first_ai_call.py) | Make your first LLM API call in a QA context |
| [`02_ai_as_testing_assistant.py`](examples/02_ai_as_testing_assistant.py) | Use AI as an interactive testing assistant |

---

## 🧠 Key Takeaways

- An LLM API call is just an HTTP request — nothing magical
- AI can assist with test case generation, bug analysis, and more from day one
- The `openai` Python package makes integration straightforward
- Mock mode lets you explore examples without an API key
- Every subsequent module builds on this basic call pattern
- AI augments your QA expertise — it doesn't replace it
