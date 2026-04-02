/**
 * theme.js — Shared dark-tech design system for AI course slide generation.
 *
 * Exports: colors, fonts, course accent map, icon helpers, and 7 slide type
 * layout functions (title, agenda, concept, code, comparison, demo, summary).
 */

const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");

// ===== Color Palette =====
const C = {
  navy: "0F172A",
  darkSlate: "1E293B",
  slate: "334155",
  muted: "94A3B8",
  light: "E2E8F0",
  offWhite: "F8FAFC",
  white: "FFFFFF",
};

const ACCENT = {
  "ai-evolution-learn": "06B6D4",
  "ai-testing-learn": "10B981",
  "ai-devtools-learn": "8B5CF6",
  "ai-chatbot-learn": "F59E0B",
  "ai-automation-learn": "F43F5E",
  "ai-devops-learn": "14B8A6",
};

const FONT_HEAD = "Trebuchet MS";
const FONT_BODY = "Calibri";

// ===== Icon Helpers =====
function renderIconSvg(IconComponent, color, size = 256) {
  return ReactDOMServer.renderToStaticMarkup(
    React.createElement(IconComponent, { color, size: String(size) })
  );
}

async function iconToBase64Png(IconComponent, color, size = 256) {
  const svg = renderIconSvg(IconComponent, color, size);
  const pngBuffer = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + pngBuffer.toString("base64");
}

// ===== Common Helpers =====
const mkShadow = () => ({
  type: "outer",
  blur: 6,
  offset: 2,
  angle: 135,
  color: "000000",
  opacity: 0.12,
});

function accentBar(slide, pres, accent) {
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0,
    y: 0,
    w: 10,
    h: 0.06,
    fill: { color: accent },
  });
}

// ===== Slide Type: TITLE =====
function layoutTitle(slide, pres, data, accent) {
  slide.background = { color: C.navy };
  accentBar(slide, pres, accent);

  // Icon (if provided)
  if (data.icon) {
    slide.addImage({ data: data.icon, x: 4.5, y: 0.7, w: 1.0, h: 1.0 });
  }

  // Course name
  slide.addText(data.content.subtitle || "", {
    x: 0.5, y: 1.8, w: 9, h: 0.5,
    fontSize: 18, fontFace: FONT_BODY,
    color: accent, align: "center",
  });

  // Module title
  slide.addText(data.title, {
    x: 0.5, y: 2.25, w: 9, h: 0.9,
    fontSize: 38, fontFace: FONT_HEAD,
    color: C.white, bold: true, align: "center",
  });

  // Tagline
  if (data.content.tagline) {
    slide.addShape(pres.shapes.LINE, {
      x: 3.5, y: 3.35, w: 3, h: 0,
      line: { color: C.slate, width: 1 },
    });
    slide.addText(data.content.tagline, {
      x: 0.5, y: 3.55, w: 9, h: 0.5,
      fontSize: 16, fontFace: FONT_BODY,
      color: C.muted, align: "center",
    });
  }
}

// ===== Slide Type: AGENDA =====
function layoutAgenda(slide, pres, data, accent) {
  slide.background = { color: C.navy };
  accentBar(slide, pres, accent);

  slide.addText(data.title || "Agenda", {
    x: 0.6, y: 0.25, w: 9, h: 0.7,
    fontSize: 30, fontFace: FONT_HEAD,
    color: C.white, bold: true,
  });

  const items = data.content.items || [];
  const startY = 1.15;
  const rowH = 0.65;

  items.forEach((item, i) => {
    const y = startY + i * rowH;

    // Number badge
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.6, y, w: 0.55, h: 0.5,
      fill: { color: accent },
      rectRadius: 0.05,
    });
    slide.addText(item.number || String(i + 1).padStart(2, "0"), {
      x: 0.6, y, w: 0.55, h: 0.5,
      fontSize: 16, fontFace: FONT_HEAD,
      color: C.white, bold: true, align: "center", valign: "middle",
    });

    // Label
    slide.addText(item.label, {
      x: 1.35, y, w: 7.5, h: 0.5,
      fontSize: 22, fontFace: FONT_BODY,
      color: C.light, valign: "middle",
    });
  });
}

