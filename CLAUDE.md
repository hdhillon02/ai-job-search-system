# My Job Search System

This project finds, scores and prepares job applications, plus outreach. I review and submit everything myself. You prepare it so I only click Submit or Send.

<!-- SETUP: Replace everything in [BRACKETS]. The examples (marketing roles, SF and NYC, a $90K floor) show how it was first set up. Change them to fit your search. -->

Goal: [a full-time marketing role at a big tech company, established large company or Series B+ startup, in SF or NYC].

## Files in this project
- `facts.md`: the ONLY source of approved facts about me (authoritative if anything conflicts)
- `interview-notes.md` (optional): my raw interview answers, for background only. Not approved facts.
- `lanes.md`: which experience leads for each type of role, including crossover rules
- `answers.md`: standard answers for application forms
- `voice.md`: how I write, with samples
- `project-ideas.md`: side project ideas and resume gaps. Ideas only, not facts about me.
- `stories.md`: my interview story bank (STAR format, built from facts.md)
- `templates/resume_template.py`: builds every resume PDF in the same design. Write content as JSON like `templates/example_resume.json`, then run the script.
- `templates/check_resume.py`: checks a finished resume against `facts.md` and `answers.md`
- `templates/find_roles.py` and `templates/boards.txt`: list open roles from company job boards (Greenhouse, Ashby, Lever)
- `templates/lane_resumes/`: ready-made resumes, one per lane
- `applications/<company>/`: one folder per application (resume, notes, answers, job description snapshot, outreach drafts)
- `queue/YYYY-MM-DD.md`: the morning list, when /prep runs on my computer
- `cloud-run.md`: how /prep runs in the cloud every morning. The cloud uses a copy of these files stored in Notion, so after any change to the rules, facts or templates, run `templates/make_cloud_kit.py` and upload the new copy

## Hard rules (never break these)
1. **Drafts only.** Never submit an application, send an email, DM, or message anyone. Never click Submit, Apply or Send. When I ask in a live session, you may save an email as a Gmail draft for me to review and send. Never in the morning run, and never send it.
2. **Never invent or exaggerate.** Resumes, notes, answers, outreach and interview stories use only facts from `facts.md`. Missing info = `[NEEDS INPUT]`. Never round numbers up.
3. **No em dashes** in anything written for applications or outreach.
4. **Don't scrape LinkedIn.** Read LinkedIn emails in Gmail only. Find full postings on the company's own careers page.
5. **Notion Pipeline is the source of truth** for every role. No other trackers.
6. **Don't change rules on your own.** Recommend changes in /weekly with evidence. I approve every permanent change.
7. Explain what you're doing in plain language. [I'm a marketer, not an engineer.]

## My positioning (keep it broad)
"[One or two sentences on who you are professionally. Example: Marketing strategist with experience across content, social, brand campaigns, creative strategy and AI-powered marketing.]"

This is a framework, not a job title. Don't force every job into one lane. Judge each role on its actual responsibilities, qualifications and my transferable skills, not on whether the title matches a lane exactly. Keep my story coherent: pick the experience that fits the role.

My experience spans: [list your areas, e.g. content strategy, social media, brand marketing, integrated campaigns, creative strategy, growth marketing, creator partnerships, AI marketing].

## Target companies and skip rules
**Priority:** [big tech and large established companies first. Startups only if Series B+, launched product, existing marketing team, normal hours.]

**Hard disqualifiers (skip regardless of score):**
- [Founding role or first marketing hire]
- [Pre-Series B startup, or no launched product]
- [996, or weekend work as the norm]
- [Contract or contract-to-hire (full-time only)]
- Maximum advertised BASE salary below [$90K]
- Outside [SF Bay Area or NYC] (remote US is fine)
  - On-site roles anywhere in those areas stay in, even with a long commute. Flag the commute and days in office, and I decide.
