# Tasks: Applied AI Courses for Developers & QA

**Input**: Design documents from `/specs/001-ai-applied-courses/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/course-template.md, quickstart.md

**Tests**: Not requested — no automated test tasks included. Examples are self-validating via output.

**Organization**: Tasks are grouped by user story. US2 (ai-testing-learn) comes before US1 courses because it validates the template for all subsequent courses. US1 is split into 4 sub-phases (one per developer-targeted course). US3 (catalog) depends on all courses existing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create shared utilities and base files that all courses depend on

- [X] T001 Create mock response utility in ai-testing-learn/utils/mock_responses.py per research.md mock pattern (file-based JSON fallback when no API key configured)
- [X] T002 [P] Copy ai-evolution-learn/utils/__init__.py to ai-testing-learn/utils/__init__.py
- [X] T003 [P] Copy ai-evolution-learn/utils/llm_client.py to ai-testing-learn/utils/llm_client.py
- [X] T004 [P] Copy ai-evolution-learn/.gitignore to ai-testing-learn/.gitignore
- [X] T005 Create ai-testing-learn/requirements.txt with openai>=1.12.0

**Checkpoint**: Shared utilities ready — course implementation can begin

---

## Phase 2: Foundational (Scaffold All Course Directories)

**Purpose**: Create the directory structure for all 5 courses so parallel work is possible

**⚠️ CRITICAL**: Must complete before any module content tasks

- [X] T006 [P] Scaffold ai-testing-learn module directories: 01-ai-basics-for-testers through 08-ai-testing-pipeline with examples/mock_data/ subdirectories
- [X] T007 [P] Scaffold ai-devtools-learn with utils/ (copy from ai-testing-learn/utils/), .gitignore, requirements.txt, and module directories 01-ai-basics-for-developers through 08-dev-workflow-integration with examples/mock_data/ subdirectories
- [X] T008 [P] Scaffold ai-chatbot-learn with utils/ (copy from ai-testing-learn/utils/), .gitignore, requirements.txt, and module directories 01-your-first-chatbot through 08-production-patterns with examples/mock_data/ subdirectories
- [X] T009 [P] Scaffold ai-automation-learn with utils/ (copy from ai-testing-learn/utils/), .gitignore, requirements.txt, and module directories 01-ai-basics-for-automation through 08-automation-pipeline with examples/mock_data/ subdirectories
- [X] T010 [P] Scaffold ai-devops-learn with utils/ (copy from ai-testing-learn/utils/), .gitignore, requirements.txt, and module directories 01-ai-basics-for-devops through 08-ai-ops-pipeline with examples/mock_data/ subdirectories

**Checkpoint**: All 5 course directories scaffolded — module content tasks can proceed in parallel

---

## Phase 3: User Story 2 — ai-testing-learn (Priority: P2) 🎯 MVP

**Goal**: Complete AI-Powered Testing course for QA engineers. This is built first to validate the template pattern for all subsequent courses.

**Independent Test**: A QA engineer with basic scripting knowledge can clone, install, and run all 8 modules end-to-end, understanding each concept within 30 min per module.

### Module 01: AI Basics for Testers

- [X] T011 [US2] Write module README in ai-testing-learn/01-ai-basics-for-testers/README.md with Learning Objectives, Pain Point ("I hear about AI but don't know how to use it in QA"), narrative content with ASCII diagrams, Limitations, and Key Takeaways per contracts/course-template.md
- [X] T012 [P] [US2] Write example script ai-testing-learn/01-ai-basics-for-testers/examples/01_first_ai_call.py (100-150 lines) demonstrating a basic LLM call in a QA context with mock data support
- [X] T013 [P] [US2] Write example script ai-testing-learn/01-ai-basics-for-testers/examples/02_ai_as_testing_assistant.py (100-150 lines) showing AI as a QA assistant with mock data support
- [X] T014 [US2] Create mock data files in ai-testing-learn/01-ai-basics-for-testers/examples/mock_data/ for both examples (01_first_ai_call_response.json, 02_ai_as_testing_assistant_response.json)

### Module 02: AI-Generated Test Cases

- [X] T015 [US2] Write module README in ai-testing-learn/02-ai-generated-test-cases/README.md with Pain Point ("Writing test cases manually is slow and misses edge cases")
- [X] T016 [P] [US2] Write example script ai-testing-learn/02-ai-generated-test-cases/examples/01_generate_test_cases.py (150-200 lines) generating test cases from a feature description
- [X] T017 [P] [US2] Write example script ai-testing-learn/02-ai-generated-test-cases/examples/02_test_case_from_spec.py (150-200 lines) generating test cases from a spec document
- [X] T018 [US2] Create mock data files in ai-testing-learn/02-ai-generated-test-cases/examples/mock_data/ for both examples

### Module 03: Exploratory Testing with AI

- [X] T019 [US2] Write module README in ai-testing-learn/03-exploratory-testing-with-ai/README.md with Pain Point ("Exploratory testing depends on tester experience and intuition")
- [X] T020 [P] [US2] Write example script ai-testing-learn/03-exploratory-testing-with-ai/examples/01_explore_ui_flows.py (150-200 lines)
- [X] T021 [P] [US2] Write example script ai-testing-learn/03-exploratory-testing-with-ai/examples/02_ai_test_oracle.py (150-200 lines)
- [X] T022 [US2] Create mock data files in ai-testing-learn/03-exploratory-testing-with-ai/examples/mock_data/ for both examples

### Module 04: Test Data Generation

- [X] T023 [US2] Write module README in ai-testing-learn/04-test-data-generation/README.md with Pain Point ("Creating realistic test data is tedious and error-prone")
- [X] T024 [P] [US2] Write example script ai-testing-learn/04-test-data-generation/examples/01_generate_test_data.py (150-200 lines)
- [X] T025 [P] [US2] Write example script ai-testing-learn/04-test-data-generation/examples/02_edge_case_data.py (150-200 lines)
- [X] T026 [US2] Create mock data files in ai-testing-learn/04-test-data-generation/examples/mock_data/ for both examples

### Module 05: Bug Report Analysis

- [X] T027 [US2] Write module README in ai-testing-learn/05-bug-report-analysis/README.md with Pain Point ("Triaging and deduplicating bug reports wastes QA time")
- [X] T028 [P] [US2] Write example script ai-testing-learn/05-bug-report-analysis/examples/01_classify_bugs.py (150-200 lines)
- [X] T029 [P] [US2] Write example script ai-testing-learn/05-bug-report-analysis/examples/02_deduplicate_reports.py (150-200 lines)
- [X] T030 [US2] Create mock data files in ai-testing-learn/05-bug-report-analysis/examples/mock_data/ for both examples

### Module 06: Test Result Analysis

- [X] T031 [US2] Write module README in ai-testing-learn/06-test-result-analysis/README.md with Pain Point ("Parsing test results and finding patterns is manual work")
- [X] T032 [P] [US2] Write example script ai-testing-learn/06-test-result-analysis/examples/01_analyze_test_results.py (150-200 lines)
- [X] T033 [P] [US2] Write example script ai-testing-learn/06-test-result-analysis/examples/02_flaky_test_detection.py (150-200 lines)
- [X] T034 [US2] Create mock data files in ai-testing-learn/06-test-result-analysis/examples/mock_data/ for both examples

### Module 07: Regression Detection

- [X] T035 [US2] Write module README in ai-testing-learn/07-regression-detection/README.md with Pain Point ("Finding what broke and why requires deep investigation")
- [X] T036 [P] [US2] Write example script ai-testing-learn/07-regression-detection/examples/01_change_impact_analysis.py (150-200 lines)
- [X] T037 [P] [US2] Write example script ai-testing-learn/07-regression-detection/examples/02_regression_root_cause.py (150-200 lines)
- [X] T038 [US2] Create mock data files in ai-testing-learn/07-regression-detection/examples/mock_data/ for both examples

### Module 08: AI Testing Pipeline

- [X] T039 [US2] Write module README in ai-testing-learn/08-ai-testing-pipeline/README.md with Pain Point ("Individual AI testing tools don't work together")
- [X] T040 [P] [US2] Write example script ai-testing-learn/08-ai-testing-pipeline/examples/01_testing_pipeline.py (150-200 lines) composing all previous modules into a pipeline
- [X] T041 [P] [US2] Write example script ai-testing-learn/08-ai-testing-pipeline/examples/02_continuous_ai_testing.py (150-200 lines) showing continuous integration of AI testing
- [X] T042 [US2] Create mock data files in ai-testing-learn/08-ai-testing-pipeline/examples/mock_data/ for both examples

### Course README

- [X] T043 [US2] Write course README in ai-testing-learn/README.md with course overview, module table, target audience, prerequisites, estimated time (6-8h), setup instructions, mock/offline mode docs, and learning paths per contracts/course-template.md

**Checkpoint**: ai-testing-learn complete and independently usable by QA engineers. Template pattern validated for remaining courses.

---

## Phase 4: User Story 1a — ai-devtools-learn (Priority: P1)

**Goal**: Complete AI for Code Review & DevTools course for developers.

**Independent Test**: A developer with Python/git experience can complete all 8 modules and apply at least 3 AI-powered dev patterns to their workflow.

### Module 01: AI Basics for Developers

- [X] T044 [US1] Write module README in ai-devtools-learn/01-ai-basics-for-developers/README.md with Pain Point ("I want to use AI in my dev workflow but don't know where to start")
- [X] T045 [P] [US1] Write example script ai-devtools-learn/01-ai-basics-for-developers/examples/01_first_ai_call.py (100-150 lines)
- [X] T046 [P] [US1] Write example script ai-devtools-learn/01-ai-basics-for-developers/examples/02_ai_as_dev_assistant.py (100-150 lines)
- [X] T047 [US1] Create mock data files in ai-devtools-learn/01-ai-basics-for-developers/examples/mock_data/

### Module 02: AI Code Review

- [X] T048 [US1] Write module README in ai-devtools-learn/02-ai-code-review/README.md with Pain Point ("Code review is time-consuming and inconsistent")
- [X] T049 [P] [US1] Write example script ai-devtools-learn/02-ai-code-review/examples/01_basic_code_review.py (150-200 lines)
- [X] T050 [P] [US1] Write example script ai-devtools-learn/02-ai-code-review/examples/02_review_with_context.py (150-200 lines)
- [X] T051 [US1] Create mock data files in ai-devtools-learn/02-ai-code-review/examples/mock_data/

### Module 03: Refactoring Suggestions

- [X] T052 [US1] Write module README in ai-devtools-learn/03-refactoring-suggestions/README.md with Pain Point ("Identifying refactoring opportunities requires deep expertise")
- [X] T053 [P] [US1] Write example script ai-devtools-learn/03-refactoring-suggestions/examples/01_detect_code_smells.py (150-200 lines)
- [X] T054 [P] [US1] Write example script ai-devtools-learn/03-refactoring-suggestions/examples/02_suggest_refactoring.py (150-200 lines)
- [X] T055 [US1] Create mock data files in ai-devtools-learn/03-refactoring-suggestions/examples/mock_data/

### Module 04: Documentation Generation

- [X] T056 [US1] Write module README in ai-devtools-learn/04-documentation-generation/README.md with Pain Point ("Writing and maintaining docs is tedious and always outdated")
- [X] T057 [P] [US1] Write example script ai-devtools-learn/04-documentation-generation/examples/01_generate_docstrings.py (150-200 lines)
- [X] T058 [P] [US1] Write example script ai-devtools-learn/04-documentation-generation/examples/02_readme_generator.py (150-200 lines)
- [X] T059 [P] [US1] Write example script ai-devtools-learn/04-documentation-generation/examples/03_changelog_from_commits.py (150-200 lines)
- [X] T060 [US1] Create mock data files in ai-devtools-learn/04-documentation-generation/examples/mock_data/

### Module 05: PR Analysis & Summarization

- [X] T061 [US1] Write module README in ai-devtools-learn/05-pr-analysis/README.md with Pain Point ("Large PRs are hard to review and understand")
- [X] T062 [P] [US1] Write example script ai-devtools-learn/05-pr-analysis/examples/01_pr_summary.py (150-200 lines)
- [X] T063 [P] [US1] Write example script ai-devtools-learn/05-pr-analysis/examples/02_pr_risk_analysis.py (150-200 lines)
- [X] T064 [US1] Create mock data files in ai-devtools-learn/05-pr-analysis/examples/mock_data/

### Module 06: Code Explanation & Onboarding

- [X] T065 [US1] Write module README in ai-devtools-learn/06-code-explanation/README.md with Pain Point ("Understanding unfamiliar codebases takes too long")
- [X] T066 [P] [US1] Write example script ai-devtools-learn/06-code-explanation/examples/01_explain_code.py (150-200 lines)
- [X] T067 [P] [US1] Write example script ai-devtools-learn/06-code-explanation/examples/02_codebase_navigator.py (150-200 lines)
- [X] T068 [US1] Create mock data files in ai-devtools-learn/06-code-explanation/examples/mock_data/

### Module 07: AI-Assisted Debugging

- [X] T069 [US1] Write module README in ai-devtools-learn/07-ai-assisted-debugging/README.md with Pain Point ("Debugging is trial-and-error when stack traces are cryptic")
- [X] T070 [P] [US1] Write example script ai-devtools-learn/07-ai-assisted-debugging/examples/01_error_analysis.py (150-200 lines)
- [X] T071 [P] [US1] Write example script ai-devtools-learn/07-ai-assisted-debugging/examples/02_fix_suggestions.py (150-200 lines)
- [X] T072 [US1] Create mock data files in ai-devtools-learn/07-ai-assisted-debugging/examples/mock_data/

### Module 08: Dev Workflow Integration

- [X] T073 [US1] Write module README in ai-devtools-learn/08-dev-workflow-integration/README.md with Pain Point ("Individual AI dev tools don't compose into a smooth workflow")
- [X] T074 [P] [US1] Write example script ai-devtools-learn/08-dev-workflow-integration/examples/01_review_pipeline.py (150-200 lines)
- [X] T075 [P] [US1] Write example script ai-devtools-learn/08-dev-workflow-integration/examples/02_ai_dev_assistant.py (150-200 lines)
- [X] T076 [US1] Create mock data files in ai-devtools-learn/08-dev-workflow-integration/examples/mock_data/

### Course README

- [X] T077 [US1] Write course README in ai-devtools-learn/README.md with course overview, module table, target audience (developers), prerequisites (Python, git), estimated time (6-8h), setup instructions, mock/offline docs, and learning paths

**Checkpoint**: ai-devtools-learn complete. Developers can use AI for code review, refactoring, docs, PR analysis, debugging.

---

## Phase 5: User Story 1b — ai-chatbot-learn (Priority: P1)

**Goal**: Complete AI Chatbots & Assistants course for full-stack developers.

**Independent Test**: A developer can build a multi-turn chatbot with guardrails, tool usage, and evaluation by completing this course.

### Module 01: Your First Chatbot

- [X] T078 [US1] Write module README in ai-chatbot-learn/01-your-first-chatbot/README.md with Pain Point ("I want to build a chatbot but don't know the basics")
- [X] T079 [P] [US1] Write example script ai-chatbot-learn/01-your-first-chatbot/examples/01_simple_chatbot.py (100-150 lines)
- [X] T080 [P] [US1] Write example script ai-chatbot-learn/01-your-first-chatbot/examples/02_chatbot_with_personality.py (100-150 lines)
- [X] T081 [US1] Create mock data files in ai-chatbot-learn/01-your-first-chatbot/examples/mock_data/

### Module 02: Multi-Turn Conversations

- [X] T082 [US1] Write module README in ai-chatbot-learn/02-multi-turn-conversations/README.md with Pain Point ("Single-turn Q&A loses context between messages")
- [X] T083 [P] [US1] Write example script ai-chatbot-learn/02-multi-turn-conversations/examples/01_conversation_history.py (150-200 lines)
- [X] T084 [P] [US1] Write example script ai-chatbot-learn/02-multi-turn-conversations/examples/02_context_window_management.py (150-200 lines)
- [X] T085 [US1] Create mock data files in ai-chatbot-learn/02-multi-turn-conversations/examples/mock_data/

### Module 03: Intent & Entity Recognition

- [X] T086 [US1] Write module README in ai-chatbot-learn/03-intent-entity-recognition/README.md with Pain Point ("Chatbot can't understand what the user actually wants")
- [X] T087 [P] [US1] Write example script ai-chatbot-learn/03-intent-entity-recognition/examples/01_intent_detection.py (150-200 lines)
- [X] T088 [P] [US1] Write example script ai-chatbot-learn/03-intent-entity-recognition/examples/02_entity_extraction.py (150-200 lines)
- [X] T089 [P] [US1] Write example script ai-chatbot-learn/03-intent-entity-recognition/examples/03_slot_filling.py (150-200 lines)
- [X] T090 [US1] Create mock data files in ai-chatbot-learn/03-intent-entity-recognition/examples/mock_data/

### Module 04: Knowledge-Grounded Responses

- [X] T091 [US1] Write module README in ai-chatbot-learn/04-knowledge-grounded-responses/README.md with Pain Point ("Chatbot hallucinates or gives outdated information")
- [X] T092 [P] [US1] Write example script ai-chatbot-learn/04-knowledge-grounded-responses/examples/01_simple_knowledge_base.py (150-200 lines)
- [X] T093 [P] [US1] Write example script ai-chatbot-learn/04-knowledge-grounded-responses/examples/02_rag_chatbot.py (150-200 lines)
- [X] T094 [US1] Create mock data files in ai-chatbot-learn/04-knowledge-grounded-responses/examples/mock_data/

### Module 05: Guardrails & Safety

- [X] T095 [US1] Write module README in ai-chatbot-learn/05-guardrails-and-safety/README.md with Pain Point ("Chatbot can be manipulated or give harmful responses")
- [X] T096 [P] [US1] Write example script ai-chatbot-learn/05-guardrails-and-safety/examples/01_input_validation.py (150-200 lines)
- [X] T097 [P] [US1] Write example script ai-chatbot-learn/05-guardrails-and-safety/examples/02_output_guardrails.py (150-200 lines)
- [X] T098 [P] [US1] Write example script ai-chatbot-learn/05-guardrails-and-safety/examples/03_topic_boundaries.py (150-200 lines)
- [X] T099 [US1] Create mock data files in ai-chatbot-learn/05-guardrails-and-safety/examples/mock_data/

### Module 06: Tool-Using Assistants

- [X] T100 [US1] Write module README in ai-chatbot-learn/06-tool-using-assistants/README.md with Pain Point ("Chatbot can only talk — can't take actions")
- [X] T101 [P] [US1] Write example script ai-chatbot-learn/06-tool-using-assistants/examples/01_assistant_with_tools.py (150-200 lines)
- [X] T102 [P] [US1] Write example script ai-chatbot-learn/06-tool-using-assistants/examples/02_multi_tool_assistant.py (150-200 lines)
- [X] T103 [US1] Create mock data files in ai-chatbot-learn/06-tool-using-assistants/examples/mock_data/

### Module 07: Evaluation & Improvement

- [X] T104 [US1] Write module README in ai-chatbot-learn/07-evaluation-and-improvement/README.md with Pain Point ("Don't know if chatbot is good or how to improve it")
- [X] T105 [P] [US1] Write example script ai-chatbot-learn/07-evaluation-and-improvement/examples/01_conversation_scoring.py (150-200 lines)
- [X] T106 [P] [US1] Write example script ai-chatbot-learn/07-evaluation-and-improvement/examples/02_ab_testing_prompts.py (150-200 lines)
- [X] T107 [US1] Create mock data files in ai-chatbot-learn/07-evaluation-and-improvement/examples/mock_data/

### Module 08: Production Patterns

- [X] T108 [US1] Write module README in ai-chatbot-learn/08-production-patterns/README.md with Pain Point ("Prototype works but won't scale to production")
- [X] T109 [P] [US1] Write example script ai-chatbot-learn/08-production-patterns/examples/01_structured_architecture.py (150-200 lines)
- [X] T110 [P] [US1] Write example script ai-chatbot-learn/08-production-patterns/examples/02_full_assistant.py (150-200 lines)
- [X] T111 [US1] Create mock data files in ai-chatbot-learn/08-production-patterns/examples/mock_data/

### Course README

- [X] T112 [US1] Write course README in ai-chatbot-learn/README.md with course overview, module table, target audience (full-stack devs), prerequisites (Python, APIs), estimated time (7-9h), setup instructions, mock/offline docs, and learning paths

**Checkpoint**: ai-chatbot-learn complete. Developers can build production-ready chatbots with guardrails.

---

## Phase 6: User Story 1c — ai-automation-learn (Priority: P1)

**Goal**: Complete AI for Data Processing & Automation course for developers and data analysts.

**Independent Test**: A developer can build an AI-powered data pipeline with structured output, classification, and multi-step processing.

### Module 01: AI Basics for Automation

- [X] T113 [US1] Write module README in ai-automation-learn/01-ai-basics-for-automation/README.md with Pain Point ("I want to automate tasks with AI but don't know the approach")
- [X] T114 [P] [US1] Write example script ai-automation-learn/01-ai-basics-for-automation/examples/01_first_ai_call.py (100-150 lines)
- [X] T115 [P] [US1] Write example script ai-automation-learn/01-ai-basics-for-automation/examples/02_ai_task_automation.py (100-150 lines)
- [X] T116 [US1] Create mock data files in ai-automation-learn/01-ai-basics-for-automation/examples/mock_data/

### Module 02: Text Extraction from Documents

- [X] T117 [US1] Write module README in ai-automation-learn/02-text-extraction/README.md with Pain Point ("Extracting structured data from unstructured documents is brittle")
- [X] T118 [P] [US1] Write example script ai-automation-learn/02-text-extraction/examples/01_extract_from_text.py (150-200 lines)
- [X] T119 [P] [US1] Write example script ai-automation-learn/02-text-extraction/examples/02_invoice_parser.py (150-200 lines)
- [X] T120 [US1] Create mock data files in ai-automation-learn/02-text-extraction/examples/mock_data/

### Module 03: Structured Output

- [X] T121 [US1] Write module README in ai-automation-learn/03-structured-output/README.md with Pain Point ("AI outputs are unpredictable text — hard to use programmatically")
- [X] T122 [P] [US1] Write example script ai-automation-learn/03-structured-output/examples/01_json_output.py (150-200 lines)
- [X] T123 [P] [US1] Write example script ai-automation-learn/03-structured-output/examples/02_schema_validation.py (150-200 lines)
- [X] T124 [P] [US1] Write example script ai-automation-learn/03-structured-output/examples/03_typed_extraction.py (150-200 lines)
- [X] T125 [US1] Create mock data files in ai-automation-learn/03-structured-output/examples/mock_data/

### Module 04: Classification & Routing

- [X] T126 [US1] Write module README in ai-automation-learn/04-classification-and-routing/README.md with Pain Point ("Manually categorizing and routing data doesn't scale")
- [X] T127 [P] [US1] Write example script ai-automation-learn/04-classification-and-routing/examples/01_document_classifier.py (150-200 lines)
- [X] T128 [P] [US1] Write example script ai-automation-learn/04-classification-and-routing/examples/02_email_router.py (150-200 lines)
- [X] T129 [US1] Create mock data files in ai-automation-learn/04-classification-and-routing/examples/mock_data/

### Module 05: Data Cleaning & Normalization

- [X] T130 [US1] Write module README in ai-automation-learn/05-data-cleaning/README.md with Pain Point ("Messy data requires custom rules for every format")
- [X] T131 [P] [US1] Write example script ai-automation-learn/05-data-cleaning/examples/01_data_cleaner.py (150-200 lines)
- [X] T132 [P] [US1] Write example script ai-automation-learn/05-data-cleaning/examples/02_address_normalizer.py (150-200 lines)
- [X] T133 [US1] Create mock data files in ai-automation-learn/05-data-cleaning/examples/mock_data/

### Module 06: Summarization & Reporting

- [X] T134 [US1] Write module README in ai-automation-learn/06-summarization-and-reporting/README.md with Pain Point ("Reading through large volumes of data/docs is too slow")
- [X] T135 [P] [US1] Write example script ai-automation-learn/06-summarization-and-reporting/examples/01_document_summarizer.py (150-200 lines)
- [X] T136 [P] [US1] Write example script ai-automation-learn/06-summarization-and-reporting/examples/02_report_generator.py (150-200 lines)
- [X] T137 [US1] Create mock data files in ai-automation-learn/06-summarization-and-reporting/examples/mock_data/

### Module 07: Multi-Step Workflows

- [X] T138 [US1] Write module README in ai-automation-learn/07-multi-step-workflows/README.md with Pain Point ("Single AI calls can't handle complex multi-step processes")
- [X] T139 [P] [US1] Write example script ai-automation-learn/07-multi-step-workflows/examples/01_chained_processing.py (150-200 lines)
- [X] T140 [P] [US1] Write example script ai-automation-learn/07-multi-step-workflows/examples/02_validation_pipeline.py (150-200 lines)
- [X] T141 [US1] Create mock data files in ai-automation-learn/07-multi-step-workflows/examples/mock_data/

### Module 08: Automation Pipeline

- [X] T142 [US1] Write module README in ai-automation-learn/08-automation-pipeline/README.md with Pain Point ("Individual automation steps don't compose into reliable pipelines")
- [X] T143 [P] [US1] Write example script ai-automation-learn/08-automation-pipeline/examples/01_etl_pipeline.py (150-200 lines)
- [X] T144 [P] [US1] Write example script ai-automation-learn/08-automation-pipeline/examples/02_batch_processor.py (150-200 lines)
- [X] T145 [US1] Create mock data files in ai-automation-learn/08-automation-pipeline/examples/mock_data/

### Course README

- [X] T146 [US1] Write course README in ai-automation-learn/README.md with course overview, module table, target audience (devs, analysts), prerequisites (Python, data formats), estimated time (6-8h), setup instructions, mock/offline docs, and learning paths

**Checkpoint**: ai-automation-learn complete. Developers can build AI-powered data processing pipelines.

---

## Phase 7: User Story 1d — ai-devops-learn (Priority: P1)

**Goal**: Complete AI for DevOps & Monitoring course for DevOps engineers and SREs.

**Independent Test**: A DevOps engineer can use AI for log analysis, anomaly detection, incident response, and runbook automation.

### Module 01: AI Basics for DevOps

- [X] T147 [US1] Write module README in ai-devops-learn/01-ai-basics-for-devops/README.md with Pain Point ("I want to use AI in my DevOps workflow but where do I start")
- [X] T148 [P] [US1] Write example script ai-devops-learn/01-ai-basics-for-devops/examples/01_first_ai_call.py (100-150 lines)
- [X] T149 [P] [US1] Write example script ai-devops-learn/01-ai-basics-for-devops/examples/02_ai_ops_assistant.py (100-150 lines)
- [X] T150 [US1] Create mock data files in ai-devops-learn/01-ai-basics-for-devops/examples/mock_data/

### Module 02: Log Analysis

- [X] T151 [US1] Write module README in ai-devops-learn/02-log-analysis/README.md with Pain Point ("Searching through thousands of log lines for issues is painful")
- [X] T152 [P] [US1] Write example script ai-devops-learn/02-log-analysis/examples/01_log_parser.py (150-200 lines)
- [X] T153 [P] [US1] Write example script ai-devops-learn/02-log-analysis/examples/02_log_pattern_detection.py (150-200 lines)
- [X] T154 [US1] Create mock data files in ai-devops-learn/02-log-analysis/examples/mock_data/

### Module 03: Anomaly Detection

- [X] T155 [US1] Write module README in ai-devops-learn/03-anomaly-detection/README.md with Pain Point ("Identifying unusual patterns in metrics requires manual threshold tuning")
- [X] T156 [P] [US1] Write example script ai-devops-learn/03-anomaly-detection/examples/01_metric_anomaly.py (150-200 lines)
- [X] T157 [P] [US1] Write example script ai-devops-learn/03-anomaly-detection/examples/02_log_anomaly.py (150-200 lines)
- [X] T158 [US1] Create mock data files in ai-devops-learn/03-anomaly-detection/examples/mock_data/

### Module 04: Incident Summarization

- [X] T159 [US1] Write module README in ai-devops-learn/04-incident-summarization/README.md with Pain Point ("Writing incident summaries during outages wastes critical response time")
- [X] T160 [P] [US1] Write example script ai-devops-learn/04-incident-summarization/examples/01_incident_summarizer.py (150-200 lines)
- [X] T161 [P] [US1] Write example script ai-devops-learn/04-incident-summarization/examples/02_timeline_generator.py (150-200 lines)
- [X] T162 [US1] Create mock data files in ai-devops-learn/04-incident-summarization/examples/mock_data/

### Module 05: Alert Triage

- [X] T163 [US1] Write module README in ai-devops-learn/05-alert-triage/README.md with Pain Point ("Too many alerts — can't tell which ones matter")
- [X] T164 [P] [US1] Write example script ai-devops-learn/05-alert-triage/examples/01_alert_classifier.py (150-200 lines)
- [X] T165 [P] [US1] Write example script ai-devops-learn/05-alert-triage/examples/02_alert_correlation.py (150-200 lines)
- [X] T166 [US1] Create mock data files in ai-devops-learn/05-alert-triage/examples/mock_data/

### Module 06: Troubleshooting Assistant

- [X] T167 [US1] Write module README in ai-devops-learn/06-troubleshooting-assistant/README.md with Pain Point ("Diagnosing issues requires tribal knowledge and deep investigation")
- [X] T168 [P] [US1] Write example script ai-devops-learn/06-troubleshooting-assistant/examples/01_troubleshoot_guide.py (150-200 lines)
- [X] T169 [P] [US1] Write example script ai-devops-learn/06-troubleshooting-assistant/examples/02_root_cause_analysis.py (150-200 lines)
- [X] T170 [US1] Create mock data files in ai-devops-learn/06-troubleshooting-assistant/examples/mock_data/

### Module 07: Runbook Automation

- [X] T171 [US1] Write module README in ai-devops-learn/07-runbook-automation/README.md with Pain Point ("Runbooks exist but following them manually is slow and error-prone")
- [X] T172 [P] [US1] Write example script ai-devops-learn/07-runbook-automation/examples/01_runbook_executor.py (150-200 lines)
- [X] T173 [P] [US1] Write example script ai-devops-learn/07-runbook-automation/examples/02_automated_remediation.py (150-200 lines)
- [X] T174 [US1] Create mock data files in ai-devops-learn/07-runbook-automation/examples/mock_data/

### Module 08: AI Ops Pipeline

- [X] T175 [US1] Write module README in ai-devops-learn/08-ai-ops-pipeline/README.md with Pain Point ("Individual AI DevOps tools don't work together end-to-end")
- [X] T176 [P] [US1] Write example script ai-devops-learn/08-ai-ops-pipeline/examples/01_ops_pipeline.py (150-200 lines)
- [X] T177 [P] [US1] Write example script ai-devops-learn/08-ai-ops-pipeline/examples/02_ai_sre_assistant.py (150-200 lines)
- [X] T178 [US1] Create mock data files in ai-devops-learn/08-ai-ops-pipeline/examples/mock_data/

### Course README

- [X] T179 [US1] Write course README in ai-devops-learn/README.md with course overview, module table, target audience (DevOps, SRE), prerequisites (Python, logs, monitoring), estimated time (6-8h), setup instructions, mock/offline docs, and learning paths

**Checkpoint**: ai-devops-learn complete. All 5 courses now available.

---

## Phase 8: User Story 3 — Course Catalog (Priority: P3)

**Goal**: Create top-level course catalog so team leads can browse, evaluate, and assign courses by role.

**Independent Test**: A team lead can view the catalog README, identify target audience and prerequisites for each course, and assign appropriate courses to dev, QA, and DevOps team members within 5 minutes.

- [X] T180 [US3] Write top-level course catalog README.md at repository root with course overview table (all 6 courses), role-based recommendation matrix, getting started guide, and links to each course per research.md catalog structure

**Checkpoint**: Full catalog with role mapping available for team leads.

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Final validation and consistency checks across all courses

- [X] T181 [P] Verify all 5 courses follow contracts/course-template.md structure (8 modules, 2-3 examples each, mock data present, README sections complete)
- [X] T182 [P] Verify all utils/mock_responses.py files are identical across courses and work correctly in offline mode
- [X] T183 [P] Verify all utils/llm_client.py files match ai-evolution-learn/utils/llm_client.py
- [X] T184 [P] Verify all requirements.txt files have ≤3 external dependencies
- [X] T185 Run quickstart.md validation: clone a course, install deps, run Module 01 examples, verify output
- [X] T186 Review course catalog README.md for consistency with actual course content (titles, module counts, time estimates match)

**Checkpoint**: All courses validated, catalog accurate, ready for learners.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Phase 1 (T001 specifically for mock_responses.py)
- **ai-testing-learn (Phase 3)**: Depends on Phase 2 — validates template for all courses
- **ai-devtools-learn (Phase 4)**: Depends on Phase 2 — can run in parallel with Phase 3
- **ai-chatbot-learn (Phase 5)**: Depends on Phase 2 — can run in parallel with Phases 3-4
- **ai-automation-learn (Phase 6)**: Depends on Phase 2 — can run in parallel with Phases 3-5
- **ai-devops-learn (Phase 7)**: Depends on Phase 2 — can run in parallel with Phases 3-6
- **Course Catalog (Phase 8)**: Depends on ALL course phases (3-7) being complete
- **Polish (Phase 9)**: Depends on Phase 8

### User Story Dependencies

- **US2 (ai-testing-learn)**: Independent — validates template
- **US1a-d (dev courses)**: Independent of each other, all depend on Phase 2
- **US3 (catalog)**: Depends on all US1 and US2 courses existing
- **US4 (consistency)**: Verified in Phase 9 Polish

### Within Each Course (Module Build Order)

- Module README before example scripts (README defines the narrative context)
- Example scripts before mock data (run scripts to capture real responses)
- Modules 01-08 in sequential order (pain-point chain flows forward)
- Course README last (references all modules)

### Parallel Opportunities

- All 5 course scaffolds (Phase 2: T006-T010) can run in parallel
- Within each module: example scripts marked [P] can run in parallel
- Courses can be built in parallel after Phase 2 completes (Phases 3-7)
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: ai-testing-learn (Phase 3)

```
Phase 2 complete
       │
       ▼
