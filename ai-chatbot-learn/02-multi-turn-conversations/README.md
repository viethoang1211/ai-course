# Module 02: Multi-Turn Conversations

## 🎯 Learning Objectives
- Maintain conversation history across multiple turns
- Understand the messages array pattern for context
- Handle context window limits with summarization
- Implement a sliding window approach for long conversations

---

## 🔴 Pain Point: "Single-turn Q&A loses context between messages"

Your basic chatbot from Module 01 treats every message as brand new. Ask "What's the capital of France?" then follow up with "What's its population?" — the chatbot has no idea what "its" refers to. Real conversations require context.

---

## 📖 Building Conversational Memory

### Single-Turn vs. Multi-Turn

```
Single-Turn:                          Multi-Turn:
User: "What is Python?"              User: "What is Python?"
AI: "A programming language..."       AI: "A programming language..."
                                      
User: "What are its best features?"   User: "What are its best features?"
AI: "Whose features? I don't know     AI: "Python's best features include
     what you're referring to."             readability, large ecosystem..."
```

### The Messages Array Pattern

| Role | Purpose | Persists? |
|------|---------|-----------|
| system | Sets behavior & personality | Always first |
| user | Human's message | Appended each turn |
| assistant | AI's response | Appended each turn |

### Managing Long Conversations

When conversation history grows too large for the context window, you need strategies:

1. **Sliding window**: Keep only the last N messages
2. **Summarization**: Compress old messages into a summary
3. **Hybrid**: Summarize old + keep recent messages verbatim

---

## 🔴 Limitations

- The chatbot responds to everything — can't distinguish intent
- No structured understanding of what the user wants
- Can't extract specific data (dates, names, amounts) from messages

These drive Module 03 (intent & entity recognition).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_conversation_history.py`](examples/01_conversation_history.py) | Build a chatbot that remembers previous messages |
| [`02_context_window_management.py`](examples/02_context_window_management.py) | Handle long conversations with summarization |

---

## 🧠 Key Takeaways

- Multi-turn context is achieved by passing the full message history to each API call
- The messages array (system + user + assistant turns) is the core pattern
- Long conversations need window management to stay within token limits
- Summarization preserves important context while reducing tokens
