# Tasks: Course Slides & Teaching Scripts

**Input**: Design documents from `/specs/002-course-slides-scripts/`
**Prerequisites**: plan.md ✓, spec.md ✓, research.md ✓, data-model.md ✓, contracts/ ✓, quickstart.md ✓

**Tests**: Not explicitly requested in spec — test tasks omitted. Validation tasks included in Polish phase.

**Organization**: Tasks grouped by user story. US3 (Consistent Design) is satisfied by Phase 2 (theme.js). US4 (Folder Structure) is satisfied by Phase 1 (directory setup). Both are validated in Phase 5.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization, folder structure, and dependency installation (satisfies US4)

- [x] T001 Create slides/ directory structure with en/ and vi/ subdirectories and per-course subfolders for all 6 courses in slides/
- [x] T002 Create slides/package.json with pptxgenjs, react-icons, react, react-dom, and sharp dependencies in slides/package.json
- [x] T003 Install npm dependencies in slides/ via `npm install`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Shared design system and generation scripts that ALL content tasks depend on (satisfies US3)

**⚠️ CRITICAL**: No content creation can begin until this phase is complete

- [x] T004 Create shared dark tech design system with base colors (navy 0F172A, darkSlate 1E293B, slate 334155, muted 94A3B8, light E2E8F0, offWhite F8FAFC), 6 per-course accent colors, font definitions (Trebuchet MS headings, Calibri body), and 7 slide type layout functions (title, agenda, concept, code, comparison, demo, summary) in slides/theme.js
- [x] T005 Create main .pptx generator that reads JSON course-data files and produces slide decks using theme.js layouts, supporting --course, --lang, and --all CLI flags in slides/generate-slides.js
- [x] T006 Create teaching script Markdown generator that reads JSON course-data files and produces per-module script files with YAML frontmatter and per-slide Show/Say/Do/KeyPoint sections in slides/generate-scripts.js
- [x] T007 Pilot validation — create minimal slides/course-data/en/ai-evolution-learn.json with Module 01 only (title, agenda, ~18 concept/code/demo/comparison slides, summary), generate test .pptx and .md script, verify output renders correctly

**Checkpoint**: Generator validated — content creation can now begin

---

## Phase 3: User Story 1 — English Slide Decks & Teaching Scripts (Priority: P1) 🎯 MVP

**Goal**: Complete English .pptx slide decks and Markdown teaching scripts for all 6 courses (50 modules total)

**Independent Test**: An instructor can open any English .pptx, see well-structured slides covering all module concepts, and read the accompanying teaching script to deliver a 45–60 min session without referencing the course README.

### Pilot Course: ai-evolution-learn (10 modules)

- [x] T008 [US1] Complete slides/course-data/en/ai-evolution-learn.json with all 10 modules' slide content extracted from ai-evolution-learn/*/README.md and examples/ (module-01 through module-10, 15–25 slides each) in slides/course-data/en/ai-evolution-learn.json
- [x] T009 [US1] Generate all 10 English .pptx slide decks for ai-evolution-learn via `node generate-slides.js --course ai-evolution-learn --lang en` outputting to slides/en/ai-evolution-learn/
- [x] T010 [US1] Generate all 10 English teaching scripts for ai-evolution-learn via `node generate-scripts.js --course ai-evolution-learn --lang en` outputting to slides/en/ai-evolution-learn/module-NN-{slug}-script.md
- [x] T011 [P] [US1] Create English course slide index listing all 10 module decks with links and descriptions in slides/en/ai-evolution-learn/README.md

**MVP Checkpoint**: ai-evolution-learn English slides fully functional — validate before continuing

### Remaining Courses (parallelizable after pilot validation)

#### ai-testing-learn (8 modules)

- [x] T012 [P] [US1] Create slides/course-data/en/ai-testing-learn.json with all 8 modules' slide content extracted from ai-testing-learn/*/README.md and examples/ in slides/course-data/en/ai-testing-learn.json
- [x] T013 [US1] Generate all 8 English .pptx slide decks for ai-testing-learn via `node generate-slides.js --course ai-testing-learn --lang en` outputting to slides/en/ai-testing-learn/
- [x] T014 [US1] Generate all 8 English teaching scripts for ai-testing-learn to slides/en/ai-testing-learn/module-NN-{slug}-script.md
- [x] T015 [P] [US1] Create English course slide index in slides/en/ai-testing-learn/README.md

#### ai-devtools-learn (8 modules)

