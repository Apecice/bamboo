# resume — a Claude skill for generating polished resumes

Turn a single structured `resume.json` into **two synced outputs**:

- a **PDF** — the final, layout-locked copy you submit, and
- an editable **Word `.docx`** — the master you keep tweaking or import into job platforms.

Both render from the same data, so your content never drifts between formats or
languages. Chinese (CJK) and English are supported out of the box.

This is a [Claude Code skill](https://docs.claude.com/en/docs/claude-code/skills).
Drop it in your skills directory and Claude will use it whenever you ask it to
build, polish, translate, or update a resume.

## Features

- **One source of truth** — `resume.json` → PDF + DOCX, always in sync.
- **Tasteful layout** — accent-bar section headers, right-aligned dates,
  page-break-safe entries.
- **Metric highlighting** — wrap numbers in `[[ ]]` and they render bold in your
  accent color, so recruiters' eyes land on your impact.
- **Bilingual** — `"lang": "zh"` or `"en"`; fonts and section labels switch
  automatically. CJK needs no external font file.
- **Privacy-conscious defaults** — guidance to mask phone numbers and omit
  sensitive identifiers (ID, birth date, address).
- **Editor-friendly** — a JSON Schema is included for validation and autocomplete.

## Install

Copy this folder into your personal or project skills directory:

```bash
# personal (all projects)
cp -r resume ~/.claude/skills/resume
# or project-local
cp -r resume <your-project>/.claude/skills/resume
```

## Quick start

```bash
# 1. Start from a sample or the blank template
cp ~/.claude/skills/resume/assets/sample.en.json resume.json   # or sample.zh.json / template.json

# 2. Edit resume.json with your content (see the schema for fields + markup)

# 3. Generate
python3 ~/.claude/skills/resume/scripts/build_pdf.py  resume.json  resume.pdf
node    ~/.claude/skills/resume/scripts/build_docx.js resume.json  resume.docx
```

Or just ask Claude: *"build me a resume from this experience…"* / *"make an English
version for LinkedIn"* / *"swap the recall metric to 90%."*

## Dependencies

| Output | Needs |
|--------|-------|
| PDF    | Python + `pip install reportlab` |
| DOCX   | Node + `npm install docx` (run in your working dir) |
| Preview (optional) | `pip install pymupdf` to rasterize the PDF when `poppler` isn't installed |

## Data format

See `SKILL.md` for the full schema and the `**bold**` / `[[highlight]]` markup,
and `assets/resume.schema.json` for a machine-readable JSON Schema. Sample data:
`assets/sample.en.json`, `assets/sample.zh.json`, blank `assets/template.json`.

> All bundled data is fictional (e.g. "Jordan Avery", "张伟"). No real personal
> information ships with this skill.

## License

MIT — see [LICENSE](LICENSE).
