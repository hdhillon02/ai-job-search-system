---
description: Build the full application kit for one role (resume, note, answers, fit check).
argument-hint: "[job link or Pipeline row] [test]"
---
Run the /tailor command defined in CLAUDE.md for: $ARGUMENTS

If no role was given, ask which one. If the arguments include "test", do everything except change Notion.

1. Re-read CLAUDE.md, `facts.md`, `lanes.md`, `answers.md` and `voice.md`.
2. Open the live posting on the company's careers page (Playwright through `.venv/bin/python` if needed). If it can't be read, ask the user to paste it. Never guess what it says. Never open linkedin.com.
3. Save the posting to `applications/<company>/job-description.md` with the link, posting date and date checked. If that company's folder already holds a different role, use `applications/<company>/<role>/` so nothing is overwritten.
4. Check the hard disqualifiers before writing anything. If one applies, stop and tell the user.
5. Pick the lane, then list the job's top requirements and choose only the facts that speak to them. Leave the rest out, even strong ones. Use `interview-notes.md` and `stories.md` to understand the background, never as a source of claims. Then write `resume.json` in that folder. Every claim must come from `facts.md`, including its "don't claim" notes and "Do not use" list. `lanes.md`, `voice.md` and `stories.md` are not sources of facts.
6. Build the PDF:
   `.venv/bin/python templates/resume_template.py "<folder>/resume.json" "<folder>/<Company> - <Role> - Resume.pdf"`
   If it runs past one page, cut the weakest bullet for that lane. Don't shrink the text.
7. Run every item in "Resume quality checks" on the finished PDF. First run `.venv/bin/python templates/check_resume.py "<folder>/resume.json" "<the PDF>"`, then compare each REVIEW line with `facts.md`, look at the page, and confirm the most relevant bullets come first. Report each check as pass or fail, and fix failures.
8. Write `why-this-company.md` (under 150 words, voice.md style) and `answers.md` (standard plus custom answers) in the same folder. Put `[NEEDS INPUT]` where a fact is missing. Leave demographic questions blank. If the salary guidance conflicts for this role, flag it instead of choosing.
9. Write the fit check to `fit-check.md`: hours, base pay vs total compensation, company stage, score by part, and any experience gaps.
10. Unless this is a test, update the Pipeline row with the fields in CLAUDE.md step 7.

Never submit anything. Finish with the files made, the check results, and anything the user needs to decide.
