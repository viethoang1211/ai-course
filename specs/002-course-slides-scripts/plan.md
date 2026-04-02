# Implementation Plan: Course Slides & Teaching Scripts

**Branch**: `002-course-slides-scripts` | **Date**: 2026-04-01 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/002-course-slides-scripts/spec.md`

## Summary

Create 100 PowerPoint slide decks (50 English + 50 Vietnamese) with accompanying Markdown teaching scripts for all 6 AI courses (50 modules total). Slides use a dark tech theme via PptxGenJS, stored under `slides/en/` and `slides/vi/` at the repository root. Each module gets a 15–25 slide deck plus a per-slide teaching script with timing cues and live demo instructions.

## Technical Context

**Language/Version**: Node.js 20.x (PptxGenJS for .pptx generation), Markdown for scripts  
**Primary Dependencies**: pptxgenjs, react-icons, react, react-dom, sharp (existing in ai-evolution-learn)  
**Storage**: Files — .pptx and .md under `slides/{en,vi}/{course}/`  
**Testing**: Manual review + automated slide count validation script  
**Target Platform**: Cross-platform (PowerPoint, Google Slides, LibreOffice Impress)  
**Project Type**: Content generation (static files produced by a build script)  
**Performance Goals**: N/A (build-time generation, not runtime)  
**Constraints**: 15–25 slides per deck, ~45–60 min teaching time per module, virtual-first (screen sharing optimized)  
**Scale/Scope**: 50 modules × 2 languages = 100 .pptx files + 100 .md scripts + 12 index READMEs

## Constitution Check

*GATE: Constitution is a placeholder template — no project-specific principles defined.*

**Result: PASS** — No constraints to evaluate. Proceeding to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/002-course-slides-scripts/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── slide-template.md
└── tasks.md             # Phase 2 output (/speckit.tasks)
```

### Source Code (repository root)

```text
slides/
├── generate-slides.js    # Main generation script (PptxGenJS)
├── theme.js              # Shared dark-tech theme (colors, fonts, layouts)
├── course-data/          # Per-course JSON content definitions
│   ├── en/               # English content
│   │   ├── ai-evolution-learn.json
│   │   ├── ai-testing-learn.json
│   │   ├── ai-devtools-learn.json
│   │   ├── ai-chatbot-learn.json
│   │   ├── ai-automation-learn.json
│   │   └── ai-devops-learn.json
│   └── vi/               # Vietnamese content (translated from en/)
│       ├── ai-evolution-learn.json
│       ├── ai-testing-learn.json
│       ├── ai-devtools-learn.json
│       ├── ai-chatbot-learn.json
│       ├── ai-automation-learn.json
│       └── ai-devops-learn.json
├── package.json          # Node deps (pptxgenjs, sharp, react-icons)
├── en/                   # English output
│   ├── ai-evolution-learn/
│   │   ├── README.md
│   │   ├── module-01-foundation-llms.pptx
│   │   ├── module-01-foundation-llms-script.md
│   │   ├── module-02-prompt-engineering.pptx
│   │   ├── module-02-prompt-engineering-script.md
│   │   └── ... (10 modules)
│   ├── ai-testing-learn/
│   │   ├── README.md
│   │   └── ... (8 modules)
│   ├── ai-devtools-learn/  ... (8 modules)
│   ├── ai-chatbot-learn/   ... (8 modules)
│   ├── ai-automation-learn/ ... (8 modules)
│   └── ai-devops-learn/    ... (8 modules)
└── vi/                   # Vietnamese output (mirrors en/ structure)
    ├── ai-evolution-learn/
    │   ├── README.md
    │   └── ... (10 modules)
    └── ... (5 more courses)
```

**Structure Decision**: A single `slides/` directory at repo root (per spec FR-001) with `en/` and `vi/` subdirectories. Build tools (`generate-slides.js`, `theme.js`, `course-data/`) live at `slides/` root alongside output folders. This avoids a separate build directory and keeps the generation pipeline co-located with its output.

## Complexity Tracking

No constitutional violations — no tracking needed.
