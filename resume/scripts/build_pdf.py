# -*- coding: utf-8 -*-
"""Render a resume JSON into a polished one/two-page PDF (reportlab).

Usage:  python3 build_pdf.py <resume.json> [output.pdf]

Layout features: accent-bar section headers, right-aligned dates, metric
highlighting via markup, CJK support (lang="zh" uses the built-in STSong-Light
CID font — no external font file needed). See the skill's SKILL.md for the
JSON shape and the **bold** / [[highlight]] markup.
"""
import json
import re
import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether,
)
from reportlab.lib.styles import ParagraphStyle


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "resume.json"
    with open(src, encoding="utf-8") as f:
        d = json.load(f)
    out = sys.argv[2] if len(sys.argv) > 2 else src.rsplit(".", 1)[0] + ".pdf"

    lang = d.get("lang", "zh")
    th = d.get("theme", {})
    ACCENT = colors.HexColor(th.get("accent", "#1F5C73"))
    INK = colors.HexColor(th.get("ink", "#1F2A33"))
    MUTED = colors.HexColor(th.get("muted", "#67767F"))
    LINE = colors.HexColor(th.get("line", "#D5DEE3"))
    ACC_HEX = th.get("accent", "#1F5C73")

    if lang == "zh":
        pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
        BODY, BOLD = "STSong-Light", "Helvetica-Bold"
    else:
        BODY, BOLD = "Helvetica", "Helvetica-Bold"

    CW = 174 * mm  # content width (A4 210 - 18*2)

    st = {
        "name": ParagraphStyle("name", fontName=BOLD, fontSize=24, leading=27, textColor=INK),
        "role": ParagraphStyle("role", fontName=BODY, fontSize=12.5, leading=17,
                               textColor=ACCENT, spaceBefore=2, spaceAfter=4),
        "contact": ParagraphStyle("contact", fontName=BODY, fontSize=9, leading=13, textColor=MUTED),
        "sec": ParagraphStyle("sec", fontName=BODY, fontSize=12.5, leading=16, textColor=ACCENT),
        "jobL": ParagraphStyle("jobL", fontName=BODY, fontSize=10.5, leading=15, textColor=INK),
        "jobR": ParagraphStyle("jobR", fontName=BODY, fontSize=9, leading=15,
                               textColor=MUTED, alignment=TA_RIGHT),
        "note": ParagraphStyle("note", fontName=BODY, fontSize=9, leading=13,
                               textColor=MUTED, spaceBefore=1, spaceAfter=2),
        "sub": ParagraphStyle("sub", fontName=BODY, fontSize=9.5, leading=14,
                              textColor=ACCENT, spaceBefore=4, spaceAfter=2),
        "body": ParagraphStyle("body", fontName=BODY, fontSize=9.7, leading=16, textColor=INK),
        "bul": ParagraphStyle("bul", fontName=BODY, fontSize=9.7, leading=16, textColor=INK,
                              leftIndent=12, firstLineIndent=-12, spaceAfter=4),
        "skK": ParagraphStyle("skK", fontName=BODY, fontSize=9.7, leading=15, textColor=ACCENT),
        "skV": ParagraphStyle("skV", fontName=BODY, fontSize=9.7, leading=15, textColor=INK),
    }

    def md(s):
        """Escape XML, then expand **bold** and [[highlight]] markup."""
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        s = re.sub(r"\[\[(.+?)\]\]",
                   lambda m: f'<font name="{BOLD}" color="{ACC_HEX}">{m.group(1)}</font>', s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
        return s

    def acc(s):
        return f'<font color="{ACC_HEX}">{s}</font>'

    def section(title):
        bar = Table([[Paragraph(title, st["sec"])]], colWidths=[CW])
        bar.setStyle(TableStyle([
            ("LINEBEFORE", (0, 0), (0, 0), 2.4, ACCENT),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
        ]))
        return [Spacer(1, 9), bar,
                HRFlowable(width="100%", thickness=0.7, color=LINE, spaceBefore=4, spaceAfter=6)]

    def jobhdr(left_html, date):
        t = Table([[Paragraph(left_html, st["jobL"]), Paragraph(date, st["jobR"])]],
                  colWidths=[CW - 40 * mm, 40 * mm])
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]))
        return t

    def bullets(items):
        return [Paragraph(f"•&nbsp;&nbsp;{md(x)}", st["bul"]) for x in items]

    doc = SimpleDocTemplate(
        out, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=15 * mm, bottomMargin=13 * mm,
        title=f'{d.get("name","")} 简历', author=d.get("name", ""),
    )
    S = []

    # header
    S.append(Paragraph(d.get("name", ""), st["name"]))
    if d.get("title"):
        S.append(Paragraph(d["title"], st["role"]))
    c = d.get("contact", {})
    sep = "　·　" if lang == "zh" else "  ·  "
    parts = []
    if c.get("location"):
        parts.append(("期望城市：" if lang == "zh" else "") + c["location"])
    if c.get("phone"):
        parts.append(("电话：" if lang == "zh" else "") + c["phone"])
    if c.get("email"):
        parts.append(("邮箱：" if lang == "zh" else "") + c["email"])
    for extra in c.get("links", []):
        parts.append(extra)
    if parts:
        S.append(Paragraph(sep.join(parts), st["contact"]))
    S.append(Spacer(1, 5))
    S.append(HRFlowable(width="100%", thickness=1.3, color=ACCENT))

    L = {"summary": "个人简介", "skills": "核心技能", "experience": "工作经历", "education": "教育背景"} \
        if lang == "zh" else \
        {"summary": "Summary", "skills": "Core Skills", "experience": "Experience", "education": "Education"}

    if d.get("summary"):
        S += section(L["summary"])
        S.append(Paragraph(md(d["summary"]), st["body"]))

    if d.get("skills"):
        S += section(L["skills"])
        rows = [[Paragraph(s["label"], st["skK"]), Paragraph(md(s["items"]), st["skV"])]
                for s in d["skills"]]
        sk = Table(rows, colWidths=[30 * mm, CW - 30 * mm])
        sk.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        S.append(sk)

    if d.get("experience"):
        S += section(L["experience"])
        for i, e in enumerate(d["experience"]):
            head = acc(e["org"]) + e.get("tag", "")
            if e.get("role"):
                head += ("　·　" if lang == "zh" else "  ·  ") + e["role"]
            blk = [jobhdr(head, e.get("date", ""))]
            if e.get("note"):
                blk.append(Paragraph(e["note"], st["note"]))
            if e.get("groups"):
                for g in e["groups"]:
                    blk.append(Paragraph(g["label"], st["sub"]))
                    blk += bullets(g.get("bullets", []))
            else:
                blk += bullets(e.get("bullets", []))
            S.append(KeepTogether(blk))
            if i != len(d["experience"]) - 1:
                S.append(Spacer(1, 7))

    if d.get("education"):
        S += section(L["education"])
        rows = []
        for ed in d["education"]:
            left = acc(ed["org"])
            if ed.get("detail"):
                left += ("　·　" if lang == "zh" else "  ·  ") + ed["detail"]
            rows.append([Paragraph(left, st["jobL"]),
                         Paragraph(ed.get("date", ""), st["jobR"])])
        ed_t = Table(rows, colWidths=[CW - 40 * mm, 40 * mm])
        ed_t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        S.append(ed_t)

    doc.build(S)
    print(f"PDF written: {out}")


if __name__ == "__main__":
    main()
