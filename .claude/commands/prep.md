---
description: Overnight run. Scans, builds application kits and outreach drafts, and writes the morning queue.
---
Run the /prep command defined in CLAUDE.md. This may run while the user is asleep, so never wait on a question: record it in the queue file and move on.

1. Re-read CLAUDE.md.
2. Follow `.claude/commands/scan.md` in full (not as a preview).
   Prepare at least 15 roles, following "Daily volume" in CLAUDE.md. Roles the user saved always get a kit if they're open.
3. A-tier roles: follow `.claude/commands/tailor.md` in full, then draft outreach.
4. B-tier and Crossover roles: copy the best-fit PDF from `templates/lane_resumes/` into the application folder as `<Company> - <Role> - Resume.pdf` (never upload it under its lane name), plus standard answers and custom answers where a question needs one. If that lane resume doesn't exist yet, say so in the queue.
5. Draft outreach for every A-tier role and every startup role, following the Outreach rules: one person, under 60 words, `voice.md` style. Only name a person you confirmed from a public source, and say where. Don't open linkedin.com to find them. If nobody can be confirmed, write `[NEEDS INPUT]`. Save as `outreach.md` in the application folder.
6. Run the resume quality checks on every resume in the queue. A resume that fails stays out until it's fixed.
7. Write `queue/YYYY-MM-DD.md` (today's date) with the Apply, Outreach, Manual review and Older but still open sections from CLAUDE.md. Include follow-ups due today: outreach Sent 5 to 7 days ago with no reply, reminded once only. Only roles confirmed open today go under Apply. Label older and Manual review ones. Treat 2 roles per company as a soft rule: flag extra roles, don't drop them.
8. Add a short "Needs your attention" section for open questions, failed steps and sources that couldn't be checked.

Drafts only: never submit, apply, send or message. Finish with a short plain-language summary.
