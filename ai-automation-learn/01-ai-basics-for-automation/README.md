# Module 01: AI Basics for Automation

## 🎯 Learning Objectives
- Make your first LLM API call for task automation
- Understand how AI can replace manual data processing
- Build a simple AI-powered task automator
- Learn the prompt patterns for automation tasks

---

## 🔴 Pain Point: "I want to automate tasks with AI but don't know the approach"

You spend hours each week on repetitive tasks: reading emails, copying data between formats, categorizing documents. Traditional automation (regex, rules) breaks on edge cases. AI can handle the fuzzy parts that rule-based systems can't.

---

## 📖 AI-Powered Automation Basics

### Rule-Based vs. AI-Powered Automation

```
Rule-Based:                         AI-Powered:
Input: "Invoice #12345"            Input: "Invoice #12345"
Rule: regex r"Invoice #(\d+)"     Prompt: "Extract the invoice number"
✅ Works for exact format           ✅ Works for any format

Input: "Inv. No: 12345"           Input: "Inv. No: 12345"
Rule: ❌ Doesn't match             Prompt: ✅ Still extracts "12345"
```

### Key Concepts

| Concept | What It Does | Example |
|---------|-------------|---------|
| Task prompt | Describe the automation task | "Extract all dates from this text" |
| Structured output | Get machine-readable results | JSON, CSV, key-value pairs |
| Batch processing | Process multiple items | Loop through files/records |

---

## 🔴 Limitations

- Simple text extraction breaks on complex document formats
- No structured output guarantee — AI returns free text
- Can't handle multi-page documents well in a single call

These drive Module 02 (text extraction) and Module 03 (structured output).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_first_ai_call.py`](examples/01_first_ai_call.py) | Make your first AI call for automation |
| [`02_ai_task_automation.py`](examples/02_ai_task_automation.py) | Automate a real-world data processing task |

---

## 🧠 Key Takeaways

- AI automation excels where rule-based systems fail (fuzzy matching, natural language)
- The basic pattern: input data + task prompt → AI → output
- Start with simple, low-risk tasks before automating critical processes
