# Module 07: Multi-Step Workflows

## 🎯 Learning Objectives
- Chain multiple AI calls into a processing pipeline
- Pass output from one step as input to the next
- Implement validation between pipeline stages
- Handle errors gracefully in multi-step flows

---

## 🔴 Pain Point: "Single AI calls can't handle complex multi-step processes"

Your document processing needs to: extract text → classify type → extract fields → validate → transform → load. Each step requires different prompts and logic. You need orchestration.

---

## 📖 Chained AI Processing

### Pipeline Pattern

```
Input ──▶ Step 1 ──▶ Step 2 ──▶ Step 3 ──▶ Output
          Extract     Classify    Transform
             │           │           │
          Validate    Validate    Validate
```

### Chaining Strategies

| Strategy | Use When | Example |
|----------|---------|---------|
| Sequential | Steps depend on previous output | Extract → Classify → Route |
| Parallel | Steps are independent | Summarize + Classify at once |
| Conditional | Next step depends on result | If "invoice" → extract fields |

---

## 🔴 Limitations

- Individual workflows don't compose into a reliable automated system
- No error recovery, monitoring, or retry logic
- Need production pipeline patterns

These drive Module 08 (automation pipeline).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_chained_processing.py`](examples/01_chained_processing.py) | Chain multiple AI calls into a pipeline |
| [`02_validation_pipeline.py`](examples/02_validation_pipeline.py) | Build a pipeline with validation between stages |

---

## 🧠 Key Takeaways

- Chain AI calls by using one step's output as the next step's input
- Validate between steps to catch errors early
- Conditional branching lets you handle different data types differently
