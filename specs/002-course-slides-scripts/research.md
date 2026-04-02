# Research: Course Slides & Teaching Scripts

**Feature**: 002-course-slides-scripts  
**Date**: 2026-04-01

## Decision 1: Build Architecture — Data-Driven Generation

**Decision**: Use a data-driven approach with JSON content files consumed by a single generation script.

**Rationale**: The existing `ai-evolution-learn/generate_pptx.js` (623 lines) is a monolithic script that hardcodes every slide. Scaling this to 50 modules × 2 languages = 100 decks is impractical. A data-driven approach separates content (JSON) from presentation logic (JS), enabling:
- Single generation script handles all courses
- Language variants share the same structure, only text differs
- New modules can be added by creating a JSON file, not modifying code
- Consistent design is enforced by the shared theme, not per-slide coding

**Alternatives considered**:
- **Monolithic per-course scripts** (like existing generate_pptx.js): Rejected — would require 6 scripts × 600+ lines each, with duplicated layout code.
- **Template-based (Python-pptx with .pptx templates)**: Rejected — less control over programmatic layouts, and existing codebase uses Node.js/PptxGenJS.
- **Markdown-to-slides (Marp, reveal.js)**: Rejected — spec requires .pptx files, not HTML.

## Decision 2: Color Theme — Dark Tech with Per-Course Accents

**Decision**: Shared dark navy base (`0F172A`) with 6 unique accent colors.

| Course | Accent | Hex | Rationale |
|--------|--------|-----|-----------|
| ai-evolution-learn | Cyan | `06B6D4` | Existing theme, continuity |
| ai-testing-learn | Green | `10B981` | Green = pass/success in testing |
| ai-devtools-learn | Violet | `8B5CF6` | Purple = dev tools, VS Code aesthetic |
| ai-chatbot-learn | Amber | `F59E0B` | Warm, conversational |
| ai-automation-learn | Rose | `F43F5E` | Energy, action, automation |
| ai-devops-learn | Teal | `14B8A6` | Infrastructure, stability |

**Rationale**: Reuses the proven `C` palette from existing `generate_pptx.js`. Dark backgrounds provide high contrast for code snippets and work well on screen-sharing (virtual-first requirement). Per-course accents make courses instantly recognizable while maintaining visual cohesion.

**Alternatives considered**:
- **Uniform single accent**: Rejected — courses become indistinguishable.
- **Light theme**: Rejected — clarification session chose dark tech; also worse for code readability.
- **Custom palette from scratch**: Rejected — existing Tailwind-based palette is proven and well-tested.

## Decision 3: Slide Type Templates

**Decision**: Define 7 reusable slide type templates.

| Slide Type | Layout | Use Case |
|------------|--------|----------|
| **title** | Dark bg, centered icon + title + subtitle, accent bar | First slide of every deck |
| **agenda** | Dark bg, numbered list with icons | Second slide, module overview |
| **concept** | Dark bg, left text (headline + 3-4 bullets), right visual (diagram/icon) | Core content slides |
| **code** | Dark bg, code block with syntax-highlighting colors, annotation callouts | Code example slides |
| **comparison** | Dark bg, two-column layout (before/after, problem/solution) | Pain point → solution slides |
| **demo** | Dark bg, terminal-style layout with file path + command + expected output | Live demo transition slides |
| **summary** | Dark bg, key takeaways as icon+text rows, "Next module" teaser | Last content slide |

**Rationale**: These 7 types cover all patterns observed in the existing 16-slide ai-evolution-learn deck and the module README structures. Every slide maps to one template type, ensuring consistency without bespoke per-slide code.

**Alternatives considered**:
- **Free-form per-slide layouts**: Rejected — inconsistent, high effort, 100 decks × 20 slides = 2000 slides to design individually.
- **3 types only (title/content/summary)**: Rejected — too monotonous across 20 slides; code and demo slides need distinct layouts.

## Decision 4: Teaching Script Format

**Decision**: Markdown files with YAML frontmatter and per-slide sections.

```markdown
---
course: ai-evolution-learn
module: 01
title: Foundation LLMs
duration: 50 min
slides: 20
---

# Module 01: Foundation LLMs — Teaching Script

## Pre-Session Setup
- [ ] Terminal open with `cd ai-evolution-learn/01-foundation-llms/examples`
- [ ] Virtual environment activated
- [ ] Verify: `python 01_basic_llm_call.py` runs in mock mode

---

## Slide 1: Title (1 min)
**Show**: Title slide with module name
**Say**: "Welcome to Module 1 — Foundation LLMs. Today we'll understand what LLMs actually are, why they're stateless, and what hallucination looks like in practice."
**Hook**: "Have you ever asked ChatGPT a question and gotten a confidently wrong answer? That's hallucination — and understanding why it happens is the first step to building reliable AI applications."

## Slide 2: Agenda (1 min)
**Show**: Module overview with 4 topics
**Say**: "We'll cover four things today: [read agenda items]. Each one builds on the last."

## Slide 3: What is an LLM? (3 min)
**Show**: Concept slide — text left, architecture diagram right
**Say**: "An LLM is a neural network trained on text data to predict the next token..."
**Key Point**: Emphasize the predictive nature — "It's a very sophisticated autocomplete."

## Slide 4: Live Demo — Basic LLM Call (5 min)
**Show**: Demo slide with file path and command
**Do**: Switch to terminal, run `python 01_basic_llm_call.py`
**Expected Output**: AI-generated health check analysis
**Talk Through**: Point out the request/response structure, the system prompt, temperature setting
```

