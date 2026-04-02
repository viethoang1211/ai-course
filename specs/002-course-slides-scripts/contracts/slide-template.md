# Contract: Slide Deck Template

**Feature**: 002-course-slides-scripts  
**Date**: 2026-04-01

## File Structure Contract

Every module deck follows this exact file naming and placement:

```
slides/
├── {en|vi}/
│   └── {course-id}/
│       ├── README.md                                    # Course slide index
│       ├── module-{NN}-{slug}.pptx                     # Slide deck
│       └── module-{NN}-{slug}-script.md                # Teaching script
```

**Examples**:
- `slides/en/ai-evolution-learn/module-01-foundation-llms.pptx`
- `slides/en/ai-evolution-learn/module-01-foundation-llms-script.md`
- `slides/vi/ai-testing-learn/module-03-exploratory-testing-with-ai.pptx`

## Slide Deck Contract (.pptx)

### Required Slide Order

Every deck MUST contain these slides in this order:

| Position | Type | Content |
|----------|------|---------|
| 1 | title | Course name, module number + title, accent bar, icon |
| 2 | agenda | 4–6 agenda items with numbering |
| 3–N | content | Mix of: concept, code, comparison, demo slides |
| N+1 | summary | Key takeaways, next module teaser |

### Slide Count

- Minimum: 15 slides
- Maximum: 25 slides
- Target: 18–22 slides

### Visual Requirements (every slide)

- Dark navy background (`0F172A`)
- Top accent bar (6px, course accent color)
- At least one visual element: icon, diagram, code block, or data callout
- No text-only slides
- Minimum body font size: 24pt (virtual delivery)
- Font: Trebuchet MS (headings), Calibri (body)

### Design System

**Base colors** (shared):
```
navy:      0F172A   (primary background)
darkSlate: 1E293B   (card/section background)
slate:     334155   (borders, dividers)
muted:     94A3B8   (secondary text)
light:     E2E8F0   (primary text)
offWhite:  F8FAFC   (emphasis text)
white:     FFFFFF   (highlights)
```

**Course accent colors**:
```
ai-evolution-learn:   06B6D4 (cyan)
ai-testing-learn:     10B981 (green)
ai-devtools-learn:    8B5CF6 (violet)
ai-chatbot-learn:     F59E0B (amber)
ai-automation-learn:  F43F5E (rose)
ai-devops-learn:      14B8A6 (teal)
```

## Teaching Script Contract (.md)

### Required Structure

```markdown
---
course: {course-id}
module: {NN}
title: {Module Title}
duration: {NN} min
slides: {count}
---

# Module {NN}: {Title} — Teaching Script

## Pre-Session Setup
- [ ] checklist item 1
- [ ] checklist item 2

---

## Slide {N}: {Title} ({duration})
**Show**: what's on the slide
**Say**: what to say
**Key Point**: emphasis (optional)
**Do**: demo action (for demo slides only)
**Expected Output**: (for demo slides only)
```

### Required Fields Per Slide

| Field | Required | Description |
|-------|----------|-------------|
| Show | Yes | Brief description of slide content |
| Say | Yes | 1–3 sentence talking points |
| Key Point | No | One emphasis sentence |
| Do | Demo slides only | Terminal command or action |
| Expected Output | Demo slides only | 2–5 line expected output |

### Timing Contract

- Total duration: 45–60 minutes per module
- Title slide: 1 min
- Agenda slide: 1–2 min
- Concept slides: 2–4 min each
- Code slides: 3–5 min each
- Demo slides: 4–6 min each
- Summary slide: 2–3 min

## Course Index README Contract

### Required Structure

```markdown
# {Course Name} — Slide Decks ({Language})

| Module | Slides | Duration | Topic |
|--------|--------|----------|-------|
| [Module 01: {Title}](module-01-{slug}.pptx) | {N} slides | {N} min | {one-line} |
| ... | ... | ... | ... |

## Teaching Scripts

| Module | Script |
|--------|--------|
| Module 01: {Title} | [Script](module-01-{slug}-script.md) |
| ... | ... |

## Usage

1. Open the .pptx file in PowerPoint/Google Slides
2. Open the corresponding script in your editor
3. Follow the Pre-Session Setup checklist
4. Present slides while reading from the script
```

## Vietnamese Translation Rules

1. Slide titles and bullet text → Vietnamese
2. Code snippets → English (unchanged)
3. Technical terms preserved in English: LLM, RAG, API, MCP, ReAct, token, prompt, embeddings, fine-tuning, function calling, agent, context window, vector store, orchestrator, pipeline
4. File names → English (unchanged)
5. Teaching script narration → Vietnamese
6. Demo commands → English (unchanged)
7. Same slide count and order as English version