- [x] T016 [P] [US1] Create slides/course-data/en/ai-devtools-learn.json with all 8 modules' slide content extracted from ai-devtools-learn/*/README.md and examples/ in slides/course-data/en/ai-devtools-learn.json
- [x] T017 [US1] Generate all 8 English .pptx slide decks for ai-devtools-learn via `node generate-slides.js --course ai-devtools-learn --lang en` outputting to slides/en/ai-devtools-learn/
- [x] T018 [US1] Generate all 8 English teaching scripts for ai-devtools-learn to slides/en/ai-devtools-learn/module-NN-{slug}-script.md
- [x] T019 [P] [US1] Create English course slide index in slides/en/ai-devtools-learn/README.md

#### ai-chatbot-learn (8 modules)

- [x] T020 [P] [US1] Create slides/course-data/en/ai-chatbot-learn.json with all 8 modules' slide content extracted from ai-chatbot-learn/*/README.md and examples/ in slides/course-data/en/ai-chatbot-learn.json
- [x] T021 [US1] Generate all 8 English .pptx slide decks for ai-chatbot-learn via `node generate-slides.js --course ai-chatbot-learn --lang en` outputting to slides/en/ai-chatbot-learn/
- [x] T022 [US1] Generate all 8 English teaching scripts for ai-chatbot-learn to slides/en/ai-chatbot-learn/module-NN-{slug}-script.md
- [x] T023 [P] [US1] Create English course slide index in slides/en/ai-chatbot-learn/README.md

#### ai-automation-learn (8 modules)

- [x] T024 [P] [US1] Create slides/course-data/en/ai-automation-learn.json with all 8 modules' slide content extracted from ai-automation-learn/*/README.md and examples/ in slides/course-data/en/ai-automation-learn.json
- [x] T025 [US1] Generate all 8 English .pptx slide decks for ai-automation-learn via `node generate-slides.js --course ai-automation-learn --lang en` outputting to slides/en/ai-automation-learn/
- [x] T026 [US1] Generate all 8 English teaching scripts for ai-automation-learn to slides/en/ai-automation-learn/module-NN-{slug}-script.md
- [x] T027 [P] [US1] Create English course slide index in slides/en/ai-automation-learn/README.md

#### ai-devops-learn (8 modules)

- [x] T028 [P] [US1] Create slides/course-data/en/ai-devops-learn.json with all 8 modules' slide content extracted from ai-devops-learn/*/README.md and examples/ in slides/course-data/en/ai-devops-learn.json
- [x] T029 [US1] Generate all 8 English .pptx slide decks for ai-devops-learn via `node generate-slides.js --course ai-devops-learn --lang en` outputting to slides/en/ai-devops-learn/
- [x] T030 [US1] Generate all 8 English teaching scripts for ai-devops-learn to slides/en/ai-devops-learn/module-NN-{slug}-script.md
- [x] T031 [P] [US1] Create English course slide index in slides/en/ai-devops-learn/README.md

**Checkpoint**: All 50 English slide decks and 50 teaching scripts complete — US1 fully functional and testable

---

## Phase 4: User Story 2 — Vietnamese Slide Decks & Teaching Scripts (Priority: P2)

**Goal**: Complete Vietnamese .pptx slide decks and Markdown teaching scripts for all 6 courses (50 modules total), translated from English originals

**Independent Test**: An instructor can open any Vietnamese .pptx, see slide content fully in Vietnamese (technical terms in English), and read the Vietnamese teaching script to deliver a session — with same slide count and structure as English.

**Dependency**: US1 must be complete (English content serves as translation source)

### ai-evolution-learn (10 modules)

- [x] T032 [P] [US2] Create slides/course-data/vi/ai-evolution-learn.json by translating English content — all text in Vietnamese, code/technical terms in English, same slide count per module in slides/course-data/vi/ai-evolution-learn.json
- [x] T033 [US2] Generate all 10 Vietnamese .pptx slide decks for ai-evolution-learn via `node generate-slides.js --course ai-evolution-learn --lang vi` outputting to slides/vi/ai-evolution-learn/
- [x] T034 [US2] Generate all 10 Vietnamese teaching scripts for ai-evolution-learn to slides/vi/ai-evolution-learn/module-NN-{slug}-script.md
- [x] T035 [P] [US2] Create Vietnamese course slide index in slides/vi/ai-evolution-learn/README.md

### ai-testing-learn (8 modules)

