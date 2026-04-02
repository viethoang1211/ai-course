# Module 02: Text Extraction from Documents

## 🎯 Learning Objectives
- Extract structured data from unstructured text using AI
- Parse invoices, emails, and reports into usable data
- Handle varying document formats without custom rules
- Build reliable extraction pipelines

---

## 🔴 Pain Point: "Extracting structured data from unstructured documents is brittle"

Every vendor sends invoices in a different format. Your regex-based parser works for 80% of them, but the other 20% require constant maintenance. AI can understand document structure regardless of format.

---

## 📖 AI-Powered Text Extraction

### Extraction Pipeline

```
Raw Document ──▶ Identify Fields ──▶ Extract Values ──▶ Validate ──▶ Structured Data
    │                  │                    │                │
  email/PDF      AI understands        AI returns        Check types,
  invoice        the layout            key-value pairs   required fields
```

### Extraction Techniques

| Technique | Best For | Accuracy |
|-----------|---------|----------|
| Direct extraction | Simple documents | High |
| Field-by-field | Complex documents | Very high |
| Template matching | Recurring formats | Highest |

---

## 🔴 Limitations

- AI returns free text — hard to use programmatically without parsing
- No schema validation — extracted data may have wrong types
- Inconsistent output format across different inputs

These drive Module 03 (structured output with JSON schemas).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_extract_from_text.py`](examples/01_extract_from_text.py) | Extract key fields from unstructured text |
| [`02_invoice_parser.py`](examples/02_invoice_parser.py) | Parse invoices from different vendors |

---

## 🧠 Key Takeaways

- AI extraction handles format variations that regex can't
- Provide clear field descriptions for better extraction accuracy
- Always validate extracted data before using it downstream
