/**
 * Graph Office Hours deck generator (config-driven template).
 *
 * Usage:  node build-deck.js <deck-config.js> <out.pptx>
 *   <deck-config.js> exports a `deck` object: { meta, slides:[...] }
 *   See deck-config.example.js for the shape and every slide type.
 *
 * Design system (palette, fonts, layout) is fixed here so every week's deck
 * looks identical to the reference in drafts/graph-office-hours/2026-09-08/.
 * Edit CONTENT in the config file, not the styling here.
 *
 * Rules baked in: Poppins everywhere, no italics, dark Graph-brand theme.
 * pptxgenjs preinstalled in the pptx skill sandbox; run `npm i pptxgenjs` only if require fails.
 */
const pptxgen = require("pptxgenjs");
const path = require("path");
const fs = require("fs");

// ---- palette (design/COLORS.md) ----
const BG = "0C0A1D", PANEL = "1B1733", PANEL2 = "221C3D";
const PURPLE = "6F4CFF", DEEPPUR = "5D3FE0", WHITE = "F8F6FF", MUTED = "A79FC9";
const TEAL = "00958B", MINT = "4BCA81", MUSTARD = "FF9E29", SUBBLUE = "3289C8",
      BLUE = "679FEE", MAGENTA = "9C0997";
const NAMED = { PURPLE, DEEPPUR, TEAL, MINT, MUSTARD, SUBBLUE, BLUE, MAGENTA, WHITE };
// rotation used for agenda dots and default per-slide accents
const CYCLE = [PURPLE, TEAL, SUBBLUE, MUSTARD, MAGENTA, DEEPPUR, BLUE, MINT, WHITE];
const col = (c, i) => c ? (NAMED[c] || c) : CYCLE[i % CYCLE.length];

const FONT = "Poppins";
const W = 13.333, H = 7.5, M = 0.6;

const cfgPath = process.argv[2];
const out = process.argv[3] || "graph-office-hours.pptx";
const cfgDir = path.dirname(path.resolve(cfgPath));
const { deck } = require(path.resolve(cfgPath));
// resolve asset paths (e.g. meta.logo) relative to the config file, or absolute
const asset = pth => !pth ? null : (path.isAbsolute(pth) ? pth : path.resolve(cfgDir, pth));

const p = new pptxgen();
p.layout = "LAYOUT_WIDE";
p.author = "The Graph Foundation";
p.title = (deck.meta && deck.meta.title) || "Graph Office Hours";

// ---------- helpers ----------
const bg = s => { s.background = { color: BG }; };
function dot(s, x, y, d, fill, label, tcol) {
  s.addShape(p.ShapeType.ellipse, { x, y, w: d, h: d, fill: { color: fill } });
  if (label != null) s.addText(String(label), { x, y, w: d, h: d, isTextBox: true, align: "center", valign: "middle", fontFace: FONT, fontSize: 13, bold: true, color: tcol || WHITE, margin: 0 });
}
const chipW = t => 0.3 + t.length * 0.093;
function chip(s, x, y, text, color) {
  const w = chipW(text);
  s.addShape(p.ShapeType.roundRect, { x, y, w, h: 0.34, rectRadius: 0.17, fill: { color: PANEL2 }, line: { color, width: 1 } });
  s.addText(text, { x, y, w, h: 0.34, isTextBox: true, align: "center", valign: "middle", fontFace: FONT, fontSize: 11, bold: true, color, margin: 0 });
  return w;
}
const pageTitle = (s, t, y = 0.55) => s.addText(t, { x: M, y, w: W - 2 * M, h: 0.8, isTextBox: true, fontFace: FONT, fontSize: 34, bold: true, color: WHITE, margin: 0 });
const subTitle = (s, t, y = 1.35) => s.addText(t, { x: M, y, w: W - 2 * M, h: 0.5, isTextBox: true, fontFace: FONT, fontSize: 18, color: MUTED, margin: 0 });
function footer(s, n) {
  const f = (deck.meta && deck.meta.footer) || "Graph Office Hours";
  s.addText(f, { x: M, y: H - 0.5, w: 6, h: 0.3, isTextBox: true, fontFace: FONT, fontSize: 9, color: MUTED, margin: 0 });
  s.addText(String(n), { x: W - M - 0.6, y: H - 0.5, w: 0.6, h: 0.3, isTextBox: true, align: "right", fontFace: FONT, fontSize: 9, color: MUTED, margin: 0 });
}
function bodyText(s, text, o) {
  // text: string or array of {text, bold, color, breakLine, paraSpaceAfter}
  s.addText(text, Object.assign({ isTextBox: true, fontFace: FONT, fontSize: 14, color: MUTED, valign: "top", lineSpacingMultiple: 1.13, margin: 0 }, o));
}

