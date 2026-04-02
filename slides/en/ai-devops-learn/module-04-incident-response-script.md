---
course: ai-devops-learn
module: 04
title: "Incident Response"
duration: 50 min
slides: 16
---

# Module 04: Incident Response — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devops-learn/04-incident-response/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_incident_summarizer.py` runs successfully
- [ ] Verify: `python 02_timeline_generator.py` runs successfully

---

## Slide 1: Incident Response (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Incident Response. Auto-generate structured incident summaries from raw data"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Auto-generate structured incident summaries from raw data, Build timelines from heterogeneous sources (alerts, logs,..., Calculate key incident metrics (TTD, TTM), Produce blameless, factual post-incident documentation."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: From Raw Data to Structured Summaries (3 min)
**Show**: Concept slide: "From Raw Data to Structured Summaries" — icon on right
**Say**: "Auto-generate structured incident summaries from raw data — and 2 more key points.

## Slide 5: What AI Produces (3 min)
**Show**: Concept slide: "What AI Produces" — icon on right
**Say**: "Build timelines from heterogeneous sources (alerts, logs, chat) — and 2 more key points.

## Slide 6: Timeline Correlation (3 min)
**Show**: Concept slide: "Timeline Correlation" — icon on right
**Say**: "Calculate key incident metrics (TTD, TTM) — and 2 more key points.

## Slide 7: Incident Summarizer (4 min)
**Show**: Code slide showing 01_incident_summarizer.py
**Say**: "Let me walk you through this code. Key function: summarize_incident()"

## Slide 8: Live Demo — Incident Summarizer (5 min)
**Show**: Demo slide with terminal showing `python 01_incident_summarizer.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_incident_summarizer.py`
**Expected Output**: See terminal for output...

## Slide 9: Incident Timeline Generator (4 min)
**Show**: Code slide showing 02_timeline_generator.py
**Say**: "Let me walk you through this code. Key function: build_timeline()"

## Slide 10: Live Demo — Incident Timeline Generator (5 min)
**Show**: Demo slide with terminal showing `python 02_timeline_generator.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_timeline_generator.py`
**Expected Output**: See terminal for output...

## Slide 11: Challenges & Limitations (3 min)
**Show**: Concept slide: "Challenges & Limitations" — icon on right
**Say**: "Summarizes one incident at a time but can't handle a flood of alerts — and 2 more key points.

## Slide 12: Real-World Applications (3 min)
**Show**: Concept slide: "Real-World Applications" — icon on right
**Say**: "Auto-generate structured incident summaries fro... — and 2 more key points.

## Slide 13: How It Works (3 min)
**Show**: Concept slide: "How It Works" — icon on right
**Say**: "Step 1: Auto-generate structured incident summaries from raw da — and 2 more key points.

## Slide 14: Common Mistakes to Avoid (3 min)
**Show**: Concept slide: "Common Mistakes to Avoid" — icon on right
**Say**: "Skipping input validation before processing — and 3 more key points.

## Slide 15: Practical Tips & Best Practices (3 min)
**Show**: Concept slide: "Practical Tips & Best Practices" — icon on right
**Say**: "Start simple, iterate toward complexity — and 3 more key points.

## Slide 16: Key Takeaways (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI can produce incident summaries in seconds from scatter...; Timeline correlation across sources reveals trigger, dete...; Always review AI-generated summaries for accuracy before ...."