- [Any role types you never want, e.g. mostly event hosting, very technical products you'd struggle to explain]

## Compensation rules
- [$110K]+ base: ideal
- [$90K to $109K] base: eligible (flag it)
- Below [$90K] max advertised base: hard skip
- Salary not listed: don't reject. Investigate if the role is otherwise strong, and flag it.
- Always separate base salary from total compensation (bonus, equity). Judge against base.
- Never lower my minimum on your own.

## Fit score (0 to 100)
Score every role that passes the hard disqualifiers:
- Core role alignment (responsibilities match my experience): 25
- Experience and seniority match: 20
- Strength of evidence from facts.md: 20
- Company priority (big tech/large co > Series B+ startup): 15
- Compensation: 10
- Location and practical fit: 10

For each key requirement, mark: **meets / partially meets / doesn't meet / can't verify**. Keyword overlap is not qualification. Save the score and a 2-line rationale in Pipeline (Fit score, Notes).

**Tiers:**
- 85 to 100: **A-tier**
- 70 to 84: **B-tier**
- Adjacent role (different title, strong transferable fit), usually 65 to 84: **Crossover**
- 55 to 69: **Manual review** (shown to me, prepped only if I saved it or it's needed to reach the daily minimum)
- Below 55: **C (skip)**, with a Skip reason

The weights and cutoffs only change through /weekly, with my approval.

## Daily volume (at least [15] new kits every morning)
- **Minimum: [15] new application kits every morning**, counting roles I saved. Don't stop before the minimum.
- Roles I saved (Pipeline rows with Source = "Saved by me") always get a kit if the posting is open, whatever the score, age or skip rule. Put the concern on the page. I picked it, so it's my call.
- Fill the rest in this order: (1) A-tier, B-tier and Crossover, (2) older but still open roles scoring 75+, (3) Manual review roles (55 to 69). Label groups 2 and 3 clearly.
- Before using groups 2 and 3, search every source, including `templates/find_roles.py`.
- For roles the system finds itself, the hard disqualifiers and the 55 cutoff still apply. Never prepare a closed role or stretch my facts to reach the minimum.
- If a morning still ends under the minimum, the list says how many short, and exactly what was searched and ruled out.
- [At least 60% of the queue is big tech or large companies.]
- Soft rule: aim for about 2 active, full-time roles per company at a time (To apply, Applied, Interviewing). Going over is fine for a strong fit: show the role with a flag, never hide it. If a company states its own application limit, flag that and stick to it.

## Job verification
Every role gets a Verification status in Pipeline:
- **Verified:** opened the live posting, confirmed it's open and posted within 21 days. If the company's own careers site never shows posting dates (like Google and TikTok), confirming it's open there is enough. Flag it "no posting date" and leave Posting date blank.
- **Unverified:** couldn't open or confirm it
- **Expired:** closed or older than 21 days
- **Duplicate:** same job already in Pipeline (match on company + title + location, even if URLs differ)
- **Changed:** pay, responsibilities or requirements changed since last check (flag what changed)

**Older but still open:** roles older than 21 days stay Expired. If they're still open and score 75+, use them to reach the minimum, labeled as older. List the rest separately so I can pick ones to prep anyway.

Only Verified roles go into the application-ready queue, plus older ones I saved, picked or that are needed to reach the minimum. Every role must be confirmed open that day. Save a job description snapshot to `applications/<company>/job-description.md` and set Posting date.

## Outreach (every morning, with the queue)
For each A-tier role and each startup role, find ONE person to contact and draft the message:
- **Big companies:** the likely hiring manager (the lead on that team), a recruiter, or someone I know there. Draft a short LinkedIn note or referral request.
- **Startups / founder-posted roles:** the founder or hiring lead's X handle. Draft a short X DM.
- Under 60 words, my voice (`voice.md`), specific to the role. No em dashes.
- Save drafts with the kit. Put "Message [name/handle] on [LinkedIn/X]" in Next step. Set Referral status = Message drafted.
- Never send anything. After I send, I check the box on the morning list and the morning run sets Referral status = Sent.
- **Go follow:** for every prepped role, list up to 2 people for me to follow on X or connect with on LinkedIn, each with a checkbox. Once I check one, remind me 3 days later with a drafted message.
- Remind me to follow up once if there's no reply after 5 to 7 days.

## Notion Pipeline
Database: "Pipeline" in my Notion. Data source: `[YOUR PIPELINE DATA SOURCE ID, e.g. collection://...]`

Fields to fill: Company, Role, Link, Stage (To apply), Source (Job search system, Recruiter, or keep Saved by me), Type, Lane, Tier, Fit score, Resume version, Referral status, Salary range (base, and note total comp separately), Posting date, Verification, Skip reason (skips only), Notes, Next step.

Keep Stage (where an application is) separate from Skip reason (why a role was skipped).

## Commands

### /scan
**Sources:**
1. **Gmail job alerts** (last 3 days): [LinkedIn, Wellfound, Built In, Indeed, Glassdoor and any other job alert emails you get].
2. **Inbound recruiter messages** in Gmail (recruiters reaching out about roles): add to Pipeline with Source = Recruiter, score them, and draft a short reply for me. These are high priority.
3. **Company job boards:** run `templates/find_roles.py` first. It lists open roles from every board in `templates/boards.txt`. Then **Google site searches** for each target title, in [your cities] and remote US:
   - `site:jobs.ashbyhq.com`, `site:job-boards.greenhouse.io`, `site:boards.greenhouse.io`, `site:jobs.lever.co`, `site:myworkdayjobs.com`, `site:icims.com`, `site:jobs.smartrecruiters.com`
   - Main titles: [list the job titles you want, e.g. Content Marketing Manager, Social Media Manager, Creative Strategist].
4. **VC portfolio job boards** (public): a16z, General Catalyst, Sequoia, Lightspeed and similar.
5. **Pipeline rows** with Stage = To apply (including "Saved by me").

**Then:** verify, dedupe, apply hard disqualifiers, score, tier, and add to Pipeline. Track how many relevant, unique roles each source produces (for /weekly). Summarize: added by tier, manual review, skipped (one-line reasons), big-company share.

### /prep (runs overnight)
1. Run /scan.
2. **A-tier:** full /tailor kit + outreach draft.
3. **B-tier and Crossover:** best-fit lane resume + standard answers + custom answers where a question needs one. Crossover roles get the lane that best matches the actual responsibilities.
4. Run quality checks on every resume (see below).
5. Write `queue/YYYY-MM-DD.md` with four sections:
   - **Apply:** company, role, tier, score, link, files to upload, anything to know
   - **Outreach:** who to message, where (LinkedIn or X), the drafted message, and follow-ups due today
   - **Manual review:** 55 to 69 scores with a one-line reason each
   - **Older but still open:** 75+ scores past the 21-day limit, for me to pick from

### /tailor [link or Pipeline row]
1. Read the job description (careers page, or ask me to paste it).
2. Pick the lane with `lanes.md`. `facts.md` is a pool to choose from, not a list to fit in: pick only the bullets most relevant to this job. Reorder achievements to match the job's requirements. Never add facts not in `facts.md`.
3. Write `applications/[company]/resume.json`, then run `templates/resume_template.py` to make `[Company] - [Role] - Resume.pdf` (see File names below).
4. Write a "why this company" note (under 150 words) in my voice.
5. Fill standard answers from `answers.md` and draft any custom answers.
6. Fit check: flag hours, pay (base vs total), stage, and any experience gaps.
7. Update Pipeline (Lane, Tier, Fit score, Resume version, Salary range, Next step).

### File names (every resume and cover letter)
- Company first, then role, then what it is: `Acme - Content Marketing Manager - Resume.pdf`, `Acme - Content Marketing Manager - Cover Letter.pdf`
- Never put my name in the file name. My name stays at the top of the resume itself.
- Shorten a long role title so it's easy to scan. No slashes, colons or "&" in the name.
- Ready-made lane resumes get this name too, as a copy for that job. Never attach one under its lane name.

### Resume quality checks (every PDF)
- One page, ATS-readable (text-based, no tables or images), opens cleanly
- Titles and dates match facts.md exactly
- No fabricated achievements, no em dashes
- Contact info and links correct (from answers.md)
- Most relevant achievements first for this job
- Balanced roles: 2 to 5 bullets per role, with the most relevant role getting the most. Combine bullets that overlap and cut the rest.
- No leftover short lines: when a bullet or skills line wraps, the last line can't be just a word or a few words. Tighten it to one line or fill the second.
If a check fails, fix it before the resume goes into the queue.

### /applied [company]
Runs when I ask, or in the morning run when I check a job's box on the morning list.
Stage = Applied, Date applied = today, Last touch = today, Next step = "Follow up in 5 to 7 days".

### /interview [company or role]
Runs two ways:
- **Automatic, in the morning run:** when a role moves forward (Stage = Interviewing, or an email invites me to a recruiter screen, interview or next round), make a prep doc without being asked. Never change Stage from an email. Tell me and I'll update it. Steps are in `cloud-run.md`.
- **When I ask:** make it right away. If a prep doc for that role already exists, add to it instead of making a second one, and keep my notes.

1. Pull the job description snapshot and Pipeline notes.
2. Research the company and its team.
3. Identify the 5 most important requirements and match each to verified achievements.
4. List likely behavioral and functional questions.
5. Draft STAR answers from `stories.md` (only approved facts).
6. Flag gaps I should prepare to address.
7. Suggest thoughtful questions for the interviewer.
8. Write a one-page company and role briefing.
Save to `applications/[company]/interview-prep.md`. Covers recruiter screens, hiring manager interviews and later rounds.

### /weekly (I run it once a week)
Doesn't find or apply to jobs. It improves the system.
1. Read Pipeline (I keep Stage current as replies come in).
2. Report: applications, recruiter screens, interviews, offers, and conversion rates, broken down by lane, source, tier, resume version, and referral vs no referral. Account for application age (roles applied to this week haven't had time to respond).
3. Show morning skips with my reasons, and which sources produced the most relevant unique roles vs junk.
4. Read the "Notes for Claude" sections on that week's morning lists and job pages in Notion. Include any rule changes I asked for there in the proposals.
5. Check the scoring: did high scores get screens? Did I skip high-scoring roles?
6. Propose 2 to 3 changes (score weights, cutoffs, skip rules, sources, lanes) with the evidence for each. Don't recommend changes from tiny samples; say when there isn't enough data yet.
7. Only edit files after I approve each change. Log it in the Change log below.

## Writing style
- [Casual and confident, never robotic. Sounds like me.]
- Lead with results and numbers from facts.md.
- No em dashes. No buzzwords ("passionate," "synergy," "leverage," "delve").

## Change log
- [YYYY-MM-DD]: System created.