// ===== Slide Type: CONCEPT =====
function layoutConcept(slide, pres, data, accent) {
  slide.background = { color: C.navy };
  accentBar(slide, pres, accent);

  // Heading
  slide.addText(data.title, {
    x: 0.6, y: 0.25, w: 9, h: 0.7,
    fontSize: 28, fontFace: FONT_HEAD,
    color: C.white, bold: true,
  });

  // Left column: bullets
  const bullets = data.content.bullets || [];
  const bulletRows = bullets.map((b) => ({
    text: b,
    options: {
      fontSize: 20,
      fontFace: FONT_BODY,
      color: C.light,
      bullet: { type: "number", style: "arabicPeriod" },
      paraSpaceAfter: 8,
    },
  }));

  const hasVisual = data.content.visual && data.content.visual.ref;
  const textW = hasVisual ? 5.2 : 8.8;

  slide.addText(bulletRows, {
    x: 0.6, y: 1.15, w: textW, h: 3.5,
    valign: "top",
  });

  // Right visual (icon or diagram)
  if (hasVisual && data.content.visual.type === "icon" && data.resolvedVisual) {
    slide.addImage({
      data: data.resolvedVisual,
      x: 6.5, y: 1.5, w: 2.5, h: 2.5,
    });
  } else if (hasVisual && data.resolvedVisual) {
    // diagram or image
    slide.addImage({
      data: data.resolvedVisual,
      x: 6.2, y: 1.2, w: 3.3, h: 3.3,
      sizing: { type: "contain", w: 3.3, h: 3.3 },
    });
  }

  // Key point callout
  if (data.content.keyPoint) {
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.6, y: 4.7, w: 8.8, h: 0.55,
      fill: { color: C.darkSlate },
      rectRadius: 0.05,
    });
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.6, y: 4.7, w: 0.06, h: 0.55,
      fill: { color: accent },
    });
    slide.addText("💡 " + data.content.keyPoint, {
      x: 0.85, y: 4.7, w: 8.35, h: 0.55,
      fontSize: 16, fontFace: FONT_BODY,
      color: C.offWhite, valign: "middle",
    });
  }
}

// ===== Slide Type: CODE =====
function layoutCode(slide, pres, data, accent) {
  slide.background = { color: C.navy };
  accentBar(slide, pres, accent);

  // Heading
  slide.addText(data.title, {
    x: 0.6, y: 0.25, w: 9, h: 0.6,
    fontSize: 26, fontFace: FONT_HEAD,
    color: C.white, bold: true,
  });

  // Filename badge
  if (data.content.filename) {
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.6, y: 0.95, w: 8.8, h: 0.4,
      fill: { color: "0D1117" },
      rectRadius: 0.05,
    });
    slide.addText("📄 " + data.content.filename, {
      x: 0.8, y: 0.95, w: 8.4, h: 0.4,
      fontSize: 13, fontFace: "Consolas",
      color: C.muted, valign: "middle",
    });
  }

  // Code block
  const codeY = data.content.filename ? 1.45 : 1.05;
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.6, y: codeY, w: 8.8, h: 3.0,
    fill: { color: C.darkSlate },
    rectRadius: 0.05,
  });
  slide.addText(data.content.snippet || "", {
    x: 0.8, y: codeY + 0.1, w: 8.4, h: 2.8,
    fontSize: 14, fontFace: "Consolas",
    color: C.light, valign: "top",
    lineSpacingMultiple: 1.15,
  });

  // Annotations
  const annotations = data.content.annotations || [];
  if (annotations.length > 0) {
    const annY = codeY + 3.15;
    annotations.forEach((ann, i) => {
      slide.addText("→ " + ann, {
        x: 0.8, y: annY + i * 0.4, w: 8.4, h: 0.38,
        fontSize: 15, fontFace: FONT_BODY,
        color: accent,
      });
    });
  }
}

