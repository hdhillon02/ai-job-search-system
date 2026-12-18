"""
Resume quality checker. Compares a finished resume PDF with facts.md and answers.md.

Usage:
    .venv/bin/python templates/check_resume.py "<folder>/resume.json" "<folder>/<resume>.pdf"

It can't judge everything. Lines marked REVIEW need a human read, and so do
bullet order (most relevant first) and how the page looks.
"""
import json, re, sys
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
facts_all = (ROOT / "facts.md").read_text()
facts, _, banned_part = facts_all.partition("## Do not use")
answers = (ROOT / "answers.md").read_text()
# Words that must never appear on a resume: one per line under "## Do not use" in facts.md (lines starting with "- ").
BANNED = [l[2:].split(" (")[0].strip() for l in banned_part.splitlines() if l.startswith("- ")]

def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()

def numbers(s):
    return {n.rstrip(".,") for n in re.findall(r"[~$]*\d[\d.,]*[KM%+]*", s)}

data = json.load(open(sys.argv[1]))
pdf = PdfReader(sys.argv[2])
text = norm(" ".join(p.extract_text() for p in pdf.pages))
failed = False

def check(name, ok, detail=""):
    global failed
    failed |= not ok
    print(("PASS  " if ok else "FAIL  ") + name + (f": {detail}" if detail else ""))

check("One page", len(pdf.pages) == 1, f"{len(pdf.pages)} page(s)")
check("Readable text", len(text) > 1500,  # a full one-page resume is well over this
      f"{len(text)} characters")
check("No images", not any(len(p.images) for p in pdf.pages))
check("No em dashes", "—" not in text)

jobs = {}
for line in re.findall(r"^### (.+\|.+)$", facts, re.M):
    company, title, place, dates = [p.strip() for p in line.split("|")]
    jobs[company] = (title, place, dates)
for j in data["experience"]:
    want = jobs.get(j["company"])
    ok = want == (j["title"], j["location"], j["dates"]) and norm(f"{j['company']}, {j['title']} {j['location']} | {j['dates']}") in text
    check(f"Title and dates, {j['company']}", ok, "" if ok else f"facts.md says {want}")

counts = {j["company"]: len(j["bullets"]) for j in data["experience"]}
check("Bullets are balanced (2 to 5 per role)", all(2 <= n <= 5 for n in counts.values()), ", ".join(f"{c} {n}" for c, n in counts.items()))

claims = [data["summary"], data.get("earlier", "")] + [b for j in data["experience"] for b in j["bullets"]] + data.get("projects", []) + data["education"]
missing = sorted(set().union(*[numbers(norm(c)) for c in claims]) - numbers(facts))
check("Every number is in facts.md", not missing, ", ".join(missing))
used = [b for b in BANNED if b.lower() in text.lower()]
check("Nothing from the Do not use list", not used, ", ".join(used))

check("Email", data["contact"]["email"] in answers and data["contact"]["email"] in text)
links = [a.get_object().get("/A", {}).get("/URI") for p in pdf.pages for a in p.get("/Annots", [])]
bad = [l for l in links if l not in answers]
check("Links match answers.md", bool(links) and not bad, ", ".join(bad) or f"{len(links)} links")

# Leftover lines: when text wraps, the last line can't be just a few words.
MIN_LAST_LINE = 40  # characters; a full line is about 110
page_lines = [norm(l) for p in pdf.pages for l in p.extract_text().split("\n") if norm(l)]
short = [f'"{l}"' for c in claims + data.get("skills", []) for l in page_lines
         if c and len(l) < MIN_LAST_LINE and norm(c) != l and norm(c).endswith(" " + l)]
check("No leftover short lines", not short, ", ".join(short))

absent = [c[:60] for c in claims if c and norm(c) not in text]
check("All content made it into the PDF", not absent, "; ".join(absent))
fact_text = norm(facts)
for c in claims:
    if c and norm(c).rstrip(".") not in fact_text:
        print("REVIEW wording differs from facts.md: " + norm(c))
sys.exit(failed)
