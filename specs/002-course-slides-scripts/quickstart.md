# Quickstart: Course Slides & Teaching Scripts

**Feature**: 002-course-slides-scripts  
**Date**: 2026-04-01

## Implementation Order

### Phase 1: Infrastructure (do first)
1. Create `slides/` directory structure and `package.json`
2. Build `theme.js` — shared color palette, fonts, slide type layout functions
3. Build `generate-slides.js` — main generator consuming JSON + theme
4. Test with a single module: `ai-evolution-learn` Module 01

### Phase 2: Content — English (per course, sequentially)
For each course:
1. Create `course-data/en/{course}.json` with all module content
2. Run generator → produces .pptx files under `slides/en/{course}/`
3. Write teaching scripts → `slides/en/{course}/module-NN-{slug}-script.md`
4. Create `slides/en/{course}/README.md` index

**Order**: ai-evolution-learn → ai-testing-learn → ai-devtools-learn → ai-chatbot-learn → ai-automation-learn → ai-devops-learn

### Phase 3: Content — Vietnamese (per course, sequentially)
For each course:
1. Create `course-data/vi/{course}.json` (translated content)
2. Run generator → produces .pptx files under `slides/vi/{course}/`
3. Write teaching scripts in Vietnamese → `slides/vi/{course}/module-NN-{slug}-script.md`
4. Create `slides/vi/{course}/README.md` index

**Order**: Same as Phase 2

### Phase 4: Validation
1. Verify slide counts (15–25 per deck)
2. Verify file naming conventions
3. Verify no .pptx files in `ai-*-learn/` folders
4. Verify Vietnamese decks match English slide counts
5. Open sample decks in PowerPoint/LibreOffice to confirm rendering

## Per-Course Build Steps

```bash
# Setup (once)
cd slides/
npm install

# Generate English slides for one course
node generate-slides.js --course ai-evolution-learn --lang en

# Generate Vietnamese slides for one course
node generate-slides.js --course ai-evolution-learn --lang vi

# Generate all English slides
node generate-slides.js --lang en

# Generate all slides (both languages)
node generate-slides.js --all
```

## Validation Commands

```bash
# Count slides per deck (requires python-pptx)
pip install python-pptx
python -c "
from pptx import Presentation
import glob, os
for f in sorted(glob.glob('slides/en/**/*.pptx', recursive=True)):
    prs = Presentation(f)
    n = len(prs.slides)
    status = '✓' if 15 <= n <= 25 else '✗'
    print(f'  {status} {os.path.basename(f)}: {n} slides')
"

# Verify no pptx in course folders
find ai-*-learn/ -name "*.pptx" | wc -l  # should be 0

# Verify Vietnamese matches English slide counts
for course in ai-evolution-learn ai-testing-learn ai-devtools-learn ai-chatbot-learn ai-automation-learn ai-devops-learn; do
  en_count=$(ls slides/en/$course/*.pptx 2>/dev/null | wc -l)
  vi_count=$(ls slides/vi/$course/*.pptx 2>/dev/null | wc -l)
  echo "$course: EN=$en_count VI=$vi_count $([ $en_count -eq $vi_count ] && echo '✓' || echo '✗')"
done
```

## Key Files

| File | Purpose |
|------|---------|
| `slides/package.json` | Node.js dependencies |
| `slides/theme.js` | Shared design system (colors, fonts, layout helpers) |
| `slides/generate-slides.js` | Main .pptx generator |
| `slides/generate-scripts.js` | Teaching script generator |
| `slides/course-data/en/*.json` | English content definitions |
| `slides/course-data/vi/*.json` | Vietnamese content definitions |
| `slides/en/*/README.md` | English course slide indexes |
| `slides/vi/*/README.md` | Vietnamese course slide indexes |
