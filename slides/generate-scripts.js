#!/usr/bin/env node
/**
 * generate-scripts.js — Reads JSON course-data files and produces per-module
 * teaching script Markdown files with YAML frontmatter and per-slide
 * Show/Say/Do/KeyPoint sections.
 *
 * Usage:
 *   node generate-scripts.js --course ai-evolution-learn --lang en
 *   node generate-scripts.js --lang en
 *   node generate-scripts.js --all
 */

const fs = require("fs");
const path = require("path");
const { ACCENT } = require("./theme");

// ===== CLI Parsing =====
function parseArgs() {
  const args = process.argv.slice(2);
  const opts = { course: null, lang: null, all: false };
  for (let i = 0; i < args.length; i++) {
    if (args[i] === "--course" && args[i + 1]) opts.course = args[++i];
    else if (args[i] === "--lang" && args[i + 1]) opts.lang = args[++i];
    else if (args[i] === "--all") opts.all = true;
  }
  return opts;
}

// ===== Slide Type Label =====
function slideTypeLabel(type) {
  const labels = {
    title: "Title",
    agenda: "Agenda",
    concept: "Concept",
    code: "Code Walkthrough",
    comparison: "Comparison",
    demo: "Live Demo",
    summary: "Summary & Next Steps",
  };
  return labels[type] || type;
}

// ===== Duration Estimation =====
function estimateDuration(slideData) {
  const durations = {
    title: "1 min",
    agenda: "1 min",
    concept: "3 min",
    code: "4 min",
    comparison: "3 min",
    demo: "5 min",
    summary: "2 min",
  };
  return durations[slideData.type] || "2 min";
}

// ===== Generate Show Description =====
function generateShow(slideData) {
  switch (slideData.type) {
    case "title":
      return `Title slide with module name and subtitle`;
    case "agenda":
      return `Module overview with ${(slideData.content.items || []).length} agenda items`;
    case "concept": {
      const visual = slideData.content.visual;
      const visualDesc = visual ? ` — ${visual.type} on right` : "";
      return `Concept slide: "${slideData.title}"${visualDesc}`;
    }
    case "code":
      return `Code slide showing ${slideData.content.filename || "code snippet"}`;
    case "comparison":
      return `Two-column comparison: ${slideData.content.leftTitle || "Before"} vs ${slideData.content.rightTitle || "After"}`;
    case "demo":
      return `Demo slide with terminal showing \`${slideData.content.command || ""}\``;
    case "summary":
      return `Key takeaways (${(slideData.content.takeaways || []).length} items) and next module teaser`;
    default:
      return `Slide: ${slideData.title}`;
  }
}

// ===== Generate Say Description =====
function generateSay(slideData) {
  switch (slideData.type) {
    case "title":
      return `"Welcome to this module — ${slideData.title}. ${slideData.content.tagline || ""}"`;
    case "agenda":
      return `"Here's what we'll cover today: ${(slideData.content.items || []).map(i => i.label).join(", ")}."`;
    case "concept": {
      const bullets = slideData.content.bullets || [];
      return bullets.length > 0
        ? `"${bullets[0]}${bullets.length > 1 ? ` — and ${bullets.length - 1} more key points.` : "."}`
        : `"Let's look at ${slideData.title}."`;
    }
    case "code":
      return `"Let me walk you through this code. ${(slideData.content.annotations || []).join(". ") || "Notice the key patterns here."}"`;
    case "comparison":
      return `"On the left we have the problem — ${slideData.content.leftTitle || "before"}. On the right, the solution — ${slideData.content.rightTitle || "after"}."`;
    case "demo":
      return `"Let me switch to the terminal and show you this in action."`;
    case "summary": {
      const takeaways = slideData.content.takeaways || [];
      return `"Let's recap the key takeaways: ${takeaways.map(t => t.text).join("; ")}."`;
    }
    default:
      return `"[Teaching notes for ${slideData.title}]"`;
  }
}

