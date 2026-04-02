---
course: ai-chatbot-learn
module: 04
title: "Knowledge-Grounded Responses"
duration: 50 min
slides: 16
---

# Module 04: Knowledge-Grounded Responses — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/04-knowledge-grounded-responses/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_simple_knowledge_base.py` runs successfully
- [ ] Verify: `python 02_rag_chatbot.py` runs successfully

---

## Slide 1: Knowledge-Grounded Responses (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Knowledge-Grounded Responses. Ground chatbot responses in your own data to prevent hallucination"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Ground chatbot responses in your own data to prevent hall..., Build a simple FAQ knowledge base with retrieval, Implement a basic RAG (Retrieval-Augmented Generation) ch..., Understand when to use knowledge grounding vs. general re...."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: Without vs. With Knowledge Grounding (3 min)
**Show**: Concept slide: "Without vs. With Knowledge Grounding" — icon on right
**Say**: "Ground chatbot responses in your own data to prevent hallucination — and 2 more key points.

## Slide 5: Knowledge Grounding Approaches (3 min)
**Show**: Concept slide: "Knowledge Grounding Approaches" — icon on right
**Say**: "Build a simple FAQ knowledge base with retrieval — and 2 more key points.

## Slide 6: The RAG Pattern (3 min)
**Show**: Concept slide: "The RAG Pattern" — icon on right
**Say**: "Implement a basic RAG (Retrieval-Augmented Generation) chatbot — and 2 more key points.

## Slide 7: Simple Knowledge Base (4 min)
**Show**: Code slide showing 01_simple_knowledge_base.py
**Say**: "Let me walk you through this code. Key function: find_relevant_knowledge()"

## Slide 8: Live Demo — Simple Knowledge Base (5 min)
**Show**: Demo slide with terminal showing `python 01_simple_knowledge_base.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_simple_knowledge_base.py`
**Expected Output**: See terminal for output...

## Slide 9: RAG Chatbot (4 min)
**Show**: Code slide showing 02_rag_chatbot.py
**Say**: "Let me walk you through this code. Key function: retrieve_relevant_docs()"

## Slide 10: Live Demo — RAG Chatbot (5 min)
**Show**: Demo slide with terminal showing `python 02_rag_chatbot.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_rag_chatbot.py`
**Expected Output**: See terminal for output...

## Slide 11: Challenges & Limitations (3 min)
**Show**: Concept slide: "Challenges & Limitations" — icon on right
**Say**: "Chatbot can still be manipulated with adversarial prompts — and 2 more key points.

## Slide 12: Real-World Applications (3 min)
**Show**: Concept slide: "Real-World Applications" — icon on right
**Say**: "Ground chatbot responses in your own data to pr... — and 2 more key points.

## Slide 13: How It Works (3 min)
**Show**: Concept slide: "How It Works" — icon on right
**Say**: "Step 1: Ground chatbot responses in your own data to prevent ha — and 2 more key points.

## Slide 14: Common Mistakes to Avoid (3 min)
**Show**: Concept slide: "Common Mistakes to Avoid" — icon on right
**Say**: "Skipping input validation before processing — and 3 more key points.

## Slide 15: Practical Tips & Best Practices (3 min)
**Show**: Concept slide: "Practical Tips & Best Practices" — icon on right
**Say**: "Start simple, iterate toward complexity — and 3 more key points.

## Slide 16: Key Takeaways (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Knowledge grounding is essential to prevent hallucination; Start simple: in-prompt FAQ works well for small knowledg...; RAG (Retrieve → Augment → Generate) scales to larger docu...; Always cite sources so users can verify answers."
