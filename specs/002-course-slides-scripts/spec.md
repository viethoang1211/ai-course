# Feature Specification: Course Slides & Teaching Scripts

**Feature Branch**: `002-course-slides-scripts`  
**Created**: 2026-04-01  
**Status**: Draft  
**Input**: User description: "ồ mình cần thêm slide powerpoint cũng như script để dạy các course này bằng tiếng anh lẫn tiếng việt nữa ( hãy để vào 2 folder riêng, đừng để chung vào các folder course)"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - English Slide Decks & Teaching Scripts (Priority: P1)

As a course instructor, I want a complete set of English PowerPoint slides and teaching scripts for all 6 courses so I can deliver the training in English without creating materials from scratch.

**Why this priority**: English is the primary technical language; the existing course content (READMEs, code examples) is already in English, making English slides the natural first deliverable.

**Independent Test**: An instructor can open any English .pptx file, see well-structured slides covering all key concepts for that module, and read the accompanying teaching script to know exactly what to say on each slide — without needing to reference the course README.

**Acceptance Scenarios**:

1. **Given** the `slides/en/` folder exists, **When** an instructor opens `ai-evolution-learn/module-01-foundation-llms.pptx`, **Then** they see a visually polished slide deck covering Module 01 concepts with speaker notes or an accompanying script file.
2. **Given** a teaching script exists for Module 01, **When** the instructor reads it, **Then** each slide has a corresponding script paragraph with talking points, timing cues, and references to code examples.
3. **Given** all 6 courses have English slides, **When** a team lead checks the `slides/en/` folder, **Then** there is one .pptx file per module for each course (total: 50 slide decks for 10+8×5 modules).

---

### User Story 2 - Vietnamese Slide Decks & Teaching Scripts (Priority: P2)

As a course instructor who teaches Vietnamese teams, I want the same slide decks and teaching scripts translated into Vietnamese so I can deliver training in the local language.

**Why this priority**: Vietnamese is the target audience's native language. Having translated materials removes the language barrier for non-English-fluent learners. Depends on US1 (English originals) as the translation source.

**Independent Test**: An instructor can open any Vietnamese .pptx file and see slide content fully in Vietnamese, with a Vietnamese teaching script that mirrors the English version's structure.

**Acceptance Scenarios**:

1. **Given** the `slides/vi/` folder exists, **When** an instructor opens the Vietnamese version of any module, **Then** all slide text (titles, bullet points, callouts) is in Vietnamese.
2. **Given** a Vietnamese teaching script exists, **When** the instructor reads it, **Then** the script is in natural Vietnamese with technical terms preserved in English where appropriate (e.g., "LLM", "RAG", "API").
3. **Given** both English and Vietnamese versions exist for a module, **When** comparing them, **Then** they have the same slide count, same structure, and same code examples (code stays in English; explanatory text is translated).

---

### User Story 3 - Consistent Slide Design Across Courses (Priority: P1)

As a training program manager, I want all slide decks to follow a consistent visual design so the course collection looks professional and cohesive.

**Why this priority**: Visual consistency is essential for a professional training program. Inconsistent designs undermine credibility. This applies to both US1 and US2.

**Independent Test**: A reviewer can open slide decks from different courses and immediately recognize them as part of the same training program through consistent color palette, typography, layout patterns, and branding.

**Acceptance Scenarios**:

1. **Given** slide decks from different courses, **When** comparing their design, **Then** they share the same color palette, font choices, and layout conventions.
2. **Given** a slide deck for any module, **When** reviewing the slides, **Then** each slide has at least one visual element (diagram, code snippet, icon-based layout, or data callout) — no text-only slides.
3. **Given** every course's slide collection, **When** reviewing the first slide of each deck, **Then** it includes the course name, module number/title, and a consistent branding element.

---

### User Story 4 - Organized Folder Structure (Priority: P1)

As a repository maintainer, I want slides and scripts stored in dedicated top-level folders (separate from course code) so the codebase stays clean and materials are easy to find.

**Why this priority**: The user explicitly requested separate folders. This is a structural constraint, not optional.

**Independent Test**: A developer can navigate the repo and find all slides under `slides/en/` and `slides/vi/` without touching any `ai-*-learn/` course folders.

**Acceptance Scenarios**:

1. **Given** the repository root, **When** listing directories, **Then** a `slides/` folder exists with `en/` and `vi/` subfolders.
2. **Given** the `slides/en/` folder, **When** listing contents, **Then** there is one subfolder per course (matching course directory names) containing .pptx files and script files.
3. **Given** any `ai-*-learn/` course folder, **When** listing its contents, **Then** no .pptx or teaching script files are present inside it.

---

### Edge Cases

