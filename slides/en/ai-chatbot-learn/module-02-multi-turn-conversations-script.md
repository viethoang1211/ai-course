---
course: ai-chatbot-learn
module: 02
title: "Multi-Turn Conversations"
duration: 50 min
slides: 16
---

# Module 02: Multi-Turn Conversations — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/02-multi-turn-conversations/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_conversation_history.py` runs successfully
- [ ] Verify: `python 02_context_window_management.py` runs successfully

---

## Slide 1: Multi-Turn Conversations (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Multi-Turn Conversations. Maintain conversation history across multiple turns"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Maintain conversation history across multiple turns, Understand the messages array pattern for context, Handle context window limits with summarization, Implement a sliding window approach for long conversations."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: Single-Turn vs. Multi-Turn (3 min)
**Show**: Concept slide: "Single-Turn vs. Multi-Turn" — icon on right
**Say**: "Maintain conversation history across multiple turns — and 2 more key points.

## Slide 5: The Messages Array Pattern (3 min)
**Show**: Concept slide: "The Messages Array Pattern" — icon on right
**Say**: "Understand the messages array pattern for context — and 2 more key points.

## Slide 6: Managing Long Conversations (3 min)
**Show**: Concept slide: "Managing Long Conversations" — icon on right
**Say**: "Handle context window limits with summarization — and 2 more key points.

## Slide 7: Conversation History (4 min)
**Show**: Code slide showing 01_conversation_history.py
**Say**: "Let me walk you through this code. Key function: ConversationBot()"

## Slide 8: Live Demo — Conversation History (5 min)
**Show**: Demo slide with terminal showing `python 01_conversation_history.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_conversation_history.py`
**Expected Output**: See terminal for output...

## Slide 9: Context Window Management (4 min)
**Show**: Code slide showing 02_context_window_management.py
**Say**: "Let me walk you through this code. Key function: estimate_tokens()"

## Slide 10: Live Demo — Context Window Management (5 min)
**Show**: Demo slide with terminal showing `python 02_context_window_management.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_context_window_management.py`
**Expected Output**: See terminal for output...

## Slide 11: Challenges & Limitations (3 min)
**Show**: Concept slide: "Challenges & Limitations" — icon on right
**Say**: "The chatbot responds to everything — can't distinguish intent — and 2 more key points.

## Slide 12: Real-World Applications (3 min)
**Show**: Concept slide: "Real-World Applications" — icon on right
**Say**: "Maintain conversation history across multiple t... — and 2 more key points.

## Slide 13: How It Works (3 min)
**Show**: Concept slide: "How It Works" — icon on right
**Say**: "Step 1: Maintain conversation history across multiple turns — and 2 more key points.

## Slide 14: Common Mistakes to Avoid (3 min)
**Show**: Concept slide: "Common Mistakes to Avoid" — icon on right
**Say**: "Skipping input validation before processing — and 3 more key points.

## Slide 15: Practical Tips & Best Practices (3 min)
**Show**: Concept slide: "Practical Tips & Best Practices" — icon on right
**Say**: "Start simple, iterate toward complexity — and 3 more key points.

## Slide 16: Key Takeaways (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Multi-turn context is achieved by passing the full messag...; The messages array (system + user + assistant turns) is t...; Long conversations need window management to stay within ...; Summarization preserves important context while reducing ...."
