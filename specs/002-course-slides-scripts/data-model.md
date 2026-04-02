# Data Model: Course Slides & Teaching Scripts

**Feature**: 002-course-slides-scripts  
**Date**: 2026-04-01

## Entities

### CourseDefinition

Represents a complete course's slide content for one language.

| Field | Type | Description |
|-------|------|-------------|
| courseId | string | Directory name, e.g., `ai-evolution-learn` |
| courseName | string | Display name, e.g., "AI Evolution Learn" |
| courseEmoji | string | Emoji for title slides, e.g., "🧠" |
| courseSubtitle | string | One-line tagline, e.g., "From LLMs to Modern Agentic AI" |
| accentColor | string | Hex color without #, e.g., `06B6D4` |
| lang | enum(en, vi) | Content language |
| modules | ModuleDefinition[] | Ordered list of modules |

### ModuleDefinition

Represents one module's slide content.

| Field | Type | Description |
|-------|------|-------------|
| moduleNumber | string | Zero-padded, e.g., `01` |
| moduleSlug | string | Directory name, e.g., `foundation-llms` |
| moduleTitle | string | Display title, e.g., "Foundation LLMs" |
| painPoint | string | One-line pain point this module solves |
| duration | string | Estimated teaching time, e.g., "50 min" |
| slides | SlideDefinition[] | Ordered list of slides |

> **Note**: Live demo information is captured within `demo`-type SlideDefinitions (content.filePath, content.command, content.expectedOutput). No separate DemoDefinition entity is needed.

### SlideDefinition

Represents one slide in a deck.

| Field | Type | Description |
|-------|------|-------------|
| slideNumber | number | 1-based index |
| type | enum | One of: `title`, `agenda`, `concept`, `code`, `comparison`, `demo`, `summary` |
| title | string | Slide headline |
| content | object | Type-specific content (see Slide Type Schemas below) |

### Slide Type Content Schemas

**title**:
```json
{
  "subtitle": "string",
  "tagline": "string"
}
```

**agenda**:
```json
{
  "items": [
    { "number": "01", "label": "string", "icon": "string" }
  ]
}
```

**concept**:
```json
{
  "bullets": ["string"],
  "visual": {
    "type": "icon|diagram|image",
    "ref": "string"
  },
  "keyPoint": "string (optional)"
}
```

**code**:
```json
{
  "language": "python",
  "filename": "string",
  "snippet": "string (5-15 lines)",
  "annotations": ["string"],
  "highlightLines": [1, 3]
}
```

**comparison**:
```json
{
  "leftTitle": "string",
  "leftItems": ["string"],
  "rightTitle": "string",
  "rightItems": ["string"],
  "verdict": "string (optional)"
}
```

**demo**:
```json
{
  "filePath": "string",
  "command": "string",
  "expectedOutput": "string (2-5 lines)",
  "talkingPoints": ["string"]
}
```

**summary**:
```json
{
  "takeaways": [
    { "icon": "string", "text": "string" }
  ],
  "nextModule": {
    "title": "string",
    "painPoint": "string"
  }
}
```

### TeachingScript

| Field | Type | Description |
|-------|------|-------------|
| course | string | Course ID |
| module | string | Module number |
| title | string | Module display title |
| duration | string | Total duration |
| slideCount | number | Number of slides |
| preSetup | string[] | Pre-session checklist items |
| slideScripts | SlideScript[] | Per-slide talking points |

### SlideScript

| Field | Type | Description |
|-------|------|-------------|
| slideNumber | number | 1-based, matches SlideDefinition |
| duration | string | e.g., "3 min" |
| show | string | What's on the slide |
| say | string | What to say (1-3 sentences) |
| do | string? | Demo action (optional, for demo slides) |
| keyPoint | string? | Key emphasis (optional) |
| expectedOutput | string? | Demo expected output (optional) |

## Relationships

```
CourseDefinition 1──* ModuleDefinition 1──* SlideDefinition
ModuleDefinition 1──1 TeachingScript 1──* SlideScript
```

## State Transitions

Slides and scripts are static files — no state transitions. The build pipeline has:

```
JSON content → generate-slides.js → .pptx files
JSON content → generate-scripts.js → .md files
```

## Validation Rules

- Every ModuleDefinition MUST have 15–25 SlideDefinitions
- Every SlideDefinition MUST have a type from the enum
- First slide MUST be type `title`, second MUST be `agenda`, last content slide MUST be `summary`
- Every `code` slide snippet MUST be ≤ 15 lines
- Every `demo` slide MUST have a valid filePath referencing an existing Python example
- TeachingScript.slideCount MUST equal len(ModuleDefinition.slides)
- Every SlideScript MUST have `show` and `say` fields (non-empty)
