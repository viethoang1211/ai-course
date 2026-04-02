# Module 04: Knowledge-Grounded Responses

## 🎯 Learning Objectives
- Ground chatbot responses in your own data to prevent hallucination
- Build a simple FAQ knowledge base with retrieval
- Implement a basic RAG (Retrieval-Augmented Generation) chatbot
- Understand when to use knowledge grounding vs. general responses

---

## 🔴 Pain Point: "Chatbot hallucinates or gives outdated information"

Your chatbot can understand intent and maintain conversations, but it still answers from its training data. Ask it about your company's refund policy and it'll confidently make something up. You need to ground responses in your actual documentation and data.

---

## 📖 Grounding Responses in Real Knowledge

### Without vs. With Knowledge Grounding

```
Without Grounding:                     With Grounding:
User: "What's your refund policy?"     User: "What's your refund policy?"
AI: "Most companies offer 30-day       AI: "Per our policy doc: Full refund
     refunds..." (HALLUCINATED)              within 14 days, store credit
                                             within 30 days, no refunds
                                             after 30 days."
```

### Knowledge Grounding Approaches

| Approach | Complexity | Best For |
|----------|-----------|----------|
| In-prompt FAQ | Low | Small knowledge bases (<20 items) |
| Keyword retrieval | Medium | Medium knowledge bases (20-100 docs) |
| Vector/RAG | Higher | Large knowledge bases (100+ docs) |

### The RAG Pattern

1. **Index**: Convert documents into searchable format
2. **Retrieve**: Find relevant documents for the user's query
3. **Generate**: Include retrieved docs in the prompt for grounded response

---

## 🔴 Limitations

- Chatbot can still be manipulated with adversarial prompts
- No guardrails against harmful or off-topic responses
- Users can jailbreak the personality and instructions

These drive Module 05 (guardrails & safety).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_simple_knowledge_base.py`](examples/01_simple_knowledge_base.py) | Build a FAQ chatbot grounded in a knowledge dictionary |
| [`02_rag_chatbot.py`](examples/02_rag_chatbot.py) | Implement a basic RAG chatbot with document retrieval |

---

## 🧠 Key Takeaways

- Knowledge grounding is essential to prevent hallucination
- Start simple: in-prompt FAQ works well for small knowledge bases
- RAG (Retrieve → Augment → Generate) scales to larger document sets
- Always cite sources so users can verify answers
