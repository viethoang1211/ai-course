#!/usr/bin/env node
/**
 * generate-slides.js — Reads JSON course-data files and produces .pptx slide
 * decks using theme.js layouts.
 *
 * Usage:
 *   node generate-slides.js --course ai-evolution-learn --lang en
 *   node generate-slides.js --lang en          # all courses, one language
 *   node generate-slides.js --all              # all courses, both languages
 */

const pptxgen = require("pptxgenjs");
const fs = require("fs");
const path = require("path");
const { C, ACCENT, FONT_HEAD, FONT_BODY, applyLayout, iconToBase64Png } = require("./theme");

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

// ===== Icon Registry =====
// Lazy-loaded icon cache: maps icon name → base64 PNG string
const iconCache = {};

async function resolveIcon(iconName, accentColor) {
  if (!iconName) return null;
  const key = `${iconName}__${accentColor}`;
  if (iconCache[key]) return iconCache[key];

  // Dynamically require react-icons/fa
  try {
    const fa = require("react-icons/fa");
    const componentName = iconName.startsWith("Fa") ? iconName : "Fa" + iconName.charAt(0).toUpperCase() + iconName.slice(1);
    const IconComp = fa[componentName];
    if (!IconComp) return null;
    const data = await iconToBase64Png(IconComp, "#" + accentColor);
    iconCache[key] = data;
    return data;
  } catch {
    return null;
  }
}

// ===== Visual Resolver =====
async function resolveVisual(visual, courseId, accentColor) {
  if (!visual || !visual.ref) return null;

  if (visual.type === "icon") {
    return resolveIcon(visual.ref, accentColor);
  }

  // diagram or image — look for file on disk
  // Check in the course's diagrams folder or root diagrams
  const possiblePaths = [
    path.join(__dirname, "..", courseId, "diagrams", visual.ref),
    path.join(__dirname, "..", "ai-evolution-learn", "diagrams", visual.ref),
  ];

  for (const p of possiblePaths) {
    if (fs.existsSync(p)) {
      const buf = fs.readFileSync(p);
      return "image/png;base64," + buf.toString("base64");
    }
  }
  return null;
}

// ===== Main Generation =====
async function generateCourse(courseId, lang) {
  const dataPath = path.join(__dirname, "course-data", lang, `${courseId}.json`);
  if (!fs.existsSync(dataPath)) {
    console.error(`  ✗ Data file not found: ${dataPath}`);
    return;
  }

  const course = JSON.parse(fs.readFileSync(dataPath, "utf-8"));
  const accent = ACCENT[courseId] || "06B6D4";
  const outDir = path.join(__dirname, lang, courseId);
  fs.mkdirSync(outDir, { recursive: true });

  console.log(`  Generating ${lang}/${courseId} (${course.modules.length} modules)...`);

  for (const mod of course.modules) {
    const pres = new pptxgen();
    pres.layout = "LAYOUT_16x9";
    pres.author = course.courseName || courseId;
    pres.title = `${mod.moduleTitle} — ${course.courseName || courseId}`;

    for (const slideData of mod.slides) {
      const slide = pres.addSlide();

      // Resolve icon for title slides
      if (slideData.type === "title" && !slideData.icon) {
        slideData.icon = await resolveIcon("Brain", accent);
      }

      // Resolve visuals for concept slides
      if (slideData.content && slideData.content.visual) {
        slideData.resolvedVisual = await resolveVisual(
          slideData.content.visual,
          courseId,
          accent
        );
      }

      applyLayout(slide, pres, slideData, accent);
    }

    const filename = `module-${mod.moduleNumber}-${mod.moduleSlug}.pptx`;
    const outPath = path.join(outDir, filename);
    await pres.writeFile({ fileName: outPath });
    console.log(`    ✓ ${filename} (${mod.slides.length} slides)`);
  }
}

async function main() {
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
    console.error("Usage: node generate-slides.js --course <id> --lang <en|vi>");
    console.error("       node generate-slides.js --lang <en|vi>");
    console.error("       node generate-slides.js --all");
    process.exit(1);
  }

  console.log("=== Slide Generator ===");
  for (const lang of targetLangs) {
    console.log(`\nLanguage: ${lang}`);
    for (const courseId of targetCourses) {
      await generateCourse(courseId, lang);
    }
  }
  console.log("\nDone!");
}

main().catch((err) => {
  console.error("Fatal error:", err);
  process.exit(1);
});
