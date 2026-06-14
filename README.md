# Resume Toolkit — Claude skills for resumes & career positioning

Two small, focused [Claude Code skills](https://docs.claude.com/en/docs/claude-code/skills)
that share one input (a structured `resume.json`):

| Skill | What it does |
|-------|--------------|
| [`resume`](resume/) | Turn `resume.json` into a polished **PDF** (final submission copy) and an editable **Word `.docx`** (master). Synced content, tasteful layout, metric highlighting, bilingual (中文 / English). |
| [`career-positioning`](career-positioning/) | Read the same history and tell you, honestly, **where you stand and which jobs to target** — calibrated level, suitable role families, concrete Boss直聘 / LinkedIn search terms, and the gaps to close. |

They're deliberately separate (single responsibility): one **makes the artifact**,
the other **gives the judgment**. Use either alone, or position first and then
tailor the resume to your strongest target role.

## Install

Copy whichever skill(s) you want into your skills directory:

```bash
cp -r resume              ~/.claude/skills/resume
cp -r career-positioning  ~/.claude/skills/career-positioning
```

Then just talk to Claude: *"build me a resume from this experience"*, *"make an
English version for LinkedIn"*, *"what level am I and which roles should I target?"*

## Quick start (resume)

```bash
cp resume/assets/sample.en.json resume.json   # or sample.zh.json / template.json
# edit resume.json (see resume/SKILL.md for the schema + **bold** / [[highlight]] markup)
python3 resume/scripts/build_pdf.py  resume.json resume.pdf     # needs: pip install reportlab
( cd resume && npm install )                                    # one-time: fetch docx
node resume/scripts/build_docx.js    resume.json resume.docx
```

## Privacy

All bundled sample data is fictional (e.g. "Jordan Avery", "张伟") — **no real
personal information ships with this repo**. The `.gitignore` keeps your filled-in
`resume.json` and any generated `*.pdf` / `*.docx` out of version control, so you
won't accidentally publish your own resume.

## License

MIT — see [LICENSE](LICENSE).
