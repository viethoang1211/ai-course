# Implementation Plan: Applied AI Courses for Developers & QA

**Branch**: `001-ai-applied-courses` | **Date**: 2026-04-01 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-ai-applied-courses/spec.md`

## Summary

Create 5 new applied AI courses (ai-testing-learn, ai-devtools-learn, ai-chatbot-learn, ai-automation-learn, ai-devops-learn) plus a top-level course catalog. Each course follows the proven `ai-evolution-learn` structure: 6–10 pain-point-driven modules, 2–3 runnable Python examples per module, shared LLM client utility, and mock/offline mode. Courses target developers, QA engineers, DevOps, and SREs — focused on practical application, not ML theory.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: openai>=1.12.0, numpy>=1.24.0 (base); additional per-course as needed (max 3 total)  
**Storage**: N/A (file-based educational content — Markdown + Python scripts)  
**Testing**: Manual execution of examples (no automated test suite; examples are self-validating via output)  
**Target Platform**: Cross-platform (Linux, macOS, Windows) — local development environment  
**Project Type**: Educational content repository (Markdown documentation + runnable Python scripts)  
**Performance Goals**: N/A (not a runtime system — examples should execute in <30s each)  
**Constraints**: ≤3 external dependencies per course; mock/offline mode for API-free exploration; ≤200 lines per example script  
**Scale/Scope**: 5 courses × ~8 modules × ~2.5 examples = ~100 Python scripts + ~45 README files + 1 catalog

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Constitution is not yet configured (blank template). No gates to evaluate. Proceeding.

## Project Structure

### Documentation (this feature)

```text
specs/001-ai-applied-courses/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output (course template contract)
└── tasks.md             # Phase 2 output (/speckit.tasks command)
```

### Source Code (repository root)

```text
# Top-level catalog
README.md                        # Course catalog: index of all courses with role mapping

# Existing course (reference pattern)
ai-evolution-learn/              # Existing — untouched
├── README.md
├── requirements.txt
├── generate_pptx.js
├── utils/
│   ├── __init__.py
│   └── llm_client.py
├── 01-foundation-llms/
│   ├── README.md
│   └── examples/
├── ...
└── 10-modern-agentic-ai/

# New course 1: AI-Powered Testing
ai-testing-learn/
├── README.md
├── requirements.txt
├── utils/
│   ├── __init__.py
│   ├── llm_client.py           # Shared LLM client (copied from ai-evolution-learn)
│   └── mock_responses.py       # Mock/offline response loader
├── 01-<module>/
│   ├── README.md
│   └── examples/
│       ├── 01_<example>.py
│       ├── 02_<example>.py
│       └── mock_data/          # Pre-cached JSON responses
├── ...
└── 08-<module>/

# New course 2: AI for Code Review & DevTools
ai-devtools-learn/
├── [same structure as ai-testing-learn]

# New course 3: AI Chatbots & Assistants
ai-chatbot-learn/
├── [same structure as ai-testing-learn]

# New course 4: AI for Data Processing & Automation
ai-automation-learn/
├── [same structure as ai-testing-learn]

# New course 5: AI for DevOps & Monitoring
ai-devops-learn/
├── [same structure as ai-testing-learn]
```

**Structure Decision**: Flat multi-course layout at repository root. Each course is a self-contained directory with its own `utils/`, `requirements.txt`, and numbered module folders — mirroring `ai-evolution-learn/` exactly. A top-level `README.md` serves as the course catalog. The shared `utils/llm_client.py` is copied (not symlinked) into each course to maintain full independence.

## Complexity Tracking

No constitution violations — no entries required.
