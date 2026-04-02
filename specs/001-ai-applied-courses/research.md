# Research: Applied AI Courses for Developers & QA

**Date**: 2026-04-01  
**Feature**: 001-ai-applied-courses  
**Status**: Complete

## Research Task 1: Module Breakdown Per Course

### Methodology

Based on analysis of the existing `ai-evolution-learn` course pattern:
- Each module starts with a **Pain Point** (problem motivation)
- Solves it with a practical approach + code examples
- Ends with **Limitations** that drive the next module
- 2–3 examples per module, progressive complexity
- Each example is 100–200 lines, self-contained, runnable

### Course 1: ai-testing-learn — AI-Powered Testing

**Target**: QA engineers, SDETs  
**Estimated Time**: 6–8 hours  
**Prerequisites**: Basic Python, familiarity with testing concepts  
**Extra Dependencies**: none (openai only)

| # | Module | Pain Point Solved | Examples |
|---|--------|-------------------|----------|
| 01 | AI Basics for Testers | "I hear about AI but don't know how to use it in QA" | `01_first_ai_call.py`, `02_ai_as_testing_assistant.py` |
| 02 | AI-Generated Test Cases | "Writing test cases manually is slow and misses edge cases" | `01_generate_test_cases.py`, `02_test_case_from_spec.py` |
| 03 | Exploratory Testing with AI | "Exploratory testing depends on tester experience and intuition" | `01_explore_ui_flows.py`, `02_ai_test_oracle.py` |
| 04 | Test Data Generation | "Creating realistic test data is tedious and error-prone" | `01_generate_test_data.py`, `02_edge_case_data.py` |
| 05 | Bug Report Analysis | "Triaging and deduplicating bug reports wastes QA time" | `01_classify_bugs.py`, `02_deduplicate_reports.py` |
| 06 | Test Result Analysis | "Parsing test results and finding patterns is manual work" | `01_analyze_test_results.py`, `02_flaky_test_detection.py` |
| 07 | Regression Detection | "Finding what broke and why requires deep investigation" | `01_change_impact_analysis.py`, `02_regression_root_cause.py` |
| 08 | AI Testing Pipeline | "Individual AI testing tools don't work together" | `01_testing_pipeline.py`, `02_continuous_ai_testing.py` |

**Pain-Point Chain**: Manual test writing → AI generates cases → But can't explore like a human → AI explores → But needs realistic data → AI generates data → But bug triage is manual → AI classifies bugs → But result analysis is manual → AI analyzes → But regression detection needs context → AI does impact analysis → But tools are isolated → Full pipeline

### Course 2: ai-devtools-learn — AI for Code Review & DevTools

**Target**: Developers  
**Estimated Time**: 6–8 hours  
**Prerequisites**: Basic Python, familiarity with git and code review  
**Extra Dependencies**: none (openai only)

| # | Module | Pain Point Solved | Examples |
|---|--------|-------------------|----------|
| 01 | AI Basics for Developers | "I want to use AI in my dev workflow but don't know where to start" | `01_first_ai_call.py`, `02_ai_as_dev_assistant.py` |
| 02 | AI Code Review | "Code review is time-consuming and inconsistent" | `01_basic_code_review.py`, `02_review_with_context.py` |
| 03 | Refactoring Suggestions | "Identifying refactoring opportunities requires deep expertise" | `01_detect_code_smells.py`, `02_suggest_refactoring.py` |
| 04 | Documentation Generation | "Writing and maintaining docs is tedious and always outdated" | `01_generate_docstrings.py`, `02_readme_generator.py`, `03_changelog_from_commits.py` |
| 05 | PR Analysis & Summarization | "Large PRs are hard to review and understand" | `01_pr_summary.py`, `02_pr_risk_analysis.py` |
| 06 | Code Explanation & Onboarding | "Understanding unfamiliar codebases takes too long" | `01_explain_code.py`, `02_codebase_navigator.py` |
| 07 | AI-Assisted Debugging | "Debugging is trial-and-error when stack traces are cryptic" | `01_error_analysis.py`, `02_fix_suggestions.py` |
| 08 | Dev Workflow Integration | "Individual AI dev tools don't compose into a smooth workflow" | `01_review_pipeline.py`, `02_ai_dev_assistant.py` |

**Pain-Point Chain**: Where to start → Code review → But can't suggest fixes → Refactoring → But docs are still outdated → Docs generation → But PRs are still hard → PR analysis → But new devs still struggle → Code explanation → But debugging is still manual → AI debugger → But tools are isolated → Full workflow

### Course 3: ai-chatbot-learn — AI Chatbots & Assistants

**Target**: Full-stack developers  
**Estimated Time**: 7–9 hours  
**Prerequisites**: Basic Python, basic understanding of APIs  
**Extra Dependencies**: none (openai only)