// ---------- slide renderers ----------
const R = {};

R.title = (s, c) => {
  s.addShape(p.ShapeType.ellipse, { x: 10.9, y: -2.1, w: 5.0, h: 5.0, fill: { color: PURPLE, transparency: 84 }, line: { type: "none" } });
  const logo = asset((deck.meta && deck.meta.logo) || c.logo);
  if (logo && fs.existsSync(logo)) s.addImage({ path: logo, x: M, y: 0.5, w: 0.62, h: 0.62 });
  const LW = 6.5;
  if (c.eyebrow) s.addText(c.eyebrow.toUpperCase(), { x: M, y: 1.25, w: LW, h: 0.35, isTextBox: true, fontFace: FONT, fontSize: 13, bold: true, color: PURPLE, charSpacing: 3, margin: 0 });
  s.addText(c.title, { x: M, y: 1.65, w: LW + 0.4, h: 1.9, isTextBox: true, fontFace: FONT, fontSize: 46, bold: true, color: WHITE, valign: "top", lineSpacingMultiple: 0.95, margin: 0 });
  const lines = [c.subtitle, c.ledBy, c.date, c.timeLoc].filter(Boolean);
  let yy = 3.5;
  if (c.subtitle) { s.addText(c.subtitle, { x: M, y: yy, w: LW, h: 0.5, isTextBox: true, fontFace: FONT, fontSize: 19, color: MUTED, margin: 0 }); yy += 0.65; }
  const meta = [c.ledBy, c.date, c.timeLoc].filter(Boolean).map((t, i, a) => ({ text: t, options: { breakLine: i < a.length - 1 } }));
  if (meta.length) s.addText(meta, { x: M, y: yy, w: LW, h: 1.1, isTextBox: true, fontFace: FONT, fontSize: 16, bold: true, color: WHITE, lineSpacingMultiple: 1.15, margin: 0 });
  // agenda panel
  const items = c.agenda || [];
  const px = 7.55, pw = W - M - px, py = 1.15, ph = 5.55;
  s.addShape(p.ShapeType.roundRect, { x: px, y: py, w: pw, h: ph, rectRadius: 0.12, fill: { color: PANEL }, line: { type: "none" } });
  s.addText("TODAY", { x: px + 0.4, y: py + 0.32, w: pw - 0.8, h: 0.3, isTextBox: true, fontFace: FONT, fontSize: 12, bold: true, color: MUTED, charSpacing: 3, margin: 0 });
  const rowTop = py + 0.85, rowH = (ph - 1.15) / Math.max(items.length, 1);
  items.forEach((it, i) => {
    const cy = rowTop + i * rowH, c1 = col(it.color, i);
    dot(s, px + 0.4, cy + (rowH - 0.32) / 2, 0.32, c1, `${i + 1}`, c1 === WHITE ? BG : WHITE);
    s.addText(it.label || it, { x: px + 0.9, y: cy, w: pw - 1.2, h: rowH, isTextBox: true, fontFace: FONT, fontSize: 13.5, bold: true, color: WHITE, valign: "middle", margin: 0 });
  });
};

