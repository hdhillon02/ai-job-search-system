# AI job search system (Claude Code + Notion)

A personal job search assistant built with [Claude Code](https://claude.com/claude-code). Every morning it finds open roles, checks they're real and still open, scores how well you fit, and prepares a ready-to-submit kit for each one: a tailored one-page resume, form answers, a short cover note and a drafted outreach message. Everything lands in Notion.

**It never applies, sends or messages anyone for you.** It drafts. You review and click Submit.

![How the system works](docs/flowchart.png)

## How a day works

```mermaid
flowchart LR
    A["6am: Claude runs<br/>in the cloud"] --> B["Morning list<br/>in Notion"]
    B --> C["You review<br/>and apply"]
    C --> D["You check boxes:<br/>applied, sent, followed"]
    D -->|read by the next run| A
```

1. **Overnight**, a scheduled Claude run scans job alert emails (read-only), about 190 company job boards and VC job boards.
2. It **checks** each role is open on the company's own site, then drops anything that breaks your rules (pay floor, location, contract, and so on).
3. It **scores** the rest from 0 to 100 and tiers them (A, B, Crossover, Manual review).
4. It **builds a kit** for at least 15 roles a day, each on its own Notion page.
5. You **apply** and check boxes. The next run reads your checkmarks and updates your tracker.
6. Once a week, `/weekly` reports what's turning into interviews and suggests rule changes. You approve each one.

## What keeps it honest
- **One facts file.** Everything it writes comes from `facts.md`. Missing info becomes `[NEEDS INPUT]` instead of a guess, and numbers are never rounded up.
- **A resume checker.** `templates/check_resume.py` fails a resume if a number, title or date isn't in `facts.md`.
- **Live postings only.** Roles are confirmed open on the company's own job board that day.
- **You own the rules.** Claude can suggest changes, but only you approve them, and each one is logged.

## What's in here

| File | What it is |
|---|---|
| `CLAUDE.md` | The rulebook: goals, skip rules, pay rules, scoring, commands. Claude reads it every time. |
| `cloud-run.md` | Step-by-step instructions for the scheduled morning run |
| `facts.md` | Your approved facts. The only source for anything written about you. |
| `answers.md` | Standard answers for application forms |
| `voice.md` | How you write, with samples |
| `lanes.md` | Which experience leads for each type of role |
| `stories.md` | Interview stories (STAR format) |
| `.claude/commands/` | Slash commands: `/scan`, `/prep`, `/tailor`, `/applied`, `/interview`, `/weekly` |
| `templates/find_roles.py` | Lists open roles from the Greenhouse, Ashby and Lever boards in `boards.txt` |
| `templates/resume_template.py` | Builds a one-page, ATS-friendly resume PDF from JSON |
| `templates/check_resume.py` | Checks a resume against your facts |
| `templates/make_cloud_kit.py` | Packs your files for the cloud run |

Every personal file holds a made-up example person (Alex Rivera). Replace it with your own.

## Setup

You'll need [Claude Code](https://claude.com/claude-code) (the desktop app or the CLI), a Notion account, Python 3.10+, and Gmail if you want it to read job alert emails.

1. **Copy this repo** to your computer and open the folder in Claude Code.
2. **Install the resume tools:**
   ```bash
   python3 -m venv .venv && .venv/bin/pip install reportlab pypdf
   ```
3. **Fill in your files.** Replace every `[BRACKET]` in `CLAUDE.md`, and the sample person in `facts.md`, `answers.md`, `voice.md`, `stories.md` and `lanes.md`. Tip: ask Claude to interview you and draft `facts.md`, then check every line yourself.
4. **Set up Notion.** Create a "Pipeline" database (the fields are listed in `CLAUDE.md`) and a "Job Search Mornings" page. Connect Notion to Claude, then put your Pipeline's data source ID in `CLAUDE.md` and `cloud-run.md`.
5. **Edit `templates/boards.txt`** with the companies you want, and the city filters in `templates/find_roles.py`.
6. **Build your lane resumes:** write one JSON file per lane like `templates/example_resume.json`, then run:
   ```bash
   .venv/bin/python templates/resume_template.py templates/lane_resumes/content-social.json templates/lane_resumes/content-social.pdf
   ```
7. **Try it by hand:** run `/scan test` in Claude Code. It previews what it would add without touching Notion.
8. **Schedule it (optional):** create a scheduled cloud task in Claude Code that runs every morning and follows `cloud-run.md`. Because the cloud can't see your computer, run `templates/make_cloud_kit.py` after any change and upload `cloud-kit/kit.zip` to a Notion page the run can read.

## Privacy
Your real data (applications, queues, PDFs, interview notes) is in `.gitignore`. If you fork this, keep your filled-in `facts.md` and `answers.md` in a **private** repo.

## License
MIT. Fonts in `templates/fonts/` are Nunito Sans, under the SIL Open Font License (see `templates/fonts/LICENSE.txt`).