- [x] T036 [P] [US2] Create slides/course-data/vi/ai-testing-learn.json by translating English content in slides/course-data/vi/ai-testing-learn.json
- [x] T037 [US2] Generate all 8 Vietnamese .pptx slide decks for ai-testing-learn via `node generate-slides.js --course ai-testing-learn --lang vi` outputting to slides/vi/ai-testing-learn/
- [x] T038 [US2] Generate all 8 Vietnamese teaching scripts for ai-testing-learn to slides/vi/ai-testing-learn/module-NN-{slug}-script.md
- [x] T039 [P] [US2] Create Vietnamese course slide index in slides/vi/ai-testing-learn/README.md

### ai-devtools-learn (8 modules)

- [x] T040 [P] [US2] Create slides/course-data/vi/ai-devtools-learn.json by translating English content in slides/course-data/vi/ai-devtools-learn.json
- [x] T041 [US2] Generate all 8 Vietnamese .pptx slide decks for ai-devtools-learn via `node generate-slides.js --course ai-devtools-learn --lang vi` outputting to slides/vi/ai-devtools-learn/
- [x] T042 [US2] Generate all 8 Vietnamese teaching scripts for ai-devtools-learn to slides/vi/ai-devtools-learn/module-NN-{slug}-script.md
- [x] T043 [P] [US2] Create Vietnamese course slide index in slides/vi/ai-devtools-learn/README.md

### ai-chatbot-learn (8 modules)

- [x] T044 [P] [US2] Create slides/course-data/vi/ai-chatbot-learn.json by translating English content in slides/course-data/vi/ai-chatbot-learn.json
- [x] T045 [US2] Generate all 8 Vietnamese .pptx slide decks for ai-chatbot-learn via `node generate-slides.js --course ai-chatbot-learn --lang vi` outputting to slides/vi/ai-chatbot-learn/
- [x] T046 [US2] Generate all 8 Vietnamese teaching scripts for ai-chatbot-learn to slides/vi/ai-chatbot-learn/module-NN-{slug}-script.md
- [x] T047 [P] [US2] Create Vietnamese course slide index in slides/vi/ai-chatbot-learn/README.md

### ai-automation-learn (8 modules)

- [x] T048 [P] [US2] Create slides/course-data/vi/ai-automation-learn.json by translating English content in slides/course-data/vi/ai-automation-learn.json
- [x] T049 [US2] Generate all 8 Vietnamese .pptx slide decks for ai-automation-learn via `node generate-slides.js --course ai-automation-learn --lang vi` outputting to slides/vi/ai-automation-learn/
- [x] T050 [US2] Generate all 8 Vietnamese teaching scripts for ai-automation-learn to slides/vi/ai-automation-learn/module-NN-{slug}-script.md
- [x] T051 [P] [US2] Create Vietnamese course slide index in slides/vi/ai-automation-learn/README.md

### ai-devops-learn (8 modules)

- [x] T052 [P] [US2] Create slides/course-data/vi/ai-devops-learn.json by translating English content in slides/course-data/vi/ai-devops-learn.json
- [x] T053 [US2] Generate all 8 Vietnamese .pptx slide decks for ai-devops-learn via `node generate-slides.js --course ai-devops-learn --lang vi` outputting to slides/vi/ai-devops-learn/
- [x] T054 [US2] Generate all 8 Vietnamese teaching scripts for ai-devops-learn to slides/vi/ai-devops-learn/module-NN-{slug}-script.md
- [x] T055 [P] [US2] Create Vietnamese course slide index in slides/vi/ai-devops-learn/README.md

**Checkpoint**: All 50 Vietnamese slide decks and 50 teaching scripts complete — US2 fully functional and testable

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Validation and cross-cutting quality checks (validates US3 consistent design + US4 folder structure)

- [x] T056 [P] Validate all 100 slide decks have 15–25 slides using python-pptx validation script from quickstart.md
- [x] T057 [P] Verify file naming conventions match contract (module-NN-{slug}.pptx, module-NN-{slug}-script.md) across all slides/en/ and slides/vi/ folders
- [x] T058 [P] Verify no .pptx or teaching script files exist inside any ai-*-learn/ course folder
- [x] T059 Verify Vietnamese decks match English slide counts per module for all 50 modules
- [x] T060 Open sample decks from 3+ different courses in PowerPoint/LibreOffice to confirm visual consistency (shared dark theme, per-course accent colors, no text-only slides), verify every slide has at least one visual element (FR-006/SC-003), and spot-check 2–3 modules end-to-end for content self-sufficiency — can an instructor deliver a session from slides + script alone without the course README (SC-004)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — can start immediately
- **Foundational (Phase 2)**: Depends on Setup (Phase 1) completion — BLOCKS all content tasks
- **US1 English (Phase 3)**: Depends on Foundational (Phase 2) completion
  - Pilot (ai-evolution-learn) runs first to validate generator
  - Remaining 5 courses proceed after pilot validation