R.team = (s, c) => {
  pageTitle(s, c.title);
  if (c.subtitle) subTitle(s, c.subtitle);
  const ppl = c.people || [];
  const y = 2.35, gap = 0.3, n = ppl.length, cw = (W - 2 * M - gap * (n - 1)) / n, ch = 3.7;
  ppl.forEach((pp, i) => {
    const x = M + i * (cw + gap), c1 = col(pp.color, i);
    s.addShape(p.ShapeType.roundRect, { x, y, w: cw, h: ch, rectRadius: 0.1, fill: { color: PANEL }, line: { type: "none" } });
    const av = 1.0, ax = x + (cw - av) / 2;
    s.addShape(p.ShapeType.ellipse, { x: ax, y: y + 0.4, w: av, h: av, fill: { color: c1 } });
    s.addText((pp.initial || pp.name[0]), { x: ax, y: y + 0.4, w: av, h: av, isTextBox: true, align: "center", valign: "middle", fontFace: FONT, fontSize: 34, bold: true, color: WHITE, margin: 0 });
    s.addText(pp.name, { x: x + 0.12, y: y + 1.6, w: cw - 0.24, h: 0.5, isTextBox: true, align: "center", fontFace: FONT, fontSize: 20, bold: true, color: WHITE, margin: 0 });
    s.addText(pp.role, { x: x + 0.12, y: y + 2.15, w: cw - 0.24, h: 1.2, isTextBox: true, align: "center", fontFace: FONT, fontSize: 14, color: MUTED, valign: "top", lineSpacingMultiple: 1.1, margin: 0 });
  });
};

// cards: 3 or 4 numbered cards; optional chip, subtitle, bottom note bar
R.cards = (s, c) => {
  pageTitle(s, c.title);
  if (c.chip) chip(s, M, 1.42, c.chip, col(c.chipColor, 0));
  if (c.subtitle && !c.chip) subTitle(s, c.subtitle);
  if (c.subtitle && c.chip) s.addText(c.subtitle, { x: M + chipW(c.chip) + 0.25, y: 1.4, w: W - 2 * M - chipW(c.chip) - 0.25, h: 0.4, isTextBox: true, fontFace: FONT, fontSize: 16, color: MUTED, valign: "middle", margin: 0 });
  const cards = c.cards || [];
  const nn = cards.length, gap = 0.3, cw = (W - 2 * M - gap * (nn - 1)) / nn;
  const y = 2.15, ch = c.note ? 3.35 : 4.2, small = nn >= 4;
  cards.forEach((b, i) => {
    const x = M + i * (cw + gap), c1 = col(b.color, i);
    s.addShape(p.ShapeType.roundRect, { x, y, w: cw, h: ch, rectRadius: 0.1, fill: { color: PANEL }, line: { type: "none" } });
    dot(s, x + 0.3, y + 0.32, 0.4, c1, `${i + 1}`);
    s.addText(b.heading, { x: x + 0.3, y: y + 0.9, w: cw - 0.6, h: 0.8, isTextBox: true, fontFace: FONT, fontSize: small ? 18 : 19, bold: true, color: WHITE, valign: "top", margin: 0 });
    bodyText(s, b.body, { x: x + 0.3, y: y + 1.55, w: cw - 0.6, h: ch - 1.75, fontSize: small ? 13 : 14.5 });
  });
  if (c.note) noteBar(s, c.note);
};

function noteBar(s, note) {
  s.addShape(p.ShapeType.roundRect, { x: M, y: 5.75, w: W - 2 * M, h: 0.85, rectRadius: 0.1, fill: { color: PANEL2 }, line: { type: "none" } });
  if (typeof note === "string") s.addText(note, { x: M + 0.35, y: 5.75, w: W - 2 * M - 0.7, h: 0.85, isTextBox: true, fontFace: FONT, fontSize: 13, color: MUTED, valign: "middle", margin: 0 });
  else s.addText([{ text: note.label + "  ", options: { bold: true, color: col(note.color, 0) } }, { text: note.body, options: { color: WHITE } }], { x: M + 0.35, y: 5.75, w: W - 2 * M - 0.7, h: 0.85, isTextBox: true, fontFace: FONT, fontSize: 15, valign: "middle", margin: 0 });
}