// ===== Slide Type: COMPARISON =====
function layoutComparison(slide, pres, data, accent) {
  slide.background = { color: C.navy };
  accentBar(slide, pres, accent);

  // Heading
  slide.addText(data.title, {
    x: 0.6, y: 0.25, w: 9, h: 0.7,
    fontSize: 28, fontFace: FONT_HEAD,
    color: C.white, bold: true,
  });

  // Left column
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.5, y: 1.15, w: 4.25, h: 3.5,
    fill: { color: C.darkSlate },
    rectRadius: 0.08,
  });
  slide.addText(data.content.leftTitle || "Before", {
    x: 0.5, y: 1.15, w: 4.25, h: 0.55,
    fontSize: 20, fontFace: FONT_HEAD,
    color: "F87171", bold: true, align: "center", valign: "middle",
  });

  const leftItems = data.content.leftItems || [];
  const leftRows = leftItems.map((t) => ({
    text: "• " + t,
    options: {
      fontSize: 17, fontFace: FONT_BODY, color: C.light,
      paraSpaceAfter: 6,
    },
  }));
  slide.addText(leftRows, {
    x: 0.7, y: 1.75, w: 3.85, h: 2.7, valign: "top",
  });

  // Right column
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 5.25, y: 1.15, w: 4.25, h: 3.5,
    fill: { color: C.darkSlate },
    rectRadius: 0.08,
  });
  slide.addText(data.content.rightTitle || "After", {
    x: 5.25, y: 1.15, w: 4.25, h: 0.55,
    fontSize: 20, fontFace: FONT_HEAD,
    color: accent, bold: true, align: "center", valign: "middle",
  });

  const rightItems = data.content.rightItems || [];
  const rightRows = rightItems.map((t) => ({
    text: "✓ " + t,
    options: {
      fontSize: 17, fontFace: FONT_BODY, color: C.light,
      paraSpaceAfter: 6,
    },
  }));
  slide.addText(rightRows, {
    x: 5.45, y: 1.75, w: 3.85, h: 2.7, valign: "top",
  });

  // Verdict
  if (data.content.verdict) {
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.5, y: 4.8, w: 9, h: 0.45,
      fill: { color: accent, transparency: 85 },
      rectRadius: 0.05,
    });
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.5, y: 4.8, w: 0.06, h: 0.45,
      fill: { color: accent },
    });
    slide.addText(data.content.verdict, {
      x: 0.8, y: 4.8, w: 8.5, h: 0.45,
      fontSize: 16, fontFace: FONT_BODY, color: C.white,
      bold: true, valign: "middle",
    });
  }
}

// ===== Slide Type: DEMO =====
function layoutDemo(slide, pres, data, accent) {
  slide.background = { color: C.navy };
  accentBar(slide, pres, accent);

  slide.addText("🖥️  Live Demo", {
    x: 0.6, y: 0.25, w: 4, h: 0.6,
    fontSize: 26, fontFace: FONT_HEAD,
    color: accent, bold: true,
  });

  slide.addText(data.title, {
    x: 0.6, y: 0.8, w: 9, h: 0.5,
    fontSize: 22, fontFace: FONT_HEAD,
    color: C.white, bold: true,
  });

  // Terminal-style card
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.6, y: 1.5, w: 8.8, h: 3.3,
    fill: { color: "0D1117" },
    rectRadius: 0.08,
  });
  // Title bar dots
  slide.addShape(pres.shapes.OVAL, { x: 0.9, y: 1.65, w: 0.15, h: 0.15, fill: { color: "F43F5E" } });
  slide.addShape(pres.shapes.OVAL, { x: 1.15, y: 1.65, w: 0.15, h: 0.15, fill: { color: "F59E0B" } });
  slide.addShape(pres.shapes.OVAL, { x: 1.4, y: 1.65, w: 0.15, h: 0.15, fill: { color: "10B981" } });

  // File path
  if (data.content.filePath) {
    slide.addText("📁 " + data.content.filePath, {
      x: 1.7, y: 1.55, w: 7.3, h: 0.35,
      fontSize: 12, fontFace: "Consolas", color: C.muted,
    });
  }

  // Command
  if (data.content.command) {
    slide.addText("$ " + data.content.command, {
      x: 0.9, y: 2.1, w: 8.2, h: 0.45,
      fontSize: 16, fontFace: "Consolas",
      color: "4ADE80", bold: true,
    });
  }

  // Expected output
  if (data.content.expectedOutput) {
    slide.addShape(pres.shapes.LINE, {
      x: 0.9, y: 2.6, w: 8.2, h: 0,
      line: { color: C.slate, width: 0.5 },
    });
    slide.addText(data.content.expectedOutput, {
      x: 0.9, y: 2.75, w: 8.2, h: 1.8,
      fontSize: 13, fontFace: "Consolas",
      color: C.light, valign: "top",
      lineSpacingMultiple: 1.2,
    });
  }

  // Talking points
  const points = data.content.talkingPoints || [];
  if (points.length > 0) {
    const tpRows = points.map((p) => ({
      text: "▸ " + p,
      options: { fontSize: 15, fontFace: FONT_BODY, color: C.light, paraSpaceAfter: 4 },
    }));
    slide.addText(tpRows, { x: 0.6, y: 4.95, w: 8.8, h: 0.55 });
  }
}

