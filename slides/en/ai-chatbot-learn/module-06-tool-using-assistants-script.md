---
course: ai-chatbot-learn
module: 06
title: "Tool-Using Assistants"
duration: 50 min
slides: 16
---

# Module 06: Tool-Using Assistants — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/06-tool-using-assistants/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_assistant_with_tools.py` runs successfully
- [ ] Verify: `python 02_multi_tool_assistant.py` runs successfully

---

## Slide 1: Tool-Using Assistants (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Tool-Using Assistants. Give your chatbot the ability to call external functions"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Give your chatbot the ability to call external functions, Implement the function calling pattern with OpenAI, Build a multi-tool assistant that picks the right tool, Understand when to use tools vs. pure conversation."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: From Talk to Action (3 min)
**Show**: Concept slide: "From Talk to Action" — icon on right
**Say**: "Give your chatbot the ability to call external functions — and 2 more key points.

## Slide 5: The Function Calling Flow (3 min)
**Show**: Concept slide: "The Function Calling Flow" — icon on right
**Say**: "Implement the function calling pattern with OpenAI — and 2 more key points.

## Slide 6: Assistant with Tools (4 min)
**Show**: Code slide showing 01_assistant_with_tools.py
**Say**: "Let me walk you through this code. Key function: get_order_status()"

## Slide 7: Live Demo — Assistant with Tools (5 min)
**Show**: Demo slide with terminal showing `python 01_assistant_with_tools.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_assistant_with_tools.py`
**Expected Output**: See terminal for output...

## Slide 8: Multi-Tool Assistant (4 min)
**Show**: Code slide showing 02_multi_tool_assistant.py
**Say**: "Let me walk you through this code. Key function: check_order()"

## Slide 9: Live Demo — Multi-Tool Assistant (5 min)
**Show**: Demo slide with terminal showing `python 02_multi_tool_assistant.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_multi_tool_assistant.py`
**Expected Output**: See terminal for output...

## Slide 10: Challenges & Limitations (3 min)
**Show**: Concept slide: "Challenges & Limitations" — icon on right
**Say**: "Hard to know if the chatbot is actually good without metrics — and 2 more key points.

## Slide 11: Real-World Applications (3 min)
**Show**: Concept slide: "Real-World Applications" — icon on right
**Say**: "Give your chatbot the ability to call external ... — and 2 more key points.

## Slide 12: How It Works (3 min)
**Show**: Concept slide: "How It Works" — icon on right
**Say**: "Step 1: Give your chatbot the ability to call external function — and 2 more key points.

## Slide 13: Common Mistakes to Avoid (3 min)
**Show**: Concept slide: "Common Mistakes to Avoid" — icon on right
**Say**: "Skipping input validation before processing — and 3 more key points.

## Slide 14: Practical Tips & Best Practices (3 min)
**Show**: Concept slide: "Practical Tips & Best Practices" — icon on right
**Say**: "Start simple, iterate toward complexity — and 3 more key points.

## Slide 15: When to Use This Pattern (3 min)
**Show**: Concept slide: "When to Use This Pattern" — icon on right
**Say**: "When manual processes are too slow or error-prone — and 2 more key points.

## Slide 16: Key Takeaways (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Function calling lets chatbots take real actions, not jus...; Define tools as JSON schemas — the LLM decides when to ca...; Always validate tool inputs and handle errors gracefully; Multi-tool assistants require clear tool descriptions for...."
