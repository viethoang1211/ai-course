# Feature Specification: Applied AI Courses for Developers & QA

**Feature Branch**: `001-ai-applied-courses`  
**Created**: 2026-04-01  
**Status**: Draft  
**Input**: User description: "Sếp mình khá ấn tượng với bài giảng trong folder ai-evolution-learn và muốn mình có thêm các bài giảng khác về AI nữa (không đi sâu kiểu kiến trúc LLM hay train test ra sao mà tập trung vào ứng dụng, ví dụ các bạn dev, QA có thể học và áp dụng chứ không phải cho mỗi AI engineer). Bạn có thể generate thêm nhiều khóa học khác phù hợp không"

## Clarifications

### Session 2026-04-01

- Q: Which specific course topics should be created? → A: Practical set — AI-Powered Testing, AI for Code Review & DevTools, AI Chatbots & Assistants, AI for Data Processing & Automation, AI for DevOps & Monitoring
- Q: What language should course content be written in? → A: English (consistent with existing ai-evolution-learn)
- Q: Should new courses be independent or have prerequisite chains between them? → A: Independent — each course is standalone with no inter-course prerequisites
- Q: Should learners complete ai-evolution-learn before taking any new course? → A: Recommended but not required — each new course is self-contained
- Q: Should examples support running without an API key (mock/offline mode)? → A: Yes — include mock responses for key examples so learners can run without API keys

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Developer Learns to Build AI-Powered Features (Priority: P1)

A software developer (backend or full-stack) who has no AI/ML background wants to learn how to integrate AI capabilities into their existing applications. They pick a course that matches their interest (e.g., "AI-Powered Code Review" or "AI for Web Apps"), follow the modules in order, and run the hands-on code examples locally. By the end, they can confidently build AI-powered features in their production codebase.

**Why this priority**: Developers are the largest target audience and the primary value driver — enabling them to ship AI features is the core business goal.

**Independent Test**: Can be fully tested by a developer with no prior AI experience completing one full course (all modules + examples) and building a small AI-powered feature from scratch afterward.

**Acceptance Scenarios**:

1. **Given** a developer with Python experience but no AI background, **When** they clone a course repository, install dependencies, and follow Module 01, **Then** they can run all examples successfully and understand the core concept within 30 minutes.
2. **Given** a developer who has completed a course, **When** they attempt to build an AI-powered feature for their own project, **Then** they can apply at least 3 patterns learned from the course without referring back to the material.
3. **Given** a developer browsing the course catalog, **When** they read the course README, **Then** they can determine within 2 minutes whether the course is relevant to their role and skill level.

---

### User Story 2 - QA Engineer Learns AI-Assisted Testing (Priority: P2)

A QA engineer wants to learn how to use AI to improve their testing workflow — generating test cases, analyzing test results, automating exploratory testing, or validating AI feature outputs. They pick a QA-focused course, follow the modules, and apply what they learn to their daily QA work.

**Why this priority**: QA is explicitly mentioned as a target audience, and AI-assisted testing is a high-impact skill gap in most teams.

**Independent Test**: Can be fully tested by a QA engineer completing one full QA-focused course and integrating at least one AI-assisted technique into their existing test process.

**Acceptance Scenarios**:

1. **Given** a QA engineer with basic scripting knowledge, **When** they start a QA-focused AI course, **Then** all examples are understandable without requiring deep programming expertise.
2. **Given** a QA engineer who completes a course module on AI-generated test cases, **When** they apply the technique to a real project, **Then** they can generate meaningful test scenarios that complement their manual testing.

---

### User Story 3 - Team Lead Evaluates and Assigns Courses (Priority: P3)

A team lead or engineering manager wants to browse the available AI courses, understand what each one covers, and assign appropriate courses to team members based on their role (dev, QA, DevOps, etc.). They need a clear catalog with course descriptions, target audience, prerequisites, and time estimates.

**Why this priority**: Organizational adoption depends on managers being able to quickly match courses to team members.

**Independent Test**: Can be fully tested by a team lead reviewing the course catalog and correctly assigning courses to 3 different team members with different roles.

**Acceptance Scenarios**:

1. **Given** a team lead browsing the course catalog, **When** they view the list of available courses, **Then** each course clearly states its target audience, prerequisites, estimated completion time, and key learning outcomes.
2. **Given** a team lead with a dev and a QA on their team, **When** they review the catalog, **Then** they can identify at least one appropriate course for each role within 5 minutes.

---

### User Story 4 - Content Creator Generates New Courses Consistently (Priority: P4)

A content creator (internal or AI-assisted) needs to produce new courses that follow the same proven structure, quality, and methodology as the existing `ai-evolution-learn` course. They use the established patterns (pain-point-driven modules, hands-on examples, shared utilities, progressive complexity) to create new courses efficiently.

**Why this priority**: Scalable course creation ensures the catalog grows without quality degradation.

**Independent Test**: Can be fully tested by creating one new course from scratch following the established template and validating it matches the structure/quality of the existing course.

**Acceptance Scenarios**:

1. **Given** a content creator building a new course, **When** they follow the established course template, **Then** the resulting course has the same structure (README sections, example patterns, utilities) as `ai-evolution-learn`.
2. **Given** a newly created course, **When** a learner compares it with `ai-evolution-learn`, **Then** they find the same quality, navigation, and example patterns.

---

### Edge Cases

