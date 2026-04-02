# Module 02: AI-Generated Test Cases

## 🎯 Learning Objectives
- Generate comprehensive test cases from feature descriptions using AI
- Transform specification documents into structured test suites
- Understand how to guide AI for better test coverage
- Learn prompt patterns that produce consistent, actionable test cases

---

## 🔴 Pain Point: "Writing test cases manually is slow and misses edge cases"

You've just been handed a 3-page feature spec for a new payment module. You need test cases by Friday. Manually, you'd spend hours reading the spec, brainstorming scenarios, writing them up, and still miss edge cases that only surface in production.

What if you could feed the spec to AI and get a structured test suite in seconds — then spend your time reviewing and refining instead of writing from scratch?

---

## 📖 From Spec to Test Cases with AI

### The Manual vs. AI-Assisted Approach

```
Manual Process:                    AI-Assisted Process:
┌──────────────┐                  ┌──────────────┐
│ Read spec    │ (30 min)         │ Feed spec    │ (1 min)
│ Brainstorm   │ (60 min)         │ to AI        │
│ Write cases  │ (120 min)        │              │
│ Review       │ (30 min)    vs.  │ Review AI    │ (30 min)
│ Add edge     │ (30 min)         │ output       │
│ cases        │                  │ Add domain   │ (20 min)
│              │                  │ knowledge    │
├──────────────┤                  ├──────────────┤
│ Total: ~4.5h │                  │ Total: ~1h   │
└──────────────┘                  └──────────────┘
```

### Key Techniques for Better AI-Generated Tests

| Technique | What It Does | Example Prompt Fragment |
|-----------|-------------|----------------------|
| Role setting | Focus AI on QA perspective | "You are a senior QA engineer..." |
| Structured output | Get consistent format | "Output as a table: ID, Scenario, Steps, Expected" |
| Coverage areas | Guide completeness | "Include positive, negative, boundary, security cases" |
| Spec inclusion | Provide full context | "Given this specification: {full spec text}" |

### From Feature Description to Test Cases

The simplest approach: give AI the feature description and ask for test cases organized by category.

### From Spec Document to Test Suite

For larger specs, you can extract requirements first, then generate tests per requirement for full traceability.

---

## 🔴 Limitations

- AI doesn't know your system's actual architecture or constraints
- Generated test cases may overlap or contradict each other
- Domain-specific business rules still need human review
- No connection to your test management system yet

These drive Module 03 (exploratory testing) and Module 04 (test data generation).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_generate_test_cases.py`](examples/01_generate_test_cases.py) | Generate test cases from a feature description |
| [`02_test_case_from_spec.py`](examples/02_test_case_from_spec.py) | Generate a full test suite from a spec document |

---

## 🧠 Key Takeaways

- AI can generate a first draft of test cases in seconds, not hours
- Structured prompts produce more consistent, usable output
- Always review AI-generated tests — they're a starting point, not final
- Including coverage categories (positive, negative, boundary) improves completeness
- Spec-to-test traceability is possible with requirement-level prompting
- The real time savings come from editing AI output vs. writing from scratch