// ===== Slide Type: SUMMARY =====
function layoutSummary(slide, pres, data, accent) {
  slide.background = { color: C.navy };
  accentBar(slide, pres, accent);

  slide.addText(data.title || "Key Takeaways", {
    x: 0.6, y: 0.25, w: 9, h: 0.7,
    fontSize: 28, fontFace: FONT_HEAD,
    color: C.white, bold: true,
  });

  const takeaways = data.content.takeaways || [];
  const startY = 1.15;
  const rowH = 0.6;

  takeaways.forEach((item, i) => {
    const y = startY + i * rowH;

    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.6, y, w: 8.8, h: 0.5,
      fill: { color: C.darkSlate },
      rectRadius: 0.05,
    });
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.6, y, w: 0.06, h: 0.5,
      fill: { color: accent },
    });
    slide.addText("✓ " + item.text, {
      x: 0.85, y, w: 8.35, h: 0.5,
      fontSize: 18, fontFace: FONT_BODY,
      color: C.light, valign: "middle",
    });
  });

  // Next module teaser
  if (data.content.nextModule) {
    const ny = startY + takeaways.length * rowH + 0.4;
    slide.addShape(pres.shapes.LINE, {
      x: 0.6, y: ny, w: 8.8, h: 0,
      line: { color: C.slate, width: 1 },
    });
    slide.addText("Next Up → " + data.content.nextModule.title, {
      x: 0.6, y: ny + 0.15, w: 8.8, h: 0.5,
      fontSize: 20, fontFace: FONT_HEAD,
      color: accent, bold: true,
    });
    if (data.content.nextModule.painPoint) {
      slide.addText(data.content.nextModule.painPoint, {
        x: 0.6, y: ny + 0.6, w: 8.8, h: 0.4,
        fontSize: 15, fontFace: FONT_BODY,
        color: C.muted, italic: true,
      });
    }
  }
}

// ===== Layout Dispatcher =====
const LAYOUTS = {
  title: layoutTitle,
  agenda: layoutAgenda,
  concept: layoutConcept,
  code: layoutCode,
  comparison: layoutComparison,
  demo: layoutDemo,
  summary: layoutSummary,
};

function applyLayout(slide, pres, slideData, accent) {
  const fn = LAYOUTS[slideData.type];
  if (!fn) throw new Error(`Unknown slide type: ${slideData.type}`);
  fn(slide, pres, slideData, accent);
}

module.exports = {
  C,
  ACCENT,
  FONT_HEAD,
  FONT_BODY,
  LAYOUTS,
  applyLayout,
  iconToBase64Png,
  renderIconSvg,
  mkShadow,
  accentBar,
};
