#!/usr/bin/env node
/**
 * build-course-data.js — Extract content from course READMEs and Python examples
 * to build JSON data files for slide generation.
 *
 * Usage: node build-course-data.js --course ai-evolution-learn --lang en
 *        node build-course-data.js --all-courses --lang en
 */

const fs = require("fs");
const path = require("path");
const { ACCENT } = require("./theme");

// Course metadata
const COURSES = {
  "ai-evolution-learn": {
    name: "AI Evolution Learn",
    emoji: "🧠",
    subtitle: "From LLMs to Modern Agentic AI",
    modules: [
      { num: "01", slug: "foundation-llms", dir: "01-foundation-llms" },
      { num: "02", slug: "prompt-engineering", dir: "02-prompt-engineering" },
      { num: "03", slug: "rag-pattern", dir: "03-rag-pattern" },
      { num: "04", slug: "function-calling-tools", dir: "04-function-calling-tools" },
      { num: "05", slug: "react-pattern", dir: "05-react-pattern" },
      { num: "06", slug: "agentic-ai-basics", dir: "06-agentic-ai-basics" },
      { num: "07", slug: "multi-agent-systems", dir: "07-multi-agent-systems" },
      { num: "08", slug: "context-engineering", dir: "08-context-engineering" },
      { num: "09", slug: "mcp-and-skills", dir: "09-mcp-and-skills" },
      { num: "10", slug: "modern-agentic-ai", dir: "10-modern-agentic-ai" },
    ],
  },
  "ai-testing-learn": {
    name: "AI Testing Learn",
    emoji: "🧪",
    subtitle: "AI-Powered Software Testing",
    modules: [
      { num: "01", slug: "ai-basics-for-testers", dir: "01-ai-basics-for-testers" },
      { num: "02", slug: "ai-generated-test-cases", dir: "02-ai-generated-test-cases" },
      { num: "03", slug: "exploratory-testing-with-ai", dir: "03-exploratory-testing-with-ai" },
      { num: "04", slug: "test-data-generation", dir: "04-test-data-generation" },
      { num: "05", slug: "bug-report-analysis", dir: "05-bug-report-analysis" },
      { num: "06", slug: "test-result-analysis", dir: "06-test-result-analysis" },
      { num: "07", slug: "regression-detection", dir: "07-regression-detection" },
      { num: "08", slug: "ai-testing-pipeline", dir: "08-ai-testing-pipeline" },
    ],
  },
  "ai-devtools-learn": {
    name: "AI DevTools Learn",
    emoji: "🛠️",
    subtitle: "AI-Powered Developer Tools",
    modules: [
      { num: "01", slug: "ai-basics-for-developers", dir: "01-ai-basics-for-developers" },
      { num: "02", slug: "ai-code-review", dir: "02-ai-code-review" },
      { num: "03", slug: "refactoring-suggestions", dir: "03-refactoring-suggestions" },
      { num: "04", slug: "documentation-generation", dir: "04-documentation-generation" },
      { num: "05", slug: "pr-analysis", dir: "05-pr-analysis" },
      { num: "06", slug: "code-explanation", dir: "06-code-explanation" },
      { num: "07", slug: "ai-assisted-debugging", dir: "07-ai-assisted-debugging" },
      { num: "08", slug: "dev-workflow-integration", dir: "08-dev-workflow-integration" },
    ],
  },
  "ai-chatbot-learn": {
    name: "AI Chatbot Learn",
    emoji: "💬",
    subtitle: "Building Intelligent Conversational AI",
    modules: [
      { num: "01", slug: "your-first-chatbot", dir: "01-your-first-chatbot" },
      { num: "02", slug: "multi-turn-conversations", dir: "02-multi-turn-conversations" },
      { num: "03", slug: "intent-entity-recognition", dir: "03-intent-entity-recognition" },
      { num: "04", slug: "knowledge-grounded-responses", dir: "04-knowledge-grounded-responses" },
      { num: "05", slug: "guardrails-safety", dir: "05-guardrails-safety" },
      { num: "06", slug: "tool-using-assistants", dir: "06-tool-using-assistants" },
      { num: "07", slug: "evaluation-improvement", dir: "07-evaluation-improvement" },
      { num: "08", slug: "production-patterns", dir: "08-production-patterns" },
    ],
  },
  "ai-automation-learn": {
    name: "AI Automation Learn",
    emoji: "⚡",
    subtitle: "AI-Powered Business Process Automation",
    modules: [
      { num: "01", slug: "ai-basics-for-automation", dir: "01-ai-basics-for-automation" },
      { num: "02", slug: "text-extraction", dir: "02-text-extraction" },
      { num: "03", slug: "structured-output", dir: "03-structured-output" },
      { num: "04", slug: "classification-and-routing", dir: "04-classification-and-routing" },
      { num: "05", slug: "data-cleaning", dir: "05-data-cleaning" },
      { num: "06", slug: "summarization-and-reporting", dir: "06-summarization-and-reporting" },
      { num: "07", slug: "multi-step-workflows", dir: "07-multi-step-workflows" },
      { num: "08", slug: "automation-pipeline", dir: "08-automation-pipeline" },
    ],
  },
  "ai-devops-learn": {
    name: "AI DevOps Learn",
    emoji: "🔧",
    subtitle: "AI-Powered DevOps & SRE",
    modules: [
      { num: "01", slug: "ai-basics-for-devops", dir: "01-ai-basics-for-devops" },
      { num: "02", slug: "log-analysis", dir: "02-log-analysis" },
      { num: "03", slug: "anomaly-detection", dir: "03-anomaly-detection" },
      { num: "04", slug: "incident-response", dir: "04-incident-response" },
      { num: "05", slug: "alert-management", dir: "05-alert-management" },
      { num: "06", slug: "troubleshooting", dir: "06-troubleshooting" },
      { num: "07", slug: "runbook-automation", dir: "07-runbook-automation" },
      { num: "08", slug: "ai-sre-pipeline", dir: "08-ai-sre-pipeline" },
    ],
  },
};