T011 (Module 01 README)
       │
       ├──▶ T012 [P] (01_first_ai_call.py)
       ├──▶ T013 [P] (02_ai_as_testing_assistant.py)
       │
       ▼
T014 (mock data for module 01)
       │
       ▼
T015 (Module 02 README)
       │
       ├──▶ T016 [P] (01_generate_test_cases.py)
       ├──▶ T017 [P] (02_test_case_from_spec.py)
       ...
       ▼
T043 (Course README — after all modules done)
```

---

## Implementation Strategy

### MVP Scope

**MVP = Phase 1 + Phase 2 + Phase 3 (ai-testing-learn) + Phase 8 (catalog)**

Delivers:
- 1 complete QA-focused course (validates template, serves P2 user story)
- Course catalog with all 6 courses listed (ai-testing-learn complete, others "coming soon")
- Enables immediate QA team training

### Incremental Delivery

1. **Increment 1**: ai-testing-learn complete → QA team can start learning
2. **Increment 2**: ai-devtools-learn complete → Developers can start learning
3. **Increment 3**: ai-chatbot-learn complete → Full-stack devs can build chatbots
4. **Increment 4**: ai-automation-learn complete → Data processing teams enabled
5. **Increment 5**: ai-devops-learn complete → DevOps/SRE teams enabled
6. **Increment 6**: Full catalog + polish → All roles served, team leads can assign