| # | Module | Pain Point Solved | Examples |
|---|--------|-------------------|----------|
| 01 | Your First Chatbot | "I want to build a chatbot but don't know the basics" | `01_simple_chatbot.py`, `02_chatbot_with_personality.py` |
| 02 | Multi-Turn Conversations | "Single-turn Q&A loses context between messages" | `01_conversation_history.py`, `02_context_window_management.py` |
| 03 | Intent & Entity Recognition | "Chatbot can't understand what the user actually wants" | `01_intent_detection.py`, `02_entity_extraction.py`, `03_slot_filling.py` |
| 04 | Knowledge-Grounded Responses | "Chatbot hallucinates or gives outdated information" | `01_simple_knowledge_base.py`, `02_rag_chatbot.py` |
| 05 | Guardrails & Safety | "Chatbot can be manipulated or give harmful responses" | `01_input_validation.py`, `02_output_guardrails.py`, `03_topic_boundaries.py` |
| 06 | Tool-Using Assistants | "Chatbot can only talk — can't take actions" | `01_assistant_with_tools.py`, `02_multi_tool_assistant.py` |
| 07 | Evaluation & Improvement | "Don't know if chatbot is good or how to improve it" | `01_conversation_scoring.py`, `02_ab_testing_prompts.py` |
| 08 | Production Patterns | "Prototype works but won't scale to production" | `01_structured_architecture.py`, `02_full_assistant.py` |

**Pain-Point Chain**: No chatbot → Basic chatbot → But loses context → Multi-turn → But misunderstands intent → Intent detection → But hallucinates → Knowledge grounding → But can be abused → Guardrails → But can only talk → Tool-using → But can't measure quality → Evaluation → But not production-ready → Production patterns

### Course 4: ai-automation-learn — AI for Data Processing & Automation

**Target**: Developers, data analysts  
**Estimated Time**: 6–8 hours  
**Prerequisites**: Basic Python, familiarity with data formats (JSON, CSV)  
**Extra Dependencies**: none (openai only; examples use stdlib csv/json)

| # | Module | Pain Point Solved | Examples |
|---|--------|-------------------|----------|
| 01 | AI Basics for Automation | "I want to automate tasks with AI but don't know the approach" | `01_first_ai_call.py`, `02_ai_task_automation.py` |
| 02 | Text Extraction from Documents | "Extracting structured data from unstructured documents is brittle" | `01_extract_from_text.py`, `02_invoice_parser.py` |
| 03 | Structured Output | "AI outputs are unpredictable text — hard to use programmatically" | `01_json_output.py`, `02_schema_validation.py`, `03_typed_extraction.py` |
| 04 | Classification & Routing | "Manually categorizing and routing data doesn't scale" | `01_document_classifier.py`, `02_email_router.py` |
| 05 | Data Cleaning & Normalization | "Messy data requires custom rules for every format" | `01_data_cleaner.py`, `02_address_normalizer.py` |
| 06 | Summarization & Reporting | "Reading through large volumes of data/docs is too slow" | `01_document_summarizer.py`, `02_report_generator.py` |
| 07 | Multi-Step Workflows | "Single AI calls can't handle complex multi-step processes" | `01_chained_processing.py`, `02_validation_pipeline.py` |
| 08 | Automation Pipeline | "Individual automation steps don't compose into reliable pipelines" | `01_etl_pipeline.py`, `02_batch_processor.py` |

**Pain-Point Chain**: Where to start → Basic automation → But can't handle documents → Text extraction → But output is unstructured → Structured output → But can't categorize → Classification → But data is messy → Cleaning → But too much data to read → Summarization → But single steps aren't enough → Multi-step → But steps don't compose → Full pipeline

### Course 5: ai-devops-learn — AI for DevOps & Monitoring

**Target**: DevOps engineers, SREs  
**Estimated Time**: 6–8 hours  
**Prerequisites**: Basic Python, familiarity with logs, monitoring concepts  
**Extra Dependencies**: none (openai only; examples use simulated log data)

| # | Module | Pain Point Solved | Examples |
|---|--------|-------------------|----------|
| 01 | AI Basics for DevOps | "I want to use AI in my DevOps workflow but where do I start" | `01_first_ai_call.py`, `02_ai_ops_assistant.py` |
| 02 | Log Analysis | "Searching through thousands of log lines for issues is painful" | `01_log_parser.py`, `02_log_pattern_detection.py` |
| 03 | Anomaly Detection | "Identifying unusual patterns in metrics requires manual threshold tuning" | `01_metric_anomaly.py`, `02_log_anomaly.py` |
| 04 | Incident Summarization | "Writing incident summaries during outages wastes critical response time" | `01_incident_summarizer.py`, `02_timeline_generator.py` |
| 05 | Alert Triage | "Too many alerts — can't tell which ones matter" | `01_alert_classifier.py`, `02_alert_correlation.py` |
| 06 | Troubleshooting Assistant | "Diagnosing issues requires tribal knowledge and deep investigation" | `01_troubleshoot_guide.py`, `02_root_cause_analysis.py` |
| 07 | Runbook Automation | "Runbooks exist but following them manually is slow and error-prone" | `01_runbook_executor.py`, `02_automated_remediation.py` |
| 08 | AI Ops Pipeline | "Individual AI DevOps tools don't work together end-to-end" | `01_ops_pipeline.py`, `02_ai_sre_assistant.py` |

