---
course: ai-devops-learn
module: 05
title: "Alert Management"
duration: 50 min
slides: 16
---

# Module 05: Alert Management — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-devops-learn/05-alert-management/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_alert_classifier.py` runs successfully
- [ ] Verify: `python 02_alert_correlation.py` runs successfully

---

## Slide 1: Alert Management (1 min)
**Show**: Title slide with module name and subtitle
**Say**: "Welcome to this module — Alert Management. Classify alerts by priority, category, and ownership"

## Slide 2: What We'll Cover (1 min)
**Show**: Module overview with 4 agenda items
**Say**: "Here's what we'll cover today: Classify alerts by priority, category, and ownership, Correlate related alerts into unified incidents, Reduce alert noise by grouping symptom alerts under root ..., Build an AI-powered alert triage pipeline."

## Slide 3: The Problem We're Solving (3 min)
**Show**: Two-column comparison: Without This vs With This Module
**Say**: "On the left we have the problem — Without This. On the right, the solution — With This Module."

## Slide 4: Alert Classification (3 min)
**Show**: Concept slide: "Alert Classification" — icon on right
**Say**: "Classify alerts by priority, category, and ownership — and 2 more key points.

## Slide 5: Classification Dimensions (3 min)
**Show**: Concept slide: "Classification Dimensions" — icon on right
**Say**: "Correlate related alerts into unified incidents — and 2 more key points.

## Slide 6: Alert Correlation (3 min)
**Show**: Concept slide: "Alert Correlation" — icon on right
**Say**: "Reduce alert noise by grouping symptom alerts under root causes — and 2 more key points.

## Slide 7: Alert Classifier (4 min)
**Show**: Code slide showing 01_alert_classifier.py
**Say**: "Let me walk you through this code. Key function: classify_alerts()"

## Slide 8: Live Demo — Alert Classifier (5 min)
**Show**: Demo slide with terminal showing `python 01_alert_classifier.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 01_alert_classifier.py`
**Expected Output**: See terminal for output...

## Slide 9: Alert Correlation — Implementation (4 min)
**Show**: Code slide showing 02_alert_correlation.py
**Say**: "Let me walk you through this code. Key function: correlate_alerts()"

## Slide 10: Live Demo — Alert Correlation (5 min)
**Show**: Demo slide with terminal showing `python 02_alert_correlation.py`
**Say**: "Let me switch to the terminal and show you this in action."
**Do**: Switch to terminal, run `python 02_alert_correlation.py`
**Expected Output**: See terminal for output...

## Slide 11: Challenges & Limitations (3 min)
**Show**: Concept slide: "Challenges & Limitations" — icon on right
**Say**: "Classifies and correlates alerts but doesn't explain *why* the prob... — and 2 more key points.

## Slide 12: Real-World Applications (3 min)
**Show**: Concept slide: "Real-World Applications" — icon on right
**Say**: "Classify alerts by priority, category, and owne... — and 2 more key points.

## Slide 13: How It Works (3 min)
**Show**: Concept slide: "How It Works" — icon on right
**Say**: "Step 1: Classify alerts by priority, category, and ownership — and 2 more key points.

## Slide 14: Common Mistakes to Avoid (3 min)
**Show**: Concept slide: "Common Mistakes to Avoid" — icon on right
**Say**: "Skipping input validation before processing — and 3 more key points.

## Slide 15: Practical Tips & Best Practices (3 min)
**Show**: Concept slide: "Practical Tips & Best Practices" — icon on right
**Say**: "Start simple, iterate toward complexity — and 3 more key points.

## Slide 16: Key Takeaways (2 min)
**Show**: Key takeaways (3 items) and next module teaser
**Say**: "Let's recap the key takeaways: AI classification turns a wall of alerts into a prioritiz...; Alert correlation reduces dozens of alerts to a handful o...; Combine classification and correlation for effective on-c...."
