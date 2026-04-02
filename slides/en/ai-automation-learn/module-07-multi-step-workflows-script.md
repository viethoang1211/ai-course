---
course: ai-automation-learn
module: 07
title: "Multi-Step Workflows"
duration: 50 min
slides: 16
---

# Module 07: Multi-Step Workflows — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-automation-learn/07-multi-step-workflows/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_chained_processing.py` runs successfully
- [ ] Verify: `python 02_validation_pipeline.py` runs successfully

---

## Slide 1: Multi-Step Workflows (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Multi-Step Workflows. Chain multiple AI calls into a processing pipeline"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Chain multiple AI calls into a processing pipeline, Pass output from one step as input to the next, Implement validation between pipeline stages, Handle errors gracefully in multi-step flows."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: Pipeline Pattern (3 min)
**Show**: Concept slide: "Pipeline Pattern" — icon on right
**Say**: "Chain multiple AI calls into a processing pipeline — and 2 more key points.

## Slide 5: Chaining Strategies (3 min)
**Show**: Concept slide: "Chaining Strategies" — icon on right
**Say**: "Pass output from one step as input to the next — and 2 more key points.

## Slide 6: Chained Processing (4 min)
**Show**: Code slide showing 01_chained_processing.py
**Say**: "Let me walk you through this code. Key function: step_classify()"

## Slide 7: Live Demo — Chained Processing (5 min)
**Show**: Demo slide with terminal showing `python 01_chained_processing.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_chained_processing.py`
**Expected Output**: See terminal for output...

## Slide 8: Validation Pipeline (4 min)
**Show**: Code slide showing 02_validation_pipeline.py
**Say**: "Let me walk you through this code. Key function: step_parse()"

## Slide 9: Live Demo — Validation Pipeline (5 min)
**Show**: Demo slide with terminal showing `python 02_validation_pipeline.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_validation_pipeline.py`
**Expected Output**: See terminal for output...

## Slide 10: Challenges & Limitations (3 min)
**Show**: Concept slide: "Challenges & Limitations" — icon on right
**Say**: "Individual workflows don't compose into a reliable automated system — and 2 more key points.

## Slide 11: Real-World Applications (3 min)
**Show**: Concept slide: "Real-World Applications" — icon on right
**Say**: "Chain multiple AI calls into a processing pipeline — and 2 more key points.

## Slide 12: How It Works (3 min)
**Show**: Concept slide: "How It Works" — icon on right
**Say**: "Step 1: Chain multiple AI calls into a processing pipeline — and 2 more key points.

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
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: Chain AI calls by using one step's output as the next ste...; Validate between steps to catch errors early; Conditional branching lets you handle different data type...."