- What happens when a course module has no clear visual diagrams? → Use code snippet screenshots or Mermaid-generated diagrams as visual elements.
- How are code examples shown on slides? → Code stays in English in both language versions; only explanatory text and titles are translated.
- What if a module has 10+ concepts to cover? → Split into logical sections within one deck; aim for 15–25 slides per module deck.
- How are technical terms handled in Vietnamese? → Keep standard English technical terms (LLM, RAG, API, MCP, ReAct, etc.) untranslated; translate surrounding explanatory text.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST create a `slides/` top-level directory with `en/` and `vi/` subdirectories, separate from course code folders.
- **FR-002**: Each course MUST have a subfolder under `slides/en/` and `slides/vi/` named after the course (e.g., `slides/en/ai-evolution-learn/`).
- **FR-003**: Each module MUST have one PowerPoint (.pptx) file named with module number and title (e.g., `module-01-foundation-llms.pptx`).
- **FR-004**: Each module MUST have one teaching script file (Markdown .md) with the same naming convention (e.g., `module-01-foundation-llms-script.md`).
- **FR-005**: Every slide deck MUST contain 15–25 slides in a minimal presentation-aid style — sparse text (headlines + short bullets), large visuals, with detailed content reserved for the teaching script rather than the slides themselves.
- **FR-006**: Every slide MUST include at least one visual element (diagram, code snippet, icon-based layout, or data callout) — no text-only slides.
- **FR-007**: All slide decks MUST use a dark tech theme (dark navy/charcoal backgrounds, light text, vibrant accents) optimized for virtual delivery (screen sharing). Each course has a unique accent color within the shared dark theme to differentiate courses while maintaining cohesion.
- **FR-008**: Teaching scripts MUST include per-slide talking points, approximate timing (total ~45–60 minutes per module), references to runnable code examples, and live demo setup/transition instructions (instructors are expected to run code examples live during sessions).
- **FR-009**: Vietnamese slides MUST translate all explanatory text while preserving English for code, technical terms, and variable/function names.
- **FR-010**: Each slide deck MUST include a title slide (course name, module title, module number), an agenda/overview slide, content slides, and a summary/next-steps slide.
- **FR-011**: Teaching scripts MUST include an opening hook tied to the module's pain point, live demo transition cues with environment setup reminders (e.g., "switch to terminal, cd to examples/"), expected demo output highlights, and a closing that previews the next module's pain point.
- **FR-012**: Each course subfolder MUST include a `README.md` index listing all module decks with links and brief descriptions.

### Key Entities

- **Slide Deck**: A .pptx file for one module of one course. Key attributes: course name, module number, language (en/vi), slide count, visual theme.
- **Teaching Script**: A Markdown file accompanying a slide deck. Key attributes: per-slide talking points, timing cues, demo transitions, pain-point narrative.
- **Course Slide Collection**: All slide decks and scripts for one course in one language. Contains 8–10 module decks plus an index README.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All 6 courses have complete English slide decks and teaching scripts — one per module (50 decks total: 10 for ai-evolution-learn + 8×5 for the others).
- **SC-002**: All 6 courses have complete Vietnamese slide decks and teaching scripts — matching the English set (50 decks total).
- **SC-003**: Every slide deck contains 15–25 slides, with zero text-only slides.
- **SC-004**: An instructor can deliver a 45–60 minute module session using only the slide deck and teaching script, without needing to reference the course README.
- **SC-005**: A reviewer comparing any two course slide decks confirms they share the same visual design system (colors, fonts, layouts).
- **SC-006**: No .pptx or script files exist inside any `ai-*-learn/` course folder — all materials reside under `slides/`.
- **SC-007**: Vietnamese decks have the same slide count and structure as their English counterparts, with all explanatory text translated and technical terms preserved in English.

## Clarifications

### Session 2026-04-01

- Q: What visual design direction for slides? → A: Dark tech theme (dark navy/charcoal backgrounds, light text, vibrant accents)
- Q: What slide content density — dense reference or minimal presentation aid? → A: Minimal presentation aid (sparse text, big visuals; instructor talks from script)
- Q: Are instructors expected to do live code demos during sessions? → A: Yes, scripts include environment setup and live demo transition cues
- Q: Target delivery format — in-person, virtual, or both? → A: Virtual-first (optimized for screen sharing; larger fonts, high contrast)
- Q: Should each course have a unique visual accent or be completely uniform? → A: Each course gets a unique accent color within the shared dark theme

## Assumptions

- The existing 6 courses (ai-evolution-learn with 10 modules, plus 5 courses with 8 modules each) are the complete set to create slides for — 50 modules total.
- Slide generation will use PptxGenJS (Node.js) as available via the pptx skill tooling.
- Teaching scripts are Markdown files (not embedded in .pptx speaker notes) for easier version control and editing.
- Code examples on slides remain in English for both language versions — only titles, explanations, and narrative text are translated.
- Dark tech visual theme with per-course accent colors applied across all courses for brand consistency.
- Slides optimized for virtual delivery (screen sharing): minimum 24pt body text, high-contrast dark backgrounds, code snippets with syntax-highlighting-style colors.
- Instructors will run code examples live — teaching scripts include setup instructions, terminal commands, and expected output.
- Mermaid diagrams from the existing `diagrams/` folder in ai-evolution-learn can be reused or adapted for slides.
- The Vietnamese translation maintains natural Vietnamese prose with technical terms (LLM, RAG, API, MCP, ReAct, Kubernetes, etc.) kept in English as is standard practice for Vietnamese technical content.
