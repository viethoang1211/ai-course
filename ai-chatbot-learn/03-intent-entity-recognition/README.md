# Module 03: Intent & Entity Recognition

## 🎯 Learning Objectives
- Classify user messages into actionable intents
- Extract structured entities (dates, names, amounts) from natural language
- Implement slot filling for multi-step conversations
- Build a chatbot that understands what users actually want

---

## 🔴 Pain Point: "Chatbot can't understand what the user actually wants"

Your multi-turn chatbot remembers context, but it treats every message the same way — just generating a response. When a user says "Book me a flight to Tokyo next Friday," the chatbot should understand: intent=book_flight, destination=Tokyo, date=next Friday. Without this, you can't build task-oriented chatbots.

---

## 📖 Understanding User Intent & Entities

### From Free Text to Structured Understanding

```
User Message: "I need to book a flight to Tokyo next Friday for 2 people"

┌──────────────────────────────────────────────┐
│  Intent Detection     →  book_flight (0.95)  │
│  Entity Extraction    →  destination: Tokyo   │
│                          date: next Friday    │
│                          passengers: 2        │
│  Slot Filling         →  origin: ???          │
│                          class: ???           │
│  → Ask: "Where will you be departing from?"   │
└──────────────────────────────────────────────┘
```

### Key Techniques

| Technique | What It Does | Example |
|-----------|-------------|---------|
| Intent classification | Categorize user message | "book_flight", "check_weather" |
| Entity extraction | Pull structured data | dates, locations, amounts |
| Slot filling | Track required info | Ask for missing fields |
| Confidence scoring | Gauge certainty | 0.95 = confident, 0.3 = unclear |

### Using AI for Intent Detection

Instead of building complex NLU models, you can use an LLM with structured output to classify intents and extract entities in a single call.

---

## 🔴 Limitations

- The chatbot generates responses from its training data, which may be wrong or outdated
- No way to ground responses in your actual data or documentation
- Hallucination risk when answering domain-specific questions

These drive Module 04 (knowledge-grounded responses).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_intent_detection.py`](examples/01_intent_detection.py) | Classify user messages into intents with confidence scores |
| [`02_entity_extraction.py`](examples/02_entity_extraction.py) | Extract structured entities from natural language |
| [`03_slot_filling.py`](examples/03_slot_filling.py) | Build a multi-step conversation that fills required slots |

---

## 🧠 Key Takeaways

- LLMs can classify intent and extract entities in a single structured call
- Slot filling creates natural multi-step conversations
- Confidence scores help decide when to ask for clarification
- JSON structured output makes intent/entity data easy to process
