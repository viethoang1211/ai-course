---
course: ai-evolution-learn
module: 01
title: "Foundation — Large Language Models (LLMs)"
duration: 50 min
slides: 18
---

# Module 01: Foundation — Large Language Models (LLMs) — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-evolution-learn/01-foundation-llms/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_basic_llm_call.py` runs successfully
- [ ] Verify: `python 02_stateless_demo.py` runs successfully
- [ ] Verify: `python 03_hallucination_demo.py` runs successfully

---

## Slide 1: Foundation — Large Language Models (LLMs) (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Foundation — Large Language Models (LLMs). These pain points drove every subsequent innovation in this course:"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 3 agenda items
**Say**: "Here's what we'll cover today: Understand what LLMs are and how they work at a high level, Know the key milestones: GPT-2 → GPT-3 → ChatGPT → GPT-4 ..., Understand the core limitation: LLMs are stateless text c...."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: What is an LLM? (3 min)
**Show**: Concept slide: "What is an LLM?" — icon on right
**Say**: "Understand what LLMs are and how they work at a high level — and 1 more key points.

## Slide 5: The Timeline (3 min)
**Show**: Concept slide: "The Timeline" — icon on right
**Say**: "Know the key milestones: GPT-2 → GPT-3 → ChatGPT → GPT-4 → Claude/G... — and 1 more key points.

## Slide 6: The Core Architecture: Transformer (3 min)
**Show**: Concept slide: "The Core Architecture: Transformer" — icon on right
**Say**: "Understand the core limitation: LLMs are stateless text completion ... — and 2 more key points.

## Slide 7: The Key Insight: Emergent Abilities (3 min)
**Show**: Concept slide: "The Key Insight: Emergent Abilities" — icon on right
**Say**: "The Key Insight: Emergent Abilities — and 2 more key points.

## Slide 8: 1. No Memory — Stateless by Design (3 min)
**Show**: Concept slide: "1. No Memory — Stateless by Design" — icon on right
**Say**: "1. No Memory — Stateless by Design — and 2 more key points.

## Slide 9: 2. Knowledge Cutoff — Frozen in Time (3 min)
**Show**: Concept slide: "2. Knowledge Cutoff — Frozen in Time" — icon on right
**Say**: "2. Knowledge Cutoff — Frozen in Time — and 2 more key points.

## Slide 10: 3. Hallucination — Confident but Wrong (3 min)
**Show**: Concept slide: "3. Hallucination — Confident but Wrong" — icon on right
**Say**: "3. Hallucination — Confident but Wrong — and 2 more key points.

## Slide 11: 4. No Actions — Can Only Generate Text (3 min)
**Show**: Concept slide: "4. No Actions — Can Only Generate Text" — icon on right
**Say**: "4. No Actions — Can Only Generate Text — and 2 more key points.

## Slide 12: Basic LLM API Call (4 min)
**Show**: Code slide showing 01_basic_llm_call.py
**Say**: "Let me walk you through this code. Key function: basic_completion()"

## Slide 13: Live Demo — Basic LLM API Call (5 min)
**Show**: Demo slide with terminal showing `python 01_basic_llm_call.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_basic_llm_call.py`
**Expected Output**: See terminal for output...

## Slide 14: LLM Statelessness Demo (4 min)
**Show**: Code slide showing 02_stateless_demo.py
**Say**: "Let me walk you through this code. Key function: single_call()"

## Slide 15: Live Demo — LLM Statelessness Demo (5 min)
**Show**: Demo slide with terminal showing `python 02_stateless_demo.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_stateless_demo.py`
**Expected Output**: See terminal for output...

## Slide 16: Hallucination Demo (4 min)
**Show**: Code slide showing 03_hallucination_demo.py
**Say**: "Let me walk you through this code. Key function: ask_llm()"

## Slide 17: Live Demo — Hallucination Demo (5 min)
**Show**: Demo slide with terminal showing `python 03_hallucination_demo.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 03_hallucination_demo.py`
**Expected Output**: See terminal for output...

## Slide 18: Key Takeaways (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: Understand what LLMs are and how they work at a high level; Know the key milestones: GPT-2 → GPT-3 → ChatGPT → GPT-4 ...; Understand the core limitation: LLMs are stateless text c...."