- What happens when a learner has no Python experience? Each course must clearly state prerequisites and suggest preparatory resources.
- What happens when a course's examples require external services (APIs, databases) that cost money? Courses must document cost implications upfront and prefer free-tier or mock alternatives.
- What happens when AI model APIs change or deprecate? Courses should use the shared LLM client utility pattern so model changes only need one update.
- What happens when two courses have overlapping content? The course catalog must make dependencies and relationships between courses explicit.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Each new course MUST follow the same structural pattern as `ai-evolution-learn`: numbered module folders, README.md per module, `examples/` directory with runnable scripts, and a shared `utils/` directory.
- **FR-002**: Each course MUST include a root README.md with: course overview, module table with pain points and key concepts, prerequisites, setup instructions, and recommended learning paths.
- **FR-003**: Each module README MUST include: Learning Objectives, Pain Point, narrative explanation with diagrams, hands-on example links, and Key Takeaways.
- **FR-004**: Each code example MUST be a self-contained, runnable script (100–200 lines) with a descriptive docstring header, clear comments, and use of the shared LLM client utility.
- **FR-005**: Each course MUST have a `requirements.txt` with minimal dependencies — no heavy frameworks unless essential to the course topic.
- **FR-006**: The course catalog MUST provide the following 5 new applied AI courses:
  1. **ai-testing-learn** — AI-Powered Testing: AI-assisted test case generation, exploratory testing, test result analysis, regression detection. Target: QA engineers, SDETs.
  2. **ai-devtools-learn** — AI for Code Review & DevTools: AI-powered code review, refactoring suggestions, documentation generation, PR analysis. Target: developers.
  3. **ai-chatbot-learn** — AI Chatbots & Assistants: Building conversational AI, intent handling, multi-turn dialogs, guardrails, deployment patterns. Target: full-stack developers.
  4. **ai-automation-learn** — AI for Data Processing & Automation: Document parsing, data extraction, workflow automation, ETL with AI, structured output from unstructured data. Target: developers, data analysts.
  5. **ai-devops-learn** — AI for DevOps & Monitoring: Log analysis, anomaly detection, incident summarization, AI-assisted troubleshooting, alert triage. Target: DevOps engineers, SREs.
- **FR-007**: Each course MUST clearly state its target audience (developer, QA, DevOps, product manager, etc.) and prerequisites.
- **FR-008**: Each course MUST include 6–10 progressive modules that follow the pain-point-driven methodology (problem → solution → limitation → next problem).
- **FR-009**: All code examples MUST support both OpenAI and Azure OpenAI backends via environment variables (using the shared client pattern).
- **FR-009a**: Each course MUST include a mock/offline mode for key examples (at least 1 per module) that runs with pre-cached responses when no API key is configured, so learners can explore the course without incurring API costs.
- **FR-010**: Each course MUST include estimated completion time for the full course and per module.
- **FR-011**: Courses MUST focus on practical application — no deep dives into model architecture, training procedures, or ML theory.
- **FR-011a**: Each course MUST be standalone — no inter-course prerequisites. Completing `ai-evolution-learn` first is recommended but not required.
- **FR-011b**: All course content MUST be written in English, consistent with the existing `ai-evolution-learn` course.
- **FR-012**: The course catalog MUST include a mapping of courses to roles, showing which courses are recommended for each audience type.

### Key Entities

- **Course**: A self-contained learning unit with a distinct topic, target audience, and 6–10 modules. Identified by a short name (e.g., `ai-testing-learn`). Contains metadata: title, description, target audience, prerequisites, estimated time, module list.
- **Module**: A single lesson within a course covering one concept. Contains: README with narrative content, 2–3 runnable code examples, and connects to adjacent modules via the pain-point chain.
- **Code Example**: A standalone Python script demonstrating a concept. Attributes: title, description, pain point solved, dependencies, approximate line count (100–200 lines).
- **Course Catalog**: A top-level index of all available courses with metadata for browsing, filtering by role, and understanding prerequisites/dependencies.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: At least 5 new applied AI courses are available in the catalog, each with 6–10 modules and 2–3 examples per module.
- **SC-002**: A developer with no AI background can complete any course end-to-end within 8 hours of self-paced learning.
- **SC-003**: 90% of code examples run successfully on first attempt after following the setup instructions.
- **SC-004**: Each course has a clearly identified target audience, and a team lead can match a course to a team member's role within 5 minutes.
- **SC-005**: All courses use 3 or fewer external dependencies (excluding the standard library and shared utilities).
- **SC-006**: Course content is 100% application-focused — no modules require understanding of model internals, training, or ML mathematics.
- **SC-007**: Every course module follows the consistent structural pattern, verified by matching the template checklist.

## Assumptions

- Target learners have basic Python proficiency (can write functions, install packages, use the command line) but no AI/ML background.
- The existing `ai-evolution-learn` course structure and methodology is the gold standard — all new courses replicate its patterns.
- Courses are self-paced and text-based (README + code examples); video content is out of scope.
- All courses use the same shared `utils/llm_client.py` pattern for LLM access, supporting OpenAI and Azure OpenAI.
- PowerPoint slide generation (via `generate_pptx.js`) is a nice-to-have but not required for initial course delivery.
- Course topics are selected based on practical value for developers and QA — not academic novelty.
- Free-tier API access or mock data is preferred to minimize cost for learners.
- The repository structure supports multiple course folders at the same level as `ai-evolution-learn/` (e.g., `ai-testing-learn/`, `ai-devtools-learn/`).
- Each new course is independent and self-contained — learners do not need to complete any other course first (though `ai-evolution-learn` is recommended for foundational context).
- All courses are written in English.
- Mock/offline mode uses pre-cached JSON responses stored alongside examples to enable no-cost exploration.
