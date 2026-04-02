# Module 03: Refactoring Suggestions

## 🎯 Learning Objectives
- Use AI to detect code smells in existing code
- Get actionable refactoring suggestions with before/after examples
- Understand which refactoring patterns AI recommends well
- Learn to prioritize refactoring based on AI risk assessment

---

## 🔴 Pain Point: "Identifying refactoring opportunities requires deep expertise"

Your codebase has grown organically over 3 years. There are 500-line functions, duplicated logic across modules, and naming conventions from three different eras. A senior dev could spot refactoring opportunities, but they're busy. Junior devs don't know what to look for.

AI can scan code and suggest refactoring opportunities — acting as a tireless code quality advisor.

---

## 📖 AI-Assisted Refactoring

```
Code Input ──▶ Detect Smells ──▶ Suggest Patterns ──▶ Generate Refactored Code
                                  │                         │
                                  ├─ Extract Method          ├─ Before/After
                                  ├─ Simplify Conditionals   └─ Explanation
                                  ├─ Remove Duplication
                                  └─ Improve Naming
```

---

## 🔴 Limitations

- AI may suggest over-engineering for simple code
- Refactoring suggestions don't account for runtime behavior
- Complex refactorings need human oversight for correctness

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_detect_code_smells.py`](examples/01_detect_code_smells.py) | Detect code smells in sample code |
| [`02_suggest_refactoring.py`](examples/02_suggest_refactoring.py) | Get refactoring suggestions with before/after |

---

## 🧠 Key Takeaways

- AI can identify code smells that become invisible to developers who work with the code daily
- Structured prompts help AI provide consistent, actionable refactoring advice
- Always run tests after applying AI-suggested refactoring
- Start with the highest-impact, lowest-risk suggestions