**Pain-Point Chain**: Where to start → Basic ops AI → But logs are unreadable → Log analysis → But can't detect anomalies → Anomaly detection → But incidents need summaries → Incident summarization → But too many alerts → Alert triage → But troubleshooting needs expertise → Troubleshooting AI → But runbooks are manual → Runbook automation → But tools are isolated → Full pipeline

---

## Research Task 2: Mock/Offline Response Pattern

### Decision: File-based mock responses with fallback

**Rationale**: Keep it simple. Each example that makes API calls includes a `mock_data/` directory with pre-cached JSON responses. A shared `utils/mock_responses.py` utility checks for an API key and falls back to mock data.

**Pattern:**
```python
# In utils/mock_responses.py
import json
import os

def get_response(mock_file: str, api_call_fn):
    """Try real API call; fall back to mock data if no API key."""
    if os.environ.get("OPENAI_API_KEY") or os.environ.get("USE_AZURE_OPENAI"):
        return api_call_fn()
    mock_path = os.path.join(os.path.dirname(__file__), '..', mock_file)
    with open(mock_path) as f:
        return json.load(f)
```

**Mock data location:** Each module's `examples/mock_data/` directory.
```
01-module/
├── examples/
│   ├── 01_example.py
│   └── mock_data/
│       ├── 01_example_response.json
│       └── 02_example_response.json
```

**Alternatives considered:**
- Environment variable `MOCK_MODE=true` — rejected (requires extra setup)
- In-memory fixtures — rejected (can't be inspected by learners)
- Recording/replay proxy — rejected (too complex for educational content)

---

## Research Task 3: Course Catalog Structure

### Decision: Top-level README.md with course index and role map

**Rationale**: A single README.md at the repository root serves as the entry point. It includes a visual overview, course table, and role-based recommendation matrix.

**Structure:**
```markdown
# 📚 AI Applied Courses Catalog

## Course Overview
| Course | Target Audience | Estimated Time | Prerequisites |
|--------|----------------|----------------|---------------|
| ai-evolution-learn | All | 8h | Python basics |
| ai-testing-learn | QA, SDET | 6-8h | Python basics, testing concepts |
| ai-devtools-learn | Developers | 6-8h | Python, git, code review |
| ai-chatbot-learn | Full-stack devs | 7-9h | Python, APIs |
| ai-automation-learn | Devs, analysts | 6-8h | Python, data formats |
| ai-devops-learn | DevOps, SRE | 6-8h | Python, logs, monitoring |

## Recommended by Role
| Role | Primary Course | Secondary |
|------|---------------|-----------|
| Backend Developer | ai-devtools-learn | ai-automation-learn |
| Full-Stack Developer | ai-chatbot-learn | ai-devtools-learn |
| QA Engineer | ai-testing-learn | ai-automation-learn |
| SDET | ai-testing-learn | ai-devtools-learn |
| DevOps Engineer | ai-devops-learn | ai-automation-learn |
| SRE | ai-devops-learn | ai-testing-learn |
| Data Analyst | ai-automation-learn | ai-testing-learn |
| All (foundational) | ai-evolution-learn | — |
```

**Alternatives considered:**
- Separate catalog file — rejected (GitHub renders root README.md automatically)
- JSON manifest — rejected (not human-friendly for browsing)
- Web-based catalog — rejected (out of scope per spec)

---

## Research Task 4: Shared Utils Pattern

### Decision: Copy utils into each course (not symlink)

**Rationale**: Each course should be fully independent (FR-011a). Copying `utils/llm_client.py` into each course means:
- Courses can be cloned/downloaded individually
- No broken symlinks on Windows
- Per-course customization possible (e.g., additional utility functions)

**What gets copied:**
- `utils/__init__.py` — empty init
- `utils/llm_client.py` — factory pattern for OpenAI/Azure OpenAI client
- `utils/mock_responses.py` — new file for mock/offline fallback (FR-009a)

**What stays course-specific:**
- `requirements.txt` — may differ per course
- `generate_pptx.js` — only if course has slides (nice-to-have)

---

## Summary

All NEEDS CLARIFICATION items resolved. Ready for Phase 1 design.

| Research Item | Decision | Rationale |
|---------------|----------|-----------|
| Module breakdown | 8 modules per course | Consistent with existing 10-module pattern; 8 is sufficient for focused topics |
| Mock/offline mode | File-based JSON with fallback utility | Simple, inspectable, no extra setup |
| Course catalog | Root README.md with role matrix | GitHub-friendly, discoverable |
| Shared utils | Copy per course + mock_responses.py | Full independence, no symlinks |
