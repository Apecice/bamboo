---
name: resume
description: >-
  Generate a polished, recruiter-ready resume / CV as a PDF (final submission
  copy) and/or an editable Word .docx (master for further edits), from a single
  structured JSON file. Use this skill whenever the user wants to create, build,
  write, polish, restyle, translate, or update a resume, CV, 简历, or 履历 — for
  job applications, LinkedIn, Boss直聘, 智联, or recruiter submissions — even if
  they only paste raw career history and say "make me a resume" without naming a
  format. Also use it when iterating on an existing resume: tweaking wording,
  swapping metrics, adding a job, or producing a localized (Chinese / English)
  version. Handles Chinese text natively and applies privacy-conscious defaults.
---

# Resume builder

Turn a person's career history into a clean two-format resume: a **PDF** for
final submission (layout can't be accidentally broken by the recipient) and an
editable **.docx** master (the person tweaks it or imports it into job
platforms). Both render from the *same* `resume.json`, so content stays in sync
across formats and languages — that single source of truth is the whole point.

## Workflow

1. **Collect content into `resume.json`.** Start from a bundled example and
   replace the content: `assets/sample.en.json` (English) or `assets/sample.zh.json`
   (Chinese, demonstrates CJK), or `assets/template.json` for an empty skeleton.
   The schema and markup are below; `assets/resume.schema.json` is a JSON Schema
   you can reference for editor validation/autocomplete. If the user pasted raw
   history, structure it yourself and confirm anything ambiguous (target role,
   contact details, dates) rather than inventing it.
2. **Generate the formats the user wants** (default: both). Run from a directory
   where dependencies are available (see Dependencies):
   ```bash
   python3 <skill>/scripts/build_pdf.py  resume.json  out.pdf
   node    <skill>/scripts/build_docx.js resume.json  out.docx
   ```
3. **Show the result.** The Read tool needs poppler to render a PDF; if it's
   missing, rasterize with PyMuPDF instead and view that PNG:
   ```python
   import fitz
   d = fitz.open("out.pdf")
   for i in range(d.page_count): d[i].get_pixmap(dpi=125).save(f"p{i+1}.png")
   ```
   Verify it's clean (no overflow, dates aligned, metrics highlighted) before
   handing it over.

## resume.json schema

```jsonc
{
  "lang": "en",                    // "en" or "zh" (CJK); controls font + section labels
  "theme": { "accent": "#1F5C73" },// optional; ink/muted/line also overridable
  "name": "...", "title": "Target role / headline",
  "contact": { "location": "...", "phone": "...", "email": "...",
               "links": ["github.com/..."] },   // links optional
  "summary": "one paragraph",
  "skills":  [ { "label": "Languages", "items": "comma-separated competencies" } ],
  "experience": [
    { "org": "Company", "tag": " (Series B)", "role": "Title", "date": "03/2021 – Present",
      "note": "optional one-line product/context subtitle",
      "bullets": [ "achievement", "achievement" ] },

    // For one company spanning two roles/phases, use groups instead of bullets:
    { "org": "Company", "role": "Senior / Staff Engineer", "date": "2019 – 2023",
      "groups": [ { "label": "Staff Engineer (2021–2023)", "bullets": ["..."] },
                  { "label": "Senior Engineer (2019–2021)", "bullets": ["..."] } ] }
  ],
  "education": [ { "org": "University", "detail": "Major · Degree", "date": "..." } ]
}
```

Order `experience` and `education` newest-first; the renderer keeps each entry's
heading and bullets together across page breaks.

## Markup inside any text field

Both generators understand two inline markers, so emphasis renders identically
in PDF and Word:

- `**text**` → **bold** (use for the lead-in label of a bullet, e.g. the
  capability being described).
- `[[text]]` → **accent-colored bold highlight**. Reserve this for quantified
  results — the numbers a recruiter scans for. Highlighting metrics is what makes
  a resume's impact legible at a glance, so pull real numbers into `[[ ]]`.

Example bullet:
`"**Platform reliability**: cut p99 latency by [[42%]], lifting uptime to [[99.95%]]."`

## Conventions worth defaulting to

These reflect how a strong, safe resume reads — apply them unless the user says
otherwise, and say what you did:

- **Desensitize personal data.** Mask the phone (e.g. `138****0000`), use email +
  city for contact, and leave out ID numbers, birth dates, home address, and
  high school — none belong on a professional resume and they're privacy risks
  when a resume is posted to a job board.
- **Don't fabricate metrics.** If the user hasn't given a number, write the
  achievement qualitatively rather than inventing one — they have to defend every
  figure in an interview. When you *suggest* a plausible range, flag it as a
  placeholder to confirm.
- **Frame gaps positively, factually.** A short employment gap reads fine as a
  focused upskilling period; keep personal reasons off the page.
- **Give the oldest / least-relevant roles the fewest bullets.** Length should
  track relevance to the target role, not time spent.

## Producing a second language

To make an English version for LinkedIn from a Chinese resume (or vice-versa):
copy the JSON, set `"lang": "en"`, translate the strings, standardize role names
to international conventions (e.g. *AI Architect*) and dates to `MM/YYYY`, then
regenerate. Keep the same JSON structure — only the strings and `lang` change.

## Dependencies

- **PDF**: `pip3 install reportlab`. Chinese uses the built-in `STSong-Light`
  CID font — no font file to ship.
- **DOCX**: Node + the `docx` package. If it isn't installed, run
  `npm install docx` in your working directory first (a local install is fine;
  global may fail on permissions).
- **Preview** (optional): `pip3 install pymupdf` to rasterize the PDF when
  poppler isn't available.
