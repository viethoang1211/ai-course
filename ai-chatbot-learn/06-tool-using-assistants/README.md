# Module 06: Tool-Using Assistants

## 🎯 Learning Objectives
- Give your chatbot the ability to call external functions
- Implement the function calling pattern with OpenAI
- Build a multi-tool assistant that picks the right tool
- Understand when to use tools vs. pure conversation

---

## 🔴 Pain Point: "Chatbot can only talk — can't take actions"

Your chatbot is safe and grounded, but it can only generate text. When a user asks "What's the weather in Tokyo?" or "Create a support ticket," the chatbot can only say what it would do — not actually do it. You need to connect it to real tools.

---

## 📖 Function Calling & Tool Use

### From Talk to Action

```
Without Tools:                        With Tools:
User: "Check my order status"         User: "Check my order status"
AI: "I would need to look that up     AI: [calls get_order_status("ORD-123")]
     in a system I don't have              "Your order ORD-123 shipped
     access to."                            yesterday, arriving Thursday."
```

### The Function Calling Flow

| Step | What Happens |
|------|-------------|
| 1. Define tools | Describe available functions as JSON schema |
| 2. Send message | Include tools in the API call |
| 3. AI decides | LLM chooses which tool to call (or none) |
| 4. Execute | Your code runs the actual function |
| 5. Return result | Send function result back to LLM |
| 6. Final response | LLM generates a natural language response |

---

## 🔴 Limitations

- Hard to know if the chatbot is actually good without metrics
- No systematic way to compare prompt variations
- Quality is subjective and inconsistent

These drive Module 07 (evaluation & improvement).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_assistant_with_tools.py`](examples/01_assistant_with_tools.py) | Build a chatbot that can call a single external function |
| [`02_multi_tool_assistant.py`](examples/02_multi_tool_assistant.py) | Build an assistant that chooses between multiple tools |

---

## 🧠 Key Takeaways

- Function calling lets chatbots take real actions, not just talk
- Define tools as JSON schemas — the LLM decides when to call them
- Always validate tool inputs and handle errors gracefully
- Multi-tool assistants require clear tool descriptions for accurate selection
