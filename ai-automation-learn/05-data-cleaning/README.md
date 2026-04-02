# Module 05: Data Cleaning & Normalization

## 🎯 Learning Objectives
- Use AI to clean messy, inconsistent data
- Normalize addresses, names, and other fields
- Handle edge cases that rule-based cleaners miss
- Build a data cleaning pipeline

---

## 🔴 Pain Point: "Messy data requires custom rules for every format"

Your CRM has 50,000 customer records with inconsistent addresses, misspelled names, and mixed date formats. Writing regex for every variation would take weeks. AI can normalize messy data understanding context, not just patterns.

---

## 📖 AI-Powered Data Cleaning

### Before vs. After

```
Before:                              After:
"123 Main St., Ste 4B"              "123 Main Street, Suite 4B"
"john.doe@GMAIL.COM"                "john.doe@gmail.com"
"Jan 5th, 2024"                     "2024-01-05"
"$1,234.56 USD"                     1234.56
"N/A"                               null
```

---

## 🔴 Limitations

- Clean data still needs to be summarized for decision-making
- Processing individual records doesn't help with aggregation
- Need summarization and reporting patterns for bulk data

These drive Module 06 (summarization & reporting).

---

## 💻 Hands-On Examples

| Example | What You'll Learn |
|---------|-------------------|
| [`01_data_cleaner.py`](examples/01_data_cleaner.py) | Clean messy data fields using AI |
| [`02_address_normalizer.py`](examples/02_address_normalizer.py) | Normalize inconsistent address formats |

---

## 🧠 Key Takeaways

- AI handles the long tail of data quality issues that rules can't
- Batch cleaning is more cost-effective than per-record cleaning
- Always validate cleaned output against expected formats
