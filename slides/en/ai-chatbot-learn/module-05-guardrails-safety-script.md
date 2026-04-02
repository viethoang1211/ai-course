---
course: ai-chatbot-learn
module: 05
title: "Guardrails & Safety"
duration: 50 min
slides: 16
---

# Module 05: Guardrails & Safety — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-chatbot-learn/05-guardrails-safety/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_input_validation.py` runs successfully
- [ ] Verify: `python 02_output_guardrails.py` runs successfully
- [ ] Verify: `python 03_topic_boundaries.py` runs successfully

---

## Slide 1: Guardrails & Safety (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Guardrails & Safety. Validate and sanitize user inputs before processing"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Validate and sanitize user inputs before processing, Implement output guardrails to filter harmful content, Set topic boundaries to keep the chatbot on-task, Defend against common prompt injection attacks."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: Defense in Depth (3 min)
**Show**: Concept slide: "Defense in Depth" — icon on right
**Say**: "Validate and sanitize user inputs before processing — and 2 more key points.

## Slide 5: Guardrail Layers (3 min)
**Show**: Concept slide: "Guardrail Layers" — icon on right
**Say**: "Implement output guardrails to filter harmful content — and 2 more key points.

## Slide 6: Input Validation (4 min)
**Show**: Code slide showing 01_input_validation.py
**Say**: "Let me walk you through this code. Key function: basic_input_check()"

## Slide 7: Live Demo — Input Validation (5 min)
**Show**: Demo slide with terminal showing `python 01_input_validation.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_input_validation.py`
**Expected Output**: See terminal for output...

## Slide 8: Output Guardrails (4 min)
**Show**: Code slide showing 02_output_guardrails.py
**Say**: "Let me walk you through this code. Key function: check_output_safety()"

## Slide 9: Live Demo — Output Guardrails (5 min)
**Show**: Demo slide with terminal showing `python 02_output_guardrails.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_output_guardrails.py`
**Expected Output**: See terminal for output...

## Slide 10: Topic Boundaries (4 min)
**Show**: Code slide showing 03_topic_boundaries.py
**Say**: "Let me walk you through this code. Key function: check_topic()"

## Slide 11: Live Demo — Topic Boundaries (5 min)
**Show**: Demo slide with terminal showing `python 03_topic_boundaries.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 03_topic_boundaries.py`
**Expected Output**: See terminal for output...

## Slide 12: Challenges & Limitations (3 min)
**Show**: Concept slide: "Challenges & Limitations" — icon on right
**Say**: "Chatbot can only talk — it can't take actions like booking or query... — and 2 more key points.

## Slide 13: Real-World Applications (3 min)
**Show**: Concept slide: "Real-World Applications" — icon on right
**Say**: "Validate and sanitize user inputs before proces... — and 2 more key points.

## Slide 14: How It Works (3 min)
**Show**: Concept slide: "How It Works" — icon on right
**Say**: "Step 1: Validate and sanitize user inputs before processing — and 2 more key points.

## Slide 15: Common Mistakes to Avoid (3 min)
**Show**: Concept slide: "Common Mistakes to Avoid" — icon on right
**Say**: "Skipping input validation before processing — and 3 more key points.

## Slide 16: Key Takeaways (2 min)
**Show**: Key takeaways (4 items) and next module teaser
**Say**: "Let's recap the key takeaways: Guardrails are essential for any production chatbot; Defense in depth: validate input, constrain topics, filte...; AI-based classification is more robust than keyword filte...; Test guardrails with adversarial inputs before deploying."
