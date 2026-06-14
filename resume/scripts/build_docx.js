// Render a resume JSON into an editable Word .docx (docx-js).
//   node build_docx.js <resume.json> [output.docx]
// Same JSON + markup as build_pdf.py: **bold** and [[highlight]] (accent color).
// Requires the `docx` package: run `npm install docx` in a working dir first.
const fs = require("fs");
const path = require("path");
// Resolve `docx` from this script's dir OR the working dir's node_modules
// (a local `npm install docx` in the cwd is the common setup).
let docx;
try { docx = require("docx"); }
catch (e) { docx = require(path.join(process.cwd(), "node_modules", "docx")); }
const {
  Document, Packer, Paragraph, TextRun, AlignmentType, LevelFormat,
  TabStopType, BorderStyle, HeadingLevel,
} = docx;

const src = process.argv[2] || "resume.json";
const d = JSON.parse(fs.readFileSync(src, "utf-8"));
const out = process.argv[3] || src.replace(/\.[^.]+$/, "") + ".docx";

const lang = d.lang || "zh";
const th = d.theme || {};
const ACCENT = (th.accent || "#1F5C73").replace("#", "");
const INK = (th.ink || "#1F2A33").replace("#", "");
const MUTED = (th.muted || "#67767F").replace("#", "");
const RIGHT = 9746;                 // content width @ A4, 0.75" margins
const FONT = lang === "zh" ? "微软雅黑" : "Calibri";
const SEP = lang === "zh" ? "　·　" : "  ·  ";

// ---- markup -> runs: **bold**, [[highlight]] ----
const mk = (text, opt) => new TextRun({ text, size: 19, color: INK, font: FONT, ...opt });
function runs(s, base = {}) {
  const out = [];
  const re = /(\[\[.+?\]\]|\*\*.+?\*\*)/g;
  let last = 0, m;
  while ((m = re.exec(s)) !== null) {
    if (m.index > last) out.push(mk(s.slice(last, m.index), base));
    const t = m[0];
    if (t.startsWith("[[")) out.push(mk(t.slice(2, -2), { bold: true, color: ACCENT }));
    else out.push(mk(t.slice(2, -2), { bold: true }));
    last = re.lastIndex;
  }
  if (last < s.length) out.push(mk(s.slice(last), base));
  return out;
}

const sec = (t) => new Paragraph({
  spacing: { before: 240, after: 100 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "D5DEE3", space: 2 } },
  children: [new TextRun({ text: t, bold: true, size: 25, color: ACCENT, font: FONT })],
});
const entry = (left, date) => new Paragraph({
  spacing: { before: 140, after: 20 },
  tabStops: [{ type: TabStopType.RIGHT, position: RIGHT }],
  children: [...left, new TextRun({ text: "\t" + (date || ""), color: MUTED, size: 18, font: FONT })],
});
const sub = (t) => new Paragraph({
  spacing: { before: 80, after: 20 },
  children: [new TextRun({ text: t, bold: true, color: ACCENT, size: 19, font: FONT })],
});
const note = (t) => new Paragraph({
  spacing: { after: 40 },
  children: [new TextRun({ text: t, italics: true, color: MUTED, size: 18, font: FONT })],
});
const bul = (s) => new Paragraph({
  numbering: { reference: "bullets", level: 0 },
  spacing: { after: 60, line: 300 },
  children: runs(s),
});
const co = (text) => new TextRun({ text, bold: true, color: ACCENT, size: 19, font: FONT });
const plain = (text) => new TextRun({ text, size: 19, color: INK, font: FONT });
const skill = (k, v) => new Paragraph({
  spacing: { after: 50, line: 290 },
  tabStops: [{ type: TabStopType.LEFT, position: 1500 }],
  indent: { left: 1500, hanging: 1500 },
  children: [new TextRun({ text: k + "\t", bold: true, color: ACCENT, size: 19, font: FONT }),
             ...runs(v)],
});

const LBL = lang === "zh"
  ? { summary: "个人简介", skills: "核心技能", experience: "工作经历", education: "教育背景" }
  : { summary: "Summary", skills: "Core Skills", experience: "Experience", education: "Education" };

const children = [];
children.push(new Paragraph({ spacing: { after: 20 },
  children: [new TextRun({ text: d.name || "", bold: true, size: 40, color: INK, font: FONT })] }));
if (d.title) children.push(new Paragraph({ spacing: { after: 40 },
  children: [new TextRun({ text: d.title, bold: true, size: 24, color: ACCENT, font: FONT })] }));
const c = d.contact || {};
const cparts = [];
if (c.location) cparts.push((lang === "zh" ? "期望城市：" : "") + c.location);
if (c.phone) cparts.push((lang === "zh" ? "电话：" : "") + c.phone);
if (c.email) cparts.push((lang === "zh" ? "邮箱：" : "") + c.email);
(c.links || []).forEach((x) => cparts.push(x));
children.push(new Paragraph({
  spacing: { after: 40 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: ACCENT, space: 4 } },
  children: [new TextRun({ text: cparts.join(SEP), size: 18, color: MUTED, font: FONT })],
}));

if (d.summary) { children.push(sec(LBL.summary));
  children.push(new Paragraph({ spacing: { after: 60, line: 300 }, children: runs(d.summary) })); }

if (d.skills) { children.push(sec(LBL.skills));
  d.skills.forEach((s) => children.push(skill(s.label, s.items))); }

if (d.experience) {
  children.push(sec(LBL.experience));
  d.experience.forEach((e) => {
    const head = [co(e.org)];
    if (e.tag) head.push(plain(e.tag));
    if (e.role) head.push(plain(SEP + e.role));
    children.push(entry(head, e.date));
    if (e.note) children.push(note(e.note));
    if (e.groups) e.groups.forEach((g) => { children.push(sub(g.label));
      (g.bullets || []).forEach((b) => children.push(bul(b))); });
    else (e.bullets || []).forEach((b) => children.push(bul(b)));
  });
}

if (d.education) {
  children.push(sec(LBL.education));
  d.education.forEach((ed) => {
    const left = [co(ed.org)];
    if (ed.detail) left.push(plain(SEP + ed.detail));
    children.push(entry(left, ed.date));
  });
}

const doc = new Document({
  styles: { default: { document: { run: { font: FONT, size: 19 } } } },
  numbering: { config: [{ reference: "bullets", levels: [{
    level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 360, hanging: 220 } } } }] }] },
  sections: [{ properties: { page: { margin: { top: 1080, right: 1080, bottom: 1080, left: 1080 } } },
    children }],
});

Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(out, buf); console.log("DOCX written: " + out); });
