"""
Resume PDF builder. Same one-page, ATS-friendly design for every application.
One column, real text, standard headings, no tables or images.

Usage:
    .venv/bin/python templates/resume_template.py applications/<company>/resume.json "applications/<company>/<Company> - <Role> - Resume.pdf"

The JSON file holds the tailored content (see templates/example_resume.json).
Only use facts from facts.md. No em dashes.
Text is always 10pt. The script tries looser line spacing first, then tighter, and
warns if it still runs past one page, so you can cut a bullet instead of shrinking text.
Uses Nunito Sans (free, open license) from templates/fonts/, so it builds the same on a Mac or in the cloud.
Requires: pip install reportlab pypdf
"""
import json, sys
from pathlib import Path
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, ListFlowable, ListItem, HRFlowable, Flowable
from pypdf import PdfReader

FONTS = Path(__file__).resolve().parent / "fonts"
for key, weight in {"AN": "400-normal", "AB": "700-normal", "AI": "400-italic", "AM": "600-normal"}.items():
    pdfmetrics.registerFont(TTFont(key, str(FONTS / f"nunito-sans-{weight}.ttf")))
pdfmetrics.registerFontFamily("AN", normal="AN", bold="AB", italic="AI", boldItalic="AB")

INK, BERRY, GREY, RULE = HexColor("#1F2430"), HexColor("#8A2446"), HexColor("#5A6170"), HexColor("#D9C3CB")
SIZE = 10

class Name(Flowable):
    def __init__(self, name):
        super().__init__()
        self.name = name
    def wrap(self, w, h):
        return w, 29
    def draw(self):
        self.canv.setFillColor(INK)
        self.canv.setFont("AB", 24)
        # the trailing space keeps ATS readers from joining the name to the next line
        self.canv.drawString(0, 7, self.name + " ")

class JobLine(Flowable):
    """Company and title on the left, place and dates on the right."""
    def __init__(self, job):
        super().__init__()
        self.job, self.spaceBefore = job, 6
    def wrap(self, w, h):
        self.w = w
        return w, SIZE + 5
    def draw(self):
        c, j = self.canv, self.job
        company, right = j["company"] + ", ", f"{j['location']} | {j['dates']}"
        x = pdfmetrics.stringWidth(company, "AB", SIZE + 0.5)
        c.setFillColor(INK); c.setFont("AB", SIZE + 0.5); c.drawString(0, 4, company.rstrip())
        c.setFillColor(BERRY); c.setFont("AM", SIZE); c.drawString(x, 4, j["title"])
        c.setFillColor(GREY); c.setFont("AN", SIZE - 0.7); c.drawRightString(self.w, 4, right)
        used = x + pdfmetrics.stringWidth(j["title"], "AM", SIZE) + pdfmetrics.stringWidth(right, "AN", SIZE - 0.7)
        if used > self.w - 6:
            print(f"WARNING: the job line for {j['company']} is too long and overlaps.")

def build(data, out, gap):
    doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=40, rightMargin=40, topMargin=28, bottomMargin=26,
                            title=data.get("pdf_title", data["name"] + " Resume"), author=data["name"])
    def style(name, **kw):
        return ParagraphStyle(name, **{**dict(fontName="AN", fontSize=SIZE, leading=SIZE + gap, textColor=INK), **kw})
    body = style("body")
    heading = style("heading", fontName="AB", fontSize=SIZE + 1, leading=SIZE + 4, textColor=BERRY, spaceBefore=8)
    S = [Name(data["name"])]

    def section(t):
        S.append(Paragraph(t, heading))
        S.append(HRFlowable(width="100%", thickness=0.7, color=RULE, spaceBefore=1, spaceAfter=3))

    def bullets(items):
        S.append(ListFlowable([ListItem(Paragraph(i, body), leftIndent=11, value="•") for i in items], bulletType="bullet",
                              start="•", leftIndent=11, bulletFontName="AN", bulletFontSize=SIZE, bulletColor=BERRY))

    c = data["contact"]
    links = [f"<link href='{l['url']}' color='#8A2446'>{l['label']}</link>" for l in c["links"]]
    S.append(Paragraph(" | ".join([c["location"], c["email"]] + links), style("contact", fontSize=SIZE - 0.3, textColor=GREY)))

    section("SUMMARY")
    S.append(Paragraph(data["summary"], body))

    section("EXPERIENCE")
    for job in data["experience"]:
        S.append(JobLine(job))
        bullets(job["bullets"])
    if data.get("earlier"):
        S.append(Paragraph(f"<b>Earlier:</b> {data['earlier']}", style("earlier", spaceBefore=5)))

    if data.get("projects"):
        section(data.get("projects_heading", "AI PROJECTS AND COMMUNITY"))
        bullets(data["projects"])

    section("EDUCATION")
    for line in data["education"]:
        S.append(Paragraph(line, body))

    section("SKILLS")
    for line in data["skills"]:
        S.append(Paragraph(line, body))

    doc.build(S)
    return len(PdfReader(out).pages)

if __name__ == "__main__":
    data, out = json.load(open(sys.argv[1])), sys.argv[2]
    for gap in (4, 3.7, 3.4, 3, 2.7, 2.4):
        pages = build(data, out, gap)
        if pages == 1:
            print(f"OK: one page at {SIZE}pt, line gap {gap} -> {out}")
            break
    else:
        print(f"WARNING: {pages} pages. Cut the weakest bullet (don't shrink the text) and rerun.")
