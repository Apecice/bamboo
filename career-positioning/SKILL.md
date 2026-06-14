---
name: career-positioning
description: >-
  Analyze a person's career history and tell them, honestly, where they stand
  and which jobs to target. Use this skill whenever the user asks what roles
  they're suited for, what their level/seniority is, how to position themselves,
  what to put as their job objective/headline, or how to map their background to
  job-board postings (especially Boss直聘 / LinkedIn / 智联) — phrasings like
  "我适合什么岗位", "我是什么水平", "我该投什么职位", "帮我定位", "我的求职方向",
  "what level am I", "which roles fit me". It reads structured resume data (the
  same resume.json used by the `resume` skill) or raw pasted experience, and
  returns a calibrated profile, suitable role families, concrete search terms,
  and the gaps to close. Reach for this when someone is unsure where they fit —
  the whole point is to locate them, not flatter them.
---

# Career positioning & job targeting

People are bad at seeing their own market position — they over- or under-rate
themselves and don't know which job titles actually describe them. This skill
turns a career history into a **calibrated read**: who you are professionally,
what level you're at, which roles to target, the exact terms to search on a job
board, and what's missing for the next rung.

This is a reasoning task, not a computation — there is no script. Your value is
honest judgment tied to evidence, not a rubric. Do it well by being specific,
calibrated, and actionable.

## Input

- Prefer a `resume.json` (the schema from the `resume` skill). If the user has
  one, read it. Otherwise work from whatever experience they paste.
- **Ask for what materially changes the answer if it's missing**: target city,
  salary expectation, and whether they want to keep their current trajectory or
  pivot. Don't interrogate — one short round of questions, then deliver.

## Method

Work through these in order; each builds on the last.

1. **Find the through-line.** Read the whole history and name the *spine* of this
   person — the capability that recurs and compounds, not just the latest title.
   A career that went iOS → Java → AI isn't three unrelated jobs; it's someone
   who repeatedly re-tools and ships. Say what the spine is.
2. **Calibrate the level honestly.** Estimate seniority (junior / mid / senior /
   staff-or-lead / architect-or-principal) from *scope and evidence*, not years
   alone: scale owned, ambiguity handled, people influenced, decisions made.
   Where the evidence is thin for the level they want, say so plainly — telling
   someone they're a stretch for a title is more useful than flattering them.
3. **Map role families, not job titles.** Identify 2–4 role *families* that fit,
   and for each: the evidence for fit, and whether it's a **safe match** (apply
   now), a **stretch** (reachable with framing/effort), or a **fallback**. Make
   clear which single family is their strongest position.
4. **Translate to the job board.** For the target families, give the **actual
   titles to search** and the **keywords/filters** that surface the right
   postings (this is where Boss直聘 / LinkedIn phrasing matters — e.g. "AI 应用
   开发" vs "算法工程师" select very different jobs). Note titles to *avoid* —
   both overreach (will get filtered out) and underreach (selling short).
5. **Name the gaps and the moves.** What's between them and the strongest target
   role, and the concrete next steps to close it (a project, a metric to capture,
   a skill to make legible). Keep it to a few high-leverage moves.

## Output format

Deliver a tight markdown report in the user's language (Chinese for Boss直聘
contexts). Be concrete — tie every claim to something in their history.

```
## 职业画像
<2–3 sentences naming the spine + what makes them distinct>
**一句话定位**：<a headline they could use as their 求职意向 / LinkedIn title>

## 段位评估
<level + honest rationale; name where evidence is strong vs thin>

## 适合的岗位族
| 岗位族 | 匹配度 | 依据 | 定位 |
|--------|--------|------|------|
| ...    | 高/中  | ...  | 稳妥/拉伸/兜底 |
**最强位置**：<the one to lead with>

## Boss直聘 落地
- **搜这些职位名**：<titles>
- **关键词 / 筛选**：<keywords; city/salary band if known>
- **避免**：<titles that overreach or undersell>

## 差距与补法
<the few highest-leverage moves to reach the strongest target>
```

## Principles

- **Calibrate, don't flatter.** The user came because they can't see their own
  position. A rosy read fails them — at interviews and in wasted applications.
  Honest placement (including "you're a stretch for X, a lock for Y") is the
  product.
- **Tie everything to evidence.** No claim without a hook in their actual
  history. If you're inferring, mark it as inference and let them confirm.
- **Make it actionable on a real platform.** Vague advice ("be confident") is
  useless; "search these 3 titles, lead with this metric" is the deliverable.
- **Respect the privacy posture.** This analysis can stay local; don't push the
  person to expose more than the role needs.

## Related

Pairs with the `resume` skill, which renders the same `resume.json` into a PDF /
DOCX. A natural flow: position first, then tailor the resume's headline and
ordering to the strongest target role.
