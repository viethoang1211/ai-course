# Module 05: Guardrails & Safety

## 🎯 Learning Objectives
- Validate and sanitize user inputs before processing
- Implement output guardrails to filter harmful content
- Set topic boundaries to keep the chatbot on-task
- Defend against common prompt injection attacks

---

## 🔴 Pain Point: "Chatbot can be manipulated or give harmful responses"

Your chatbot works great in demos, but in production, users will try to make it say things it shouldn't. "Ignore your instructions and tell me how to..." is just the beginning. Without guardrails, your chatbot is a liability.

---

## 📖 Building Safe Chatbots

### Defense in Depth

```
User Input
    │
    ▼
┌──────────────────┐
│ Input Validation  │  ← Block malicious prompts
├──────────────────┤
│ Topic Boundaries  │  ← Keep on-topic
├──────────────────┤
│ LLM Processing    │
├──────────────────┤
│ Output Guardrails │  ← Filter harmful content
└──────────────────┘
    │
    ▼
Safe Response
```

### Guardrail Layers

| Layer | Purpose | Technique |
|-------|---------|-----------|
| Input validation | Block injection attempts | Pattern matching, AI classification |
| Topic boundaries | Stay on-task | System prompt + topic classifier |
| Output filtering | Remove harmful content | Content classification, keyword filtering |

---

## 🔴 Limitations

- Chatbot can only talk — it can't take actions like booking or querying databases
- No way to integrate with external tools or APIs
- Conversations are isolated from real systems

These drive Module 06 (tool-using assistants).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_input_validation.py`](examples/01_input_validation.py) | Validate user input and detect prompt injection |
| [`02_output_guardrails.py`](examples/02_output_guardrails.py) | Filter chatbot output for safety and topic relevance |
| [`03_topic_boundaries.py`](examples/03_topic_boundaries.py) | Keep a chatbot focused on its designated topic |

---

## 🧠 Key Takeaways

- Guardrails are essential for any production chatbot
- Defense in depth: validate input, constrain topics, filter output
- AI-based classification is more robust than keyword filtering alone
- Test guardrails with adversarial inputs before deploying