**Rationale**: YAML frontmatter enables tooling (validation, index generation). Per-slide sections with Show/Say/Do/Key Point fields give instructors clear guidance without being a rigid teleprompter. The setup checklist ensures demos work.

**Alternatives considered**:
- **Speaker notes embedded in .pptx**: Rejected — harder to diff/version in git, can't include checklists or multi-line content easily.
- **Plain text without structure**: Rejected — inconsistent formatting, harder to maintain across 100 scripts.

## Decision 5: Vietnamese Translation Strategy

**Decision**: Separate JSON content files for Vietnamese (not automated translation).

**Approach**:
- Create `course-data/vi/` directory mirroring `course-data/en/` (or use `lang` field in JSON)
- All slide text translated to natural Vietnamese
- Technical terms preserved in English: LLM, RAG, API, MCP, ReAct, token, prompt, embeddings, fine-tuning, function calling, agent, context window, etc.
- Code snippets remain entirely in English (variable names, comments, output)
- Teaching scripts written directly in Vietnamese (not machine-translated)
- File names remain in English for consistency (`module-01-foundation-llms.pptx`)

**Rationale**: Machine translation of technical content is unreliable — it either over-translates terms or produces awkward phrasing. Vietnamese tech workers expect English terms for AI/ML concepts. Manual Vietnamese content ensures quality.

**Alternatives considered**:
- **Automated translation with post-editing**: Rejected — technical AI terminology requires domain expertise; editing effort equals writing from scratch.
- **Bilingual slides (both languages on same slide)**: Rejected — doubles text density, violates the "minimal presentation aid" requirement.

## Decision 6: Content Extraction Strategy

**Decision**: Extract slide content from existing module READMEs + code example docstrings.

Each course module already contains:
1. **README.md**: Pain point, key concepts, learning objectives, module flow
2. **Python examples**: Docstrings with step-by-step explanations, input data, prompts
3. **Mock data JSON**: Realistic AI responses showing expected output

The extraction pipeline:
1. Parse README for: title, pain point, key concepts, "what you'll learn" items
2. Parse Python files for: step descriptions (from comments), function signatures, code snippets (key 5-10 line blocks)
3. Parse mock data for: expected output to show in demo slides
4. Map extracted content to slide types (pain point → comparison slide, concept → concept slide, code → code slide, etc.)

**Rationale**: All content already exists — no new content creation needed for English slides. Vietnamese slides require translation of the extracted text, not original authoring.

## Module Inventory (verified)

| Course | Modules | Module Names |
|--------|---------|-------------|
| ai-evolution-learn | 10 | foundation-llms, prompt-engineering, rag-pattern, function-calling-tools, react-pattern, agentic-ai-basics, multi-agent-systems, context-engineering, mcp-and-skills, modern-agentic-ai |
| ai-testing-learn | 8 | ai-basics-for-testers, ai-generated-test-cases, exploratory-testing-with-ai, test-data-generation, bug-report-analysis, test-result-analysis, regression-detection, ai-testing-pipeline |
| ai-devtools-learn | 8 | ai-basics-for-developers, ai-code-review, refactoring-suggestions, documentation-generation, pr-analysis, code-explanation, ai-assisted-debugging, dev-workflow-integration |
| ai-chatbot-learn | 8 | your-first-chatbot, multi-turn-conversations, intent-entity-recognition, knowledge-grounded-responses, guardrails-safety, tool-using-assistants, evaluation-improvement, production-patterns |
| ai-automation-learn | 8 | ai-basics-for-automation, text-extraction, structured-output, classification-and-routing, data-cleaning, summarization-and-reporting, multi-step-workflows, automation-pipeline |
| ai-devops-learn | 8 | ai-basics-for-devops, log-analysis, anomaly-detection, incident-response, alert-management, troubleshooting, runbook-automation, ai-sre-pipeline |

**Total**: 50 modules → 50 English decks + 50 Vietnamese decks = 100 .pptx files + 100 scripts

## Existing Assets to Reuse

- **Color palette**: `C` object from `ai-evolution-learn/generate_pptx.js` (lines 50-64)
- **Font choices**: `Trebuchet MS` (headings), `Calibri` (body) — already tested in existing deck
- **Icon rendering**: `iconToBase64Png()` helper using react-icons + sharp — reusable
- **Diagram PNGs**: 8 Mermaid diagrams already rendered in `ai-evolution-learn/diagrams/`
- **Node dependencies**: pptxgenjs, react, react-dom, react-icons, sharp — already used