// ===== Content Extraction =====
function readFile(p) {
  try { return fs.readFileSync(p, "utf-8"); } catch { return ""; }
}

function extractTitle(readme) {
  const m = readme.match(/^#\s+(.+)/m);
  return m ? m[1].replace(/^Module\s+\d+:\s*/i, "").trim() : "";
}

function extractPainPoint(readme) {
  // Look for pain point sections
  const patterns = [
    /##.*Pain Point[s]?.*\n+([\s\S]*?)(?=\n##|\n---)/i,
    /##.*The Problem.*\n+([\s\S]*?)(?=\n##|\n---)/i,
    /##.*Story.*\n+([\s\S]*?)(?=\n##|\n---)/i,
    /🔴.*\n+([\s\S]*?)(?=\n##|\n---)/i,
  ];
  for (const pat of patterns) {
    const m = readme.match(pat);
    if (m) {
      const text = m[1].trim().split("\n")[0].replace(/^[#*\->\s]+/, "").trim();
      if (text.length > 10) return text;
    }
  }
  return "Understanding the core concepts and their practical applications.";
}

function extractLearningObjectives(readme) {
  const m = readme.match(/##.*Learning Objectives.*\n+([\s\S]*?)(?=\n##|\n---)/i);
  if (!m) return [];
  return m[1].split("\n")
    .filter(l => l.match(/^[-*]\s/))
    .map(l => l.replace(/^[-*]\s+/, "").replace(/\*\*/g, "").trim())
    .filter(l => l.length > 5)
    .slice(0, 5);
}

function extractConcepts(readme) {
  const sections = [];
  const headings = readme.match(/###\s+(.+)/g) || [];
  for (const h of headings) {
    const title = h.replace(/^###\s+/, "").replace(/\*\*/g, "").replace(/[🔴🎯📖💡⚡🔧🧪]/g, "").trim();
    if (title.length > 3 && title.length < 80) {
      sections.push(title);
    }
  }
  return sections.slice(0, 8);
}

function extractLimitations(readme) {
  const m = readme.match(/##.*Limitation[s]?.*\n+([\s\S]*?)(?=\n##|\n---)/i);
  if (!m) return [];
  return m[1].split("\n")
    .filter(l => l.match(/^[-*]\s/))
    .map(l => l.replace(/^[-*]\s+/, "").replace(/\*\*/g, "").trim())
    .filter(l => l.length > 5)
    .slice(0, 4);
}

function extractKeyTakeaways(readme) {
  const m = readme.match(/##.*Key Takeaway[s]?.*\n+([\s\S]*?)(?=\n##|\n---|\s*$)/i);
  if (!m) return [];
  return m[1].split("\n")
    .filter(l => l.match(/^[-*]\s/))
    .map(l => l.replace(/^[-*]\s+/, "").replace(/\*\*/g, "").trim())
    .filter(l => l.length > 5)
    .slice(0, 4);
}

function extractExampleDescriptions(readme) {
  const descs = [];
  const rows = readme.match(/\|\s*\[`[^`]+`\][^|]*\|\s*([^|]+)\|/g) || [];
  for (const row of rows) {
    const m = row.match(/\|\s*([^|]+)\|\s*$/);
    if (m) {
      const desc = m[1].trim();
      if (desc.length > 5) descs.push(desc);
    }
  }
  return descs;
}

function extractCodeSnippets(pyContent, filename) {
  const snippets = [];
  const lines = pyContent.split("\n");

  // Find key function definitions
  const funcStarts = [];
  lines.forEach((line, i) => {
    if (line.match(/^def\s+\w+/) || line.match(/^class\s+\w+/) || line.match(/^async\s+def/)) {
      funcStarts.push(i);
    }
  });

  // Extract first meaningful function (skip main)
  for (const start of funcStarts) {
    const funcName = lines[start].match(/(?:def|class|async\s+def)\s+(\w+)/)?.[1] || "";
    if (funcName === "main" || funcName === "__init__") continue;

    // Grab up to 12 lines
    const end = Math.min(start + 12, lines.length);
    const snippet = lines.slice(start, end).join("\n");
    if (snippet.length > 50) {
      snippets.push({ snippet, funcName, filename });
    }
    if (snippets.length >= 2) break;
  }

  return snippets;
}

function extractDemoCommands(examplesDir) {
  if (!fs.existsSync(examplesDir)) return [];
  const files = fs.readdirSync(examplesDir).filter(f => f.endsWith(".py")).sort();
  return files.map(f => `python ${f}`);
}

// ===== Slide Builder =====
function buildModuleSlides(courseId, courseName, mod, modIndex, totalMods, readme, examples) {
  const slides = [];
  let slideNum = 1;

  const title = extractTitle(readme) || mod.slug.replace(/-/g, " ").replace(/\b\w/g, c => c.toUpperCase());
  const painPoint = extractPainPoint(readme);
  const objectives = extractLearningObjectives(readme);
  const concepts = extractConcepts(readme);
  const limitations = extractLimitations(readme);
  const keyTakeaways = extractKeyTakeaways(readme);
  const exampleDescs = extractExampleDescriptions(readme);

  // Slide 1: Title
  slides.push({
    slideNumber: slideNum++,
    type: "title",
    title: title,
    content: {
      subtitle: `${courseName} — Module ${mod.num}`,
      tagline: painPoint.length < 80 ? painPoint : objectives[0] || "Hands-on learning with practical examples",
    }
  });

  // Slide 2: Agenda
  const agendaItems = (objectives.length >= 3 ? objectives : concepts).slice(0, 5);
  slides.push({
    slideNumber: slideNum++,
    type: "agenda",
    title: "What We'll Cover",
    content: {
      items: agendaItems.map((label, i) => ({
        number: String(i + 1).padStart(2, "0"),
        label: label.length > 60 ? label.slice(0, 57) + "..." : label,
      }))
    }
  });

  // Slide 3: Pain point comparison
  slides.push({
    slideNumber: slideNum++,
    type: "comparison",
    title: "The Problem We're Solving",
    content: {
      leftTitle: "Without This",
      leftItems: [
        painPoint,
        "Manual and error-prone process",
        "No systematic approach",
      ],
      rightTitle: "With This Module",
      rightItems: objectives.slice(0, 3).map(o => o.length > 50 ? o.slice(0, 47) + "..." : o),
      verdict: `Module ${mod.num} bridges this gap with practical patterns.`,
    }
  });

  // Concept slides from README sections — use ALL available concepts
  const conceptGroups = [];
  for (let i = 0; i < concepts.length; i++) {
    // Pick related bullets — cycle through objectives
    const relatedBullets = [];
    if (objectives[i]) relatedBullets.push(objectives[i]);
    if (objectives[i + 1]) relatedBullets.push(objectives[i + 1]);
    if (relatedBullets.length === 0) relatedBullets.push(concepts[i]);
    // Add a key takeaway if available
    if (keyTakeaways[i]) relatedBullets.push(keyTakeaways[i]);

    conceptGroups.push({
      title: concepts[i],
      bullets: relatedBullets.map(o => o.length > 70 ? o.slice(0, 67) + "..." : o),
    });
  }

  for (const group of conceptGroups) {
    slides.push({
      slideNumber: slideNum++,
      type: "concept",
      title: group.title,
      content: {
        bullets: group.bullets.length >= 2
          ? group.bullets
          : [...group.bullets, "Practical hands-on examples included", "See code demos for implementation details"],
        visual: { type: "icon", ref: "FaLightbulb" },
      }
    });
  }

  // Code + Demo slides from examples
  const existingTitles = new Set(slides.map(s => s.title));
  for (let exIdx = 0; exIdx < examples.length; exIdx++) {
    const ex = examples[exIdx];
    // Use example description from README table if available
    const exDesc = exampleDescs[exIdx] || ex.description || "";

    // Code slide — deduplicate title against existing concept slides
    if (ex.snippets.length > 0) {
      const snip = ex.snippets[0];
      let codeTitle = ex.description || snip.funcName || ex.filename;
      if (existingTitles.has(codeTitle)) {
        codeTitle = codeTitle + " — Implementation";
      }
      existingTitles.add(codeTitle);
      slides.push({
        slideNumber: slideNum++,
        type: "code",
        title: codeTitle,
        content: {
          language: "python",
          filename: ex.filename,
          snippet: snip.snippet,
          annotations: snip.funcName ? [`Key function: ${snip.funcName}()`] : [],
        }
      });
    }

    // Demo slide
    slides.push({
      slideNumber: slideNum++,
      type: "demo",
      title: `Live Demo — ${ex.description || ex.filename}`,
      content: {
        filePath: `${courseId}/${mod.dir}/examples/${ex.filename}`,
        command: `python ${ex.filename}`,
        expectedOutput: ex.expectedOutput || "See terminal output for results...",
        talkingPoints: [
          exDesc || "Watch the input/output flow",
          "Notice key patterns in the code",
        ],
      }
    });
  }

  // === DIVERSE FILLER SLIDES (no more repeating "Practical Tips") ===
  // Pool of unique filler slides — each can only appear once
  const usedTitles = new Set(slides.map(s => s.title));
  const fillerPool = [];

  // 1. Limitations / Challenges slide (if README had them)
  if (limitations.length >= 2 && !usedTitles.has("Challenges & Limitations")) {
    fillerPool.push({
      type: "concept",
      title: "Challenges & Limitations",
      content: {
        bullets: limitations.map(l => l.length > 70 ? l.slice(0, 67) + "..." : l),
        visual: { type: "icon", ref: "FaExclamationTriangle" },
      }
    });
  }

  // 2. Real-World Applications
  if (!usedTitles.has("Real-World Applications")) {
    const appBullets = objectives.map(o => {
      const short = o.length > 50 ? o.slice(0, 47) + "..." : o;
      return short;
    }).slice(0, 3);
    if (appBullets.length < 2) appBullets.push("Applicable across many industry domains");
    fillerPool.push({
      type: "concept",
      title: "Real-World Applications",
      content: {
        bullets: appBullets,
        visual: { type: "icon", ref: "FaIndustry" },
      }
    });
  }

  // 3. How It Works — step-by-step overview
  if (!usedTitles.has("How It Works")) {
    fillerPool.push({
      type: "concept",
      title: "How It Works",
      content: {
        bullets: [
          objectives[0] ? `Step 1: ${objectives[0].slice(0, 55)}` : "Step 1: Analyze the input data",
          objectives[1] ? `Step 2: ${objectives[1].slice(0, 55)}` : "Step 2: Apply the AI pattern",
          objectives[2] ? `Step 3: ${objectives[2].slice(0, 55)}` : "Step 3: Validate and iterate",
        ],
        visual: { type: "icon", ref: "FaCogs" },
      }
    });
  }

  // 4. Common Mistakes to Avoid
  if (!usedTitles.has("Common Mistakes to Avoid")) {
    fillerPool.push({
      type: "concept",
      title: "Common Mistakes to Avoid",
      content: {
        bullets: [
          "Skipping input validation before processing",
          "Not handling edge cases and error states",
          "Over-engineering the first iteration",
          "Ignoring cost and latency implications",
        ],
        visual: { type: "icon", ref: "FaTimesCircle" },
      }
    });
  }

  // 5. Practical Tips & Best Practices (only ONE)
  if (!usedTitles.has("Practical Tips & Best Practices")) {
    fillerPool.push({
      type: "concept",
      title: "Practical Tips & Best Practices",
      content: {
        bullets: [
          "Start simple, iterate toward complexity",
          "Test with realistic data, not toy examples",
          "Monitor performance and quality metrics",
          "Document decisions for future reference",
        ],
        visual: { type: "icon", ref: "FaCheckCircle" },
      }
    });
  }

  // 6. When to Use This Pattern
  if (!usedTitles.has("When to Use This Pattern")) {
    fillerPool.push({
      type: "concept",
      title: "When to Use This Pattern",
      content: {
        bullets: [
          "When manual processes are too slow or error-prone",
          "When input data is varied or unstructured",
          "When you need consistent, repeatable results",
        ],
        visual: { type: "icon", ref: "FaQuestionCircle" },
      }
    });
  }

  // 7. Key Insights from the README takeaways
  if (keyTakeaways.length >= 2 && !usedTitles.has("Key Insights")) {
    fillerPool.push({
      type: "concept",
      title: "Key Insights",
      content: {
        bullets: keyTakeaways.map(t => t.length > 70 ? t.slice(0, 67) + "..." : t),
        visual: { type: "icon", ref: "FaStar" },
      }
    });
  }

  // 8. What's Next — looking forward
  if (!usedTitles.has("Looking Ahead")) {
    const nextModLooking = modIndex < totalMods - 1
      ? COURSES[courseId].modules[modIndex + 1]
      : null;
    if (nextModLooking) {
      const nextTitle = nextModLooking.slug.replace(/-/g, " ").replace(/\b\w/g, c => c.toUpperCase());
      fillerPool.push({
        type: "concept",
        title: "Looking Ahead",
        content: {
          bullets: [
            `Next: Module ${nextModLooking.num} — ${nextTitle}`,
            "Current skills build directly into next module",
            "Practice these patterns before moving on",
          ],
          visual: { type: "icon", ref: "FaArrowRight" },
        }
      });
    }
  }

  // 9. Production Readiness Checklist
  if (!usedTitles.has("Production Readiness")) {
    fillerPool.push({
      type: "concept",
      title: "Production Readiness",
      content: {
        bullets: [
          "Add error handling and retry logic",
          "Implement logging and monitoring",
          "Set up input validation and output verification",
          "Plan for scale and cost management",
        ],
        visual: { type: "icon", ref: "FaClipboardCheck" },
      }
    });
  }

  // 10. Discussion Questions
  if (!usedTitles.has("Discussion Questions")) {
    fillerPool.push({
      type: "concept",
      title: "Discussion Questions",
      content: {
        bullets: [
          "How would you apply this in your current project?",
          "What edge cases should we consider?",
          "How does this compare to your existing approach?",
        ],
        visual: { type: "icon", ref: "FaComments" },
      }
    });
  }

  // Add fillers to reach 15 slides (before summary)
  let fillerIdx = 0;
  while (slides.length < 15 && fillerIdx < fillerPool.length) {
    const filler = fillerPool[fillerIdx++];
    slides.push({
      slideNumber: slideNum++,
      ...filler,
    });
  }

  // Summary slide (always last)
  const nextMod = modIndex < totalMods - 1
    ? COURSES[courseId].modules[modIndex + 1]
    : null;

  slides.push({
    slideNumber: slideNum++,
    type: "summary",
    title: "Key Takeaways",
    content: {
      takeaways: (keyTakeaways.length >= 3 ? keyTakeaways : objectives).slice(0, 4).map(o => ({
        icon: "FaCheckCircle",
        text: o.length > 60 ? o.slice(0, 57) + "..." : o,
      })),
      nextModule: nextMod ? {
        title: `Module ${nextMod.num}: ${nextMod.slug.replace(/-/g, " ").replace(/\b\w/g, c => c.toUpperCase())}`,
        painPoint: "Building on what we learned today...",
      } : {
        title: "Course Complete!",
        painPoint: "You've covered all modules — time to apply these skills.",
      },
    }
  });

  // Re-number slides sequentially
  slides.forEach((s, i) => { s.slideNumber = i + 1; });

  return { title, painPoint, slides };
}

function buildCourseData(courseId, lang) {
  const courseMeta = COURSES[courseId];
  if (!courseMeta) {
    console.error(`Unknown course: ${courseId}`);
    return;
  }

  const courseDir = path.join(__dirname, "..", courseId);
  if (!fs.existsSync(courseDir)) {
    console.error(`Course directory not found: ${courseDir}`);
    return;
  }

  console.log(`\nBuilding ${lang}/${courseId}...`);

  const modules = [];
  for (let i = 0; i < courseMeta.modules.length; i++) {
    const mod = courseMeta.modules[i];
    const modDir = path.join(courseDir, mod.dir);
    const readmePath = path.join(modDir, "README.md");
    const examplesDir = path.join(modDir, "examples");

    const readme = readFile(readmePath);
    if (!readme) {
      console.warn(`  ⚠ No README.md for ${mod.dir}, creating minimal module.`);
    }

    // Extract Python examples
    const examples = [];
    if (fs.existsSync(examplesDir)) {
      const pyFiles = fs.readdirSync(examplesDir).filter(f => f.endsWith(".py")).sort();
      for (const pyFile of pyFiles) {
        const pyContent = readFile(path.join(examplesDir, pyFile));
        const docMatch = pyContent.match(/"""([\s\S]*?)"""/);
        const description = docMatch
          ? docMatch[1].split("\n").find(l => l.trim() && !l.includes("="))?.trim() || pyFile
          : pyFile;

        const snippets = extractCodeSnippets(pyContent, pyFile);

        examples.push({
          filename: pyFile,
          description: description.replace(/^Module\s+\d+\s*[-—]\s*(Example\s+\d+:\s*)?/i, "").trim(),
          snippets,
          expectedOutput: "See terminal for output...",
        });
      }
    }

    const { title, painPoint, slides } = buildModuleSlides(
      courseId, courseMeta.name, mod, i, courseMeta.modules.length, readme, examples
    );

    modules.push({
      moduleNumber: mod.num,
      moduleSlug: mod.slug,
      moduleTitle: title,
      painPoint,
      duration: "50 min",
      slides,
    });

    console.log(`  ✓ Module ${mod.num}: ${title} (${slides.length} slides)`);
  }

  const courseData = {
    courseId,
    courseName: courseMeta.name,
    courseEmoji: courseMeta.emoji,
    courseSubtitle: courseMeta.subtitle,
    accentColor: ACCENT[courseId],
    lang,
    modules,
  };

  const outDir = path.join(__dirname, "course-data", lang);
  fs.mkdirSync(outDir, { recursive: true });
  const outPath = path.join(outDir, `${courseId}.json`);
  fs.writeFileSync(outPath, JSON.stringify(courseData, null, 2), "utf-8");
  console.log(`  → Wrote ${outPath}`);
}

// CLI
const args = process.argv.slice(2);
let courseArg = null, langArg = "en", allCourses = false;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--course" && args[i + 1]) courseArg = args[++i];
  else if (args[i] === "--lang" && args[i + 1]) langArg = args[++i];
  else if (args[i] === "--all-courses") allCourses = true;
}

console.log("=== Course Data Builder ===");

if (allCourses) {
  for (const cid of Object.keys(COURSES)) {
    buildCourseData(cid, langArg);
  }
} else if (courseArg) {
  buildCourseData(courseArg, langArg);
} else {
  console.error("Usage: node build-course-data.js --course <id> --lang <en|vi>");
  console.error("       node build-course-data.js --all-courses --lang <en|vi>");
  process.exit(1);
}
console.log("\nDone!");