- **US2 Vietnamese (Phase 4)**: Depends on US1 (Phase 3) completion — translations reference English originals
- **Polish (Phase 5)**: Depends on both US1 and US2 being complete

### User Story Dependencies

- **US1 (P1)**: Can start after Foundational (Phase 2) — No dependencies on US2
- **US2 (P2)**: Depends on US1 — English content serves as translation source
- **US3 (P1)**: Satisfied by Phase 2 (theme.js) — Validated in Phase 5 (T060)
- **US4 (P1)**: Satisfied by Phase 1 (directory setup) — Validated in Phase 5 (T058)

### Within Each Course (Sequential)

1. Create JSON content file (or translate from English for US2)
2. Run generator to produce .pptx files
3. Generate/write teaching scripts
4. Create course README index

### Parallel Opportunities

- Foundational task T005 (generate-slides.js) can start once T004 (theme.js) is complete; T006 (generate-scripts.js) depends on T004
- After pilot (T008–T011), all 5 remaining English courses can proceed in parallel
- All 6 Vietnamese courses can proceed in parallel within Phase 4
- All Polish tasks marked [P] (T056–T058) can run in parallel

---

## Parallel Example: US1 English (after pilot)

```bash
# After pilot (T008-T011) validates the generator, launch 5 courses in parallel:

# Course group 1: ai-testing-learn
Task T012: Create slides/course-data/en/ai-testing-learn.json
Task T013: Generate .pptx for ai-testing-learn
Task T014: Generate teaching scripts for ai-testing-learn
Task T015: Create README for ai-testing-learn

# Course group 2: ai-devtools-learn (parallel with group 1)
Task T016: Create slides/course-data/en/ai-devtools-learn.json
Task T017: Generate .pptx for ai-devtools-learn
Task T018: Generate teaching scripts for ai-devtools-learn
Task T019: Create README for ai-devtools-learn

# Course group 3: ai-chatbot-learn (parallel with groups 1-2)
Task T020: Create slides/course-data/en/ai-chatbot-learn.json
Task T021: Generate .pptx for ai-chatbot-learn
Task T022: Generate teaching scripts for ai-chatbot-learn
Task T023: Create README for ai-chatbot-learn

# Course group 4: ai-automation-learn (parallel with groups 1-3)
Task T024: Create slides/course-data/en/ai-automation-learn.json
Task T025: Generate .pptx for ai-automation-learn
Task T026: Generate teaching scripts for ai-automation-learn
Task T027: Create README for ai-automation-learn

# Course group 5: ai-devops-learn (parallel with groups 1-4)
Task T028: Create slides/course-data/en/ai-devops-learn.json
Task T029: Generate .pptx for ai-devops-learn
Task T030: Generate teaching scripts for ai-devops-learn
Task T031: Create README for ai-devops-learn
```

---

## Implementation Strategy

### MVP First (ai-evolution-learn English Only)

1. Complete Phase 1: Setup (T001–T003)
2. Complete Phase 2: Foundational (T004–T007)
3. Complete Phase 3 pilot: ai-evolution-learn English (T008–T011)
4. **STOP and VALIDATE**: Open 2–3 .pptx files, review teaching scripts, confirm quality
5. Proceed to remaining English courses

### Incremental Delivery

1. Setup + Foundational → Infrastructure ready
2. ai-evolution-learn English → **MVP!** (10 module decks + scripts)
3. Remaining 5 English courses → All English complete (US1 done)
4. All 6 Vietnamese courses → Bilingual complete (US2 done)
5. Polish → All validated and consistent

### Content Creation Strategy

For each JSON content file:
1. Parse the course's module READMEs for pain points, key concepts, learning objectives
2. Parse Python examples for code snippets (5–15 lines), docstrings, and demo commands
3. Map extracted content to slide types: pain point → comparison, concept → concept, code → code, demo → demo
4. Assemble 15–25 slides per module following the required order: title → agenda → content → summary
5. For Vietnamese: translate all explanatory text, keep code and technical terms (LLM, RAG, API, MCP, ReAct, etc.) in English

---

## Notes

- [P] tasks = different files, no dependencies on incomplete tasks
- [Story] label maps task to specific user story for traceability
- US3 (design consistency) and US4 (folder structure) are cross-cutting — satisfied by infrastructure, validated in Polish
- Each course's 4-task group (JSON → generate → scripts → README) is sequential within the course
- Across courses, groups are fully independent and parallelizable
- Commit after each course group completes for incremental progress
- The pilot (ai-evolution-learn) validates the entire pipeline before scaling to all courses