// twoCol: two panels each with a heading + bullets
R.twoCol = (s, c) => {
  pageTitle(s, c.title);
  if (c.chip) { const w0 = chip(s, M, 1.42, c.chip, col(c.chipColor, 4)); if (c.subtitle) s.addText(c.subtitle, { x: M + w0 + 0.25, y: 1.4, w: W - 2 * M - w0 - 0.25, h: 0.4, isTextBox: true, fontFace: FONT, fontSize: 16, color: MUTED, valign: "middle", margin: 0 }); }
  else if (c.subtitle) subTitle(s, c.subtitle);
  const y = 2.15, gap = 0.4, cw = (W - 2 * M - gap) / 2, ch = 4.25;
  [c.left, c.right].forEach((colm, i) => {
    const x = M + i * (cw + gap);
    s.addShape(p.ShapeType.roundRect, { x, y, w: cw, h: ch, rectRadius: 0.1, fill: { color: i ? PANEL2 : PANEL }, line: { type: "none" } });
    s.addText(colm.heading, { x: x + 0.3, y: y + 0.28, w: cw - 0.6, h: 0.45, isTextBox: true, fontFace: FONT, fontSize: 18, bold: true, color: col(colm.color, i ? 0 : 4), margin: 0 });
    const runs = colm.bullets.map((b, j) => ({ text: b, options: { bullet: { indent: 18 }, breakLine: true, paraSpaceAfter: j < colm.bullets.length - 1 ? 10 : 0 } }));
    s.addText(runs, { x: x + 0.3, y: y + 0.85, w: cw - 0.6, h: ch - 1.15, isTextBox: true, fontFace: FONT, fontSize: 14.5, color: WHITE, valign: "top", lineSpacingMultiple: 1.1, margin: 0 });
  });
};

