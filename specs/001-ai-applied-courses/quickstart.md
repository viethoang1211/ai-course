# Quickstart: Applied AI Courses

**Date**: 2026-04-01  
**Feature**: 001-ai-applied-courses

## Implementation Order

Build courses in this order (based on priority and cross-course utility):

1. **Shared infrastructure** — `utils/mock_responses.py` + top-level `README.md` catalog
2. **ai-testing-learn** (P2 user story — QA is explicitly requested audience)
3. **ai-devtools-learn** (P1 user story — developers are primary audience)
4. **ai-chatbot-learn** (broadly applicable, showcases conversational AI)
5. **ai-automation-learn** (broadly applicable, showcases data processing)
6. **ai-devops-learn** (specialized audience, builds on patterns from earlier courses)

## Per-Course Build Steps

For each course:

### 1. Scaffold (5 min)
```bash
COURSE="ai-testing-learn"
mkdir -p $COURSE/utils
cp ai-evolution-learn/utils/__init__.py $COURSE/utils/
cp ai-evolution-learn/utils/llm_client.py $COURSE/utils/
cp ai-evolution-learn/.gitignore $COURSE/
# Create mock_responses.py (new utility)
# Create requirements.txt
```

### 2. Create Module Structure (5 min per module)
```bash
for i in $(seq -w 1 8); do
  MODULE_NAME="<module-name-from-research.md>"
  mkdir -p $COURSE/$i-$MODULE_NAME/examples/mock_data
done
```

### 3. Write Module READMEs (30–60 min per module)
Follow the Module README Contract from `contracts/course-template.md`. Order:
- Learning Objectives
- Pain Point narrative
- Main content with ASCII diagrams
- Limitations (links to next module)
- Example links table
- Key Takeaways

### 4. Write Code Examples (30–60 min per example)
Follow the Code Example Contract. For each example:
- Write the script (100–200 lines)
- Generate mock data by running with a real API key once
- Save the response to `mock_data/`
- Verify mock mode works by unsetting API key

### 5. Write Course README (15 min)
Follow the Course README Contract. Include:
- Module table with all 8 modules
- Setup instructions
- Learning paths

### 6. Validate (10 min)
Run through the Validation Checklist from `contracts/course-template.md`.

## Key Files to Create First

1. `utils/mock_responses.py` — Shared across all courses
2. Root `README.md` — Course catalog with role matrix
3. First complete module of `ai-testing-learn` — Validates the template works end-to-end

## Dependencies

```
openai>=1.12.0
numpy>=1.24.0   # Only for courses that need embeddings
```

## Environment Variables

Same as `ai-evolution-learn`:
```bash
# Option A: OpenAI
export OPENAI_API_KEY="your-key-here"

# Option B: Azure OpenAI
export USE_AZURE_OPENAI=true
export AZURE_OPENAI_API_KEY="your-azure-key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_API_VERSION="2024-12-01-preview"
export AZURE_OPENAI_DEPLOYMENT="gpt-4o-test"
export AZURE_OPENAI_EMBEDDING_DEPLOYMENT="text-embedding-3-small"

# No API key → runs in mock mode automatically
```
