# Module 01: Your First Chatbot

## 🎯 Learning Objectives
- Make your first LLM API call to create a chatbot response
- Understand the role of system prompts in shaping chatbot personality
- Build a basic input → response loop
- Compare how different system prompts change behavior

---

## 🔴 Pain Point: "I want to build a chatbot but don't know the basics"

You've seen ChatGPT, Copilot, and other AI assistants — but how do they actually work behind the scenes? Building a chatbot seems complex, requiring NLP, training data, and specialized frameworks.

In reality, with modern LLM APIs, you can build a working chatbot in under 30 lines of Python. The key insight: a chatbot is just a loop that sends user input to an LLM and displays the response.

---

## 📖 Building Your First Chatbot

### The Anatomy of a Chatbot

```
┌─────────────────────────────────────────┐
│              Chatbot Loop               │
│                                         │
│  User Input ──▶ System Prompt + Input   │
│                        │                │
│                   LLM API Call          │
│                        │                │
│                 AI Response ──▶ Display  │
│                        │                │
│                   Loop back             │
└─────────────────────────────────────────┘
```

### Key Concepts

| Concept | What It Does | Example |
|---------|-------------|---------|
| System prompt | Sets chatbot personality & rules | "You are a friendly cooking assistant" |
| User message | The human's input | "How do I make pasta?" |
| Assistant message | The AI's response | "Here's a simple pasta recipe..." |
| Temperature | Controls randomness | 0.7 for creative, 0.2 for factual |

### System Prompts Shape Everything

The system prompt is the most powerful tool for controlling your chatbot. Same question, different system prompts = completely different responses.

---

## 🔴 Limitations

- Each message is independent — the chatbot has no memory of previous messages
- Long conversations will eventually exceed the context window
- No way to distinguish what the user actually wants (intent)

These drive Module 02 (multi-turn conversations) and Module 03 (intent recognition).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_simple_chatbot.py`](examples/01_simple_chatbot.py) | Build a basic chatbot with a single system prompt |
| [`02_chatbot_with_personality.py`](examples/02_chatbot_with_personality.py) | Compare how different system prompts create different chatbot personalities |

---

## 🧠 Key Takeaways

- A chatbot is fundamentally: system prompt + user input → LLM → response
- System prompts are the primary way to control chatbot behavior
- You can build a working chatbot in under 30 lines of Python
- Temperature affects creativity vs. consistency of responses