// statCards: left column of 1-2 stat cards, right column of 2-3 text cards
R.statCards = (s, c) => {
  pageTitle(s, c.title);
  if (c.chip) { const w0 = chip(s, M, 1.42, c.chip, col(c.chipColor, 7)); if (c.subtitle) s.addText(c.subtitle, { x: M + w0 + 0.25, y: 1.4, w: W - 2 * M - w0 - 0.25, h: 0.4, isTextBox: true, fontFace: FONT, fontSize: 16, color: MUTED, valign: "middle", margin: 0 }); }
  const y = 2.15, ch = 4.25;
  const stats = c.leftStats || [], rc = c.rightCards || [];
  const lw = stats.length === 1 ? 4.7 : 4.3, gap = 0.4;
  if (stats.length === 1) {
    const st = stats[0], c1 = col(st.color, 3);
    s.addShape(p.ShapeType.roundRect, { x: M, y, w: lw, h: ch, rectRadius: 0.1, fill: { color: PANEL }, line: { type: "none" } });
    s.addText(st.big, { x: M + 0.3, y: y + 0.28, w: lw - 0.6, h: 1.3, isTextBox: true, fontFace: FONT, fontSize: 72, bold: true, color: c1, valign: "top", margin: 0 });
    if (st.label) s.addText(st.label, { x: M + 0.3, y: y + 1.65, w: lw - 0.6, h: 1.0, isTextBox: true, fontFace: FONT, fontSize: 15, color: WHITE, valign: "top", lineSpacingMultiple: 1.12, margin: 0 });
    if (st.sublines) {
      const runs = [];
      st.sublines.forEach((sl, j) => { runs.push({ text: sl[0], options: { bold: true, color: WHITE } }); runs.push({ text: "  " + sl[1], options: { color: MUTED, breakLine: true, paraSpaceAfter: j < st.sublines.length - 1 ? 7 : 0 } }); });
      s.addText(runs, { x: M + 0.3, y: y + 2.75, w: lw - 0.6, h: 1.4, isTextBox: true, fontFace: FONT, fontSize: 14, valign: "top", margin: 0 });
    }
  } else {
    const sh = (ch - 0.25) / stats.length;
    stats.forEach((st, i) => {
      const yy = y + i * (sh + 0.25), c1 = col(st.color, i);
      s.addShape(p.ShapeType.roundRect, { x: M, y: yy, w: lw, h: sh, rectRadius: 0.1, fill: { color: PANEL }, line: { type: "none" } });
      s.addText(st.big, { x: M + 0.35, y: yy + 0.2, w: lw - 0.7, h: 0.95, isTextBox: true, fontFace: FONT, fontSize: 48, bold: true, color: c1, valign: "middle", margin: 0 });
      s.addText(st.label, { x: M + 0.35, y: yy + 1.15, w: lw - 0.7, h: sh - 1.2, isTextBox: true, fontFace: FONT, fontSize: 15, color: WHITE, valign: "top", lineSpacingMultiple: 1.1, margin: 0 });
    });
  }
  const x2 = M + lw + gap, rw = W - M - x2, rgap = 0.2 + (rc.length === 2 ? 0.2 : 0), rh = (ch - rgap * (rc.length - 1)) / rc.length;
  rc.forEach((cd, i) => {
    const yy = y + i * (rh + rgap), c1 = col(cd.color, i);
    s.addShape(p.ShapeType.roundRect, { x: x2, y: yy, w: rw, h: rh, rectRadius: 0.1, fill: { color: PANEL2 }, line: { type: "none" } });
    if (cd.numbered) { dot(s, x2 + 0.3, yy + 0.3, 0.34, c1, `${i + 1}`); s.addText(cd.heading, { x: x2 + 0.82, y: yy + 0.26, w: rw - 1.1, h: 0.42, isTextBox: true, fontFace: FONT, fontSize: 16, bold: true, color: WHITE, valign: "middle", margin: 0 }); s.addText(cd.body, { x: x2 + 0.82, y: yy + 0.7, w: rw - 1.1, h: rh - 0.85, isTextBox: true, fontFace: FONT, fontSize: 13, color: MUTED, valign: "top", lineSpacingMultiple: 1.1, margin: 0 }); }
    else { s.addText(cd.heading, { x: x2 + 0.3, y: yy + 0.22, w: rw - 0.6, h: 0.4, isTextBox: true, fontFace: FONT, fontSize: 17, bold: true, color: c1, margin: 0 }); s.addText(cd.body, { x: x2 + 0.3, y: yy + 0.7, w: rw - 0.6, h: rh - 0.85, isTextBox: true, fontFace: FONT, fontSize: 14, color: WHITE, valign: "top", lineSpacingMultiple: 1.12, margin: 0 }); }
  });
};

