# Module 03: Structured Output

## 🎯 Learning Objectives
- Get reliable JSON output from AI for programmatic use
- Validate AI output against schemas
- Handle parsing errors gracefully
- Build type-safe extraction pipelines

---

## 🔴 Pain Point: "AI outputs are unpredictable text — hard to use programmatically"

You got AI to extract invoice data, but sometimes it returns a table, sometimes a list, sometimes JSON with different keys. You need consistent, machine-readable output every time.

---

## 📖 Forcing Structured Output

### The Structured Output Pattern

```
Without Structure:                    With Structure:
"The invoice total is $1,234.56      {"vendor": "Acme Corp",
 from Acme Corp dated Jan 15"         "total": 1234.56,
                                      "date": "2024-01-15",
 → Hard to parse                      "currency": "USD"}
 → No consistent format              
 → Breaks downstream code             → Machine-readable
                                      → Consistent format
                                      → Validated schema
```

### Techniques

| Technique | Reliability | Complexity |
|-----------|-----------|------------|
| Prompt instruction (return JSON) | Medium | Low |
| JSON mode (response_format) | High | Low |
| Schema validation | Very High | Medium |

---

## 🔴 Limitations

- Structured output is great for single items, but what about categorizing many items?
- No way to route different types of data to different handlers
- Classification and routing need their own patterns

These drive Module 04 (classification & routing).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_json_output.py`](examples/01_json_output.py) | Get reliable JSON output from AI |
| [`02_schema_validation.py`](examples/02_schema_validation.py) | Validate AI output against a defined schema |
| [`03_typed_extraction.py`](examples/03_typed_extraction.py) | Build type-safe extraction with parsing |

---

## 🧠 Key Takeaways

- Always request JSON output explicitly in your prompts
- Use response_format={"type": "json_object"} for reliable JSON
- Validate output against schemas before using it
- Handle parsing failures gracefully with retries or defaults
