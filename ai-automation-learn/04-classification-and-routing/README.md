# Module 04: Classification & Routing

## 🎯 Learning Objectives
- Classify documents into categories using AI
- Route items to appropriate handlers based on classification
- Build an email router that auto-categorizes and assigns
- Handle multi-label classification

---

## 🔴 Pain Point: "Manually categorizing and routing data doesn't scale"

Your support team manually reads every email, tags it, and routes it to the right department. With 500+ emails daily, this takes 2 full-time people. AI can classify and route in milliseconds.

---

## 📖 AI-Powered Classification

### Classification Pipeline

```
Incoming Data ──▶ AI Classifier ──▶ Category ──▶ Route to Handler
    │                  │               │              │
  email, doc,     "Classify into    billing,       billing_team(),
  ticket          these categories"  technical,     tech_support(),
                                     sales          sales_team()
```

### Classification Types

| Type | Example | Output |
|------|---------|--------|
| Single-label | Email category | "billing" |
| Multi-label | Document tags | ["urgent", "billing", "refund"] |
| Hierarchical | Product category | "Electronics > Laptops > Gaming" |

---

## 🔴 Limitations

- Classified data often has quality issues (typos, inconsistent formats)
- Need to clean and normalize data before downstream processing
- AI classification doesn't fix the underlying data quality

These drive Module 05 (data cleaning & normalization).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_document_classifier.py`](examples/01_document_classifier.py) | Classify documents into predefined categories |
| [`02_email_router.py`](examples/02_email_router.py) | Build an email auto-router with AI classification |

---

## 🧠 Key Takeaways

- AI classification scales to thousands of items per minute
- Provide clear category definitions and examples for best accuracy
- Multi-label classification handles documents that span categories
- Always include a confidence score to flag uncertain classifications