// comingUp (chain-deals pattern): two context cards + a wide "coming up" card with dated rows
R.comingUp = (s, c) => {
  pageTitle(s, c.title);
  if (c.subtitle) subTitle(s, c.subtitle);
  const y = 2.1, gap = 0.35, cw = (W - 2 * M - gap) / 2, ch = 1.5;
  (c.contextCards || []).forEach((b, i) => {
    const x = M + i * (cw + gap), c1 = col(b.color, i);
    s.addShape(p.ShapeType.roundRect, { x, y, w: cw, h: ch, rectRadius: 0.1, fill: { color: PANEL }, line: { type: "none" } });
    s.addShape(p.ShapeType.ellipse, { x: x + 0.3, y: y + 0.28, w: 0.34, h: 0.34, fill: { color: c1 } });
    s.addText(b.heading, { x: x + 0.82, y: y + 0.24, w: cw - 1.1, h: 0.45, isTextBox: true, fontFace: FONT, fontSize: 18, bold: true, color: WHITE, valign: "middle", margin: 0 });
    s.addText(b.body, { x: x + 0.3, y: y + 0.78, w: cw - 0.6, h: 0.65, isTextBox: true, fontFace: FONT, fontSize: 13.5, color: MUTED, valign: "top", lineSpacingMultiple: 1.1, margin: 0 });
  });
  const cy = y + ch + 0.3, chh = 2.75;
  s.addShape(p.ShapeType.roundRect, { x: M, y: cy, w: W - 2 * M, h: chh, rectRadius: 0.1, fill: { color: PANEL2 }, line: { type: "none" } });
  s.addText(c.comingUpHeading || "Coming up", { x: M + 0.35, y: cy + 0.25, w: 6, h: 0.45, isTextBox: true, fontFace: FONT, fontSize: 18, bold: true, color: MINT, margin: 0 });
  const rows = c.comingUpRows || [], cardBottom = cy + chh;
  const rTop = cy + 0.85, noteH = c.note ? 0.5 : 0.15;
  const rH = (cardBottom - rTop - noteH) / Math.max(rows.length, 1);
  rows.forEach((r, i) => {
    const ry = rTop + i * rH, mid = ry + rH / 2, c1 = col(r.color, i + 6);
    s.addShape(p.ShapeType.ellipse, { x: M + 0.35, y: mid - 0.1, w: 0.2, h: 0.2, fill: { color: c1 } });
    s.addText(r.text, { x: M + 0.72, y: ry, w: 7.7, h: rH, isTextBox: true, fontFace: FONT, fontSize: 16, bold: true, color: WHITE, valign: "middle", margin: 0 });
    if (r.chip) chip(s, W - M - 0.35 - chipW(r.chip), mid - 0.17, r.chip, c1);
  });
  if (c.note) s.addText(c.note, { x: M + 0.35, y: cardBottom - noteH, w: W - 2 * M - 0.7, h: noteH, isTextBox: true, fontFace: FONT, fontSize: 12.5, color: MUTED, valign: "middle", margin: 0 });
};

// closing slide
R.closing = (s, c) => {
  s.addShape(p.ShapeType.ellipse, { x: -1.7, y: 4.4, w: 5.4, h: 5.4, fill: { color: PURPLE, transparency: 82 }, line: { type: "none" } });
  s.addShape(p.ShapeType.ellipse, { x: 10.2, y: -1.9, w: 4.6, h: 4.6, fill: { color: TEAL, transparency: 84 }, line: { type: "none" } });
  s.addText(c.title, { x: M, y: 2.0, w: 11, h: 1.1, isTextBox: true, fontFace: FONT, fontSize: 52, bold: true, color: WHITE, margin: 0 });
  if (c.subtitle) s.addText(c.subtitle, { x: M, y: 3.15, w: 11, h: 0.6, isTextBox: true, fontFace: FONT, fontSize: 20, color: MUTED, margin: 0 });
  const runs = [];
  (c.sections || []).forEach(sec => {
    runs.push({ text: sec.heading, options: { bold: true, color: col(sec.color, 0), breakLine: true, paraSpaceAfter: 6 } });
    (sec.lines || []).forEach((ln, j) => runs.push({ text: ln, options: { color: WHITE, breakLine: true } }));
  });
  if (runs.length) s.addText(runs, { x: M, y: 4.4, w: 11, h: 1.6, isTextBox: true, fontFace: FONT, fontSize: 16, lineSpacingMultiple: 1.25, margin: 0 });
};

// ---------- build ----------
let num = 0;
(deck.slides || []).forEach(sl => {
  const s = p.addSlide(); bg(s);
  const fn = R[sl.type];
  if (!fn) throw new Error("Unknown slide type: " + sl.type);
  fn(s, sl);
  if (sl.type !== "title" && sl.footer !== false) { num++; footer(s, num); }
  if (sl.notes) s.addNotes(sl.notes);
});

p.writeFile({ fileName: out }).then(f => console.log("WROTE " + f));