// ===== Generate Script for One Module =====
function generateModuleScript(course, mod) {
  const lines = [];

  // YAML frontmatter
  lines.push("---");
  lines.push(`course: ${course.courseId}`);
  lines.push(`module: ${mod.moduleNumber}`);
  lines.push(`title: "${mod.moduleTitle}"`);
  lines.push(`duration: ${mod.duration || "50 min"}`);
  lines.push(`slides: ${mod.slides.length}`);
  lines.push("---");
  lines.push("");
  lines.push(`# Module ${mod.moduleNumber}: ${mod.moduleTitle} — Teaching Script`);
  lines.push("");

  // Pre-Session Setup
  lines.push("## Pre-Session Setup");
  const courseDir = course.courseId;
  const modDir = `${mod.moduleNumber.replace(/^0+/, "").padStart(2, "0")}-${mod.moduleSlug}`;
  lines.push(`- [ ] Terminal open with \`cd ${courseDir}/${modDir}/examples\``);
  lines.push("- [ ] Virtual environment activated");

  // Find demo slides for setup items
  const demos = mod.slides.filter((s) => s.type === "demo");
  demos.forEach((d) => {
    if (d.content.command) {
      lines.push(`- [ ] Verify: \`${d.content.command}\` runs successfully`);
    }
  });
  lines.push("");
  lines.push("---");
  lines.push("");

  // Per-slide sections
  mod.slides.forEach((slideData) => {
    const duration = estimateDuration(slideData);
    lines.push(
      `## Slide ${slideData.slideNumber}: ${slideData.title} (${duration})`
    );
    lines.push(`**Show**: ${generateShow(slideData)}`);
    lines.push(`**Say**: ${generateSay(slideData)}`);

    // Key Point (for concept slides)
    if (slideData.content.keyPoint) {
      lines.push(`**Key Point**: ${slideData.content.keyPoint}`);
    }

    // Do + Expected Output (for demo slides)
    if (slideData.type === "demo") {
      if (slideData.content.command) {
        lines.push(
          `**Do**: Switch to terminal, run \`${slideData.content.command}\``
        );
      }
      if (slideData.content.expectedOutput) {
        lines.push(`**Expected Output**: ${slideData.content.expectedOutput}`);
      }
    }

    lines.push("");
  });

  return lines.join("\n");
}

// ===== Main =====
function generateCourseScripts(courseId, lang) {
  const dataPath = path.join(
    __dirname,
    "course-data",
    lang,
    `${courseId}.json`
  );
  if (!fs.existsSync(dataPath)) {
    console.error(`  ✗ Data file not found: ${dataPath}`);
    return;
  }

  const course = JSON.parse(fs.readFileSync(dataPath, "utf-8"));
  const outDir = path.join(__dirname, lang, courseId);
  fs.mkdirSync(outDir, { recursive: true });

  console.log(
    `  Generating scripts for ${lang}/${courseId} (${course.modules.length} modules)...`
  );

  for (const mod of course.modules) {
    const script = generateModuleScript(course, mod);
    const filename = `module-${mod.moduleNumber}-${mod.moduleSlug}-script.md`;
    const outPath = path.join(outDir, filename);
    fs.writeFileSync(outPath, script, "utf-8");
    console.log(`    ✓ ${filename}`);
  }
}

function main() {
  const opts = parseArgs();
  const courses = Object.keys(ACCENT);
  const langs = ["en", "vi"];

  let targetCourses, targetLangs;

  if (opts.all) {
    targetCourses = courses;
    targetLangs = langs;
  } else if (opts.course && opts.lang) {
    targetCourses = [opts.course];
    targetLangs = [opts.lang];
  } else if (opts.lang) {
    targetCourses = courses;
    targetLangs = [opts.lang];
  } else if (opts.course) {
    targetCourses = [opts.course];
    targetLangs = ["en"];
  } else {
    console.error(
      "Usage: node generate-scripts.js --course <id> --lang <en|vi>"
    );
    console.error("       node generate-scripts.js --lang <en|vi>");
    console.error("       node generate-scripts.js --all");
    process.exit(1);
  }

  console.log("=== Teaching Script Generator ===");
  for (const lang of targetLangs) {
    console.log(`\nLanguage: ${lang}`);
    for (const courseId of targetCourses) {
      generateCourseScripts(courseId, lang);
    }
  }
  console.log("\nDone!");
}

main();
