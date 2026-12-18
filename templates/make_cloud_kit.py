"""
Packs the files the 6am cloud run needs into cloud-kit/kit.zip, plus kit.txt (the same
text files in one, as a backup). Upload both to the "Cloud kit" page in Notion.

Usage: .venv/bin/python templates/make_cloud_kit.py
"""
import zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
files = [ROOT / n for n in ("CLAUDE.md", "cloud-run.md", "facts.md", "lanes.md", "answers.md", "voice.md", "stories.md")]
files += [ROOT / "templates" / n for n in ("resume_template.py", "check_resume.py", "find_roles.py", "boards.txt", "example_resume.json")]
files += sorted((ROOT / "templates/lane_resumes").glob("*.*")) + sorted((ROOT / "templates/fonts").glob("*.*"))
out = ROOT / "cloud-kit"
out.mkdir(exist_ok=True)
with zipfile.ZipFile(out / "kit.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(f, f.relative_to(ROOT))
text = [f for f in files if f.suffix in (".md", ".py", ".json", ".txt")]
(out / "kit.txt").write_text("".join(f"===== FILE: {f.relative_to(ROOT)} =====\n{f.read_text().rstrip()}\n\n" for f in text))
print("\n".join(str(f.relative_to(ROOT)) for f in files))
