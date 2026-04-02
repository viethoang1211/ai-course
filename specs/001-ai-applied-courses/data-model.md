# Data Model: Applied AI Courses

**Date**: 2026-04-01  
**Feature**: 001-ai-applied-courses

## Entities

### Course

A self-contained learning unit. Top-level directory in the repository.

| Field | Type | Description |
|-------|------|-------------|
| short_name | string | Directory name, e.g., `ai-testing-learn` |
| title | string | Display title, e.g., "AI-Powered Testing" |
| description | string | One-paragraph summary |
| target_audience | string[] | e.g., ["QA engineers", "SDETs"] |
| prerequisites | string[] | e.g., ["Basic Python", "testing concepts"] |
| estimated_hours | number | Total course time, e.g., 7 |
| module_count | number | 8 (all courses) |
| dependencies | openai version | Minimum openai SDK version |

**Relationships:**
- Course 1:N Module
- Course 1:1 README.md (root)
- Course 1:1 requirements.txt
- Course 1:1 utils/ (directory)

### Module

A single lesson within a course.

| Field | Type | Description |
|-------|------|-------------|
| number | int | 01–08 |
| folder_name | string | e.g., `01-ai-basics-for-testers` |
| title | string | Display title in module table |
| pain_point | string | Problem this module solves |
| limitations | string | What still doesn't work (drives next module) |
| estimated_minutes | number | Time to complete, e.g., 45 |

**Relationships:**
- Module N:1 Course
- Module 1:N CodeExample
- Module 1:1 README.md

### CodeExample

A standalone runnable Python script.

| Field | Type | Description |
|-------|------|-------------|
| filename | string | e.g., `01_generate_test_cases.py` |
| title | string | Human-readable title in docstring |
| pain_point_solved | string | What problem this example demonstrates solving |
| line_count | number | 100–200 lines |
| has_mock | boolean | Whether mock data exists for this example |
| mock_data_path | string? | Relative path to mock_data/ JSON file |

**Relationships:**
- CodeExample N:1 Module
- CodeExample 0:1 MockData (optional)

### MockData

Pre-cached API response for offline/mock execution.

| Field | Type | Description |
|-------|------|-------------|
| filename | string | e.g., `01_generate_test_cases_response.json` |
| location | string | `<module>/examples/mock_data/` |
| format | string | JSON (OpenAI chat completion response format) |

**Relationships:**
- MockData 1:1 CodeExample

### CourseCatalog

Top-level index (root README.md).

| Field | Type | Description |
|-------|------|-------------|
| location | string | Repository root `README.md` |
| courses | Course[] | All available courses |
| role_map | Map<role, Course[]> | Primary + secondary recommendations per role |

## State Transitions

Courses and modules are static content — no runtime state transitions. The only state is the learner's progress, which is not tracked by the system (self-paced).

## Validation Rules

- Course `short_name` must match pattern: `ai-[topic]-learn`
- Module `number` must be sequential 01–08 with no gaps
- Module `folder_name` must match pattern: `NN-kebab-case-name`
- CodeExample `filename` must match pattern: `NN_snake_case_name.py`
- CodeExample `line_count` must be 50–250 (soft limit; 100–200 ideal)
- Each module must have 2–3 code examples
- Each course must have exactly 8 modules
