---
name: hiring-signal-agent
description: Checks whether each company is hiring for the roles that signal they need you, straight from the public job-board APIs of Greenhouse, Lever and Ashby (no scraping, no keys), with the posting title, date and link as proof, and turns it into dated signal points. Use when someone asks which companies are hiring, to check job posts for a list, find accounts hiring a growth marketer or SDR, add a hiring signal to leads, or build the "is this company hiring" agent.
when_to_use: which companies are hiring, hiring signal, check job posts, companies hiring growth marketer, job postings as buying signal, hiring intent, greenhouse lever ashby jobs
argument-hint: "[CSV of domains or board names] [roles that signal a need]"
version: 0.1.0
---

# Hiring signal agent

Load `../marketing-ground-rules/SKILL.md` first.

A job post is a company saying in public what it's about to spend on. "Hiring a growth marketer"
means they feel the pain you solve, this quarter.

## Phase 1: the roles that signal need

Write 3 to 6 title patterns tied to your offer, and the ones that mean "not now":

- Need: `growth market`, `performance market`, `demand gen`, `paid (social|search|media)`
- Not now: they're hiring the agency you'd replace, or a head of the function started last month (wait 60 days).

## Phase 2: find each company's board

Most careers pages link to one of these. The board name is in the link:

| Board | Link looks like | Public API (no key) |
|---|---|---|
| Greenhouse | `boards.greenhouse.io/<name>` | `https://boards-api.greenhouse.io/v1/boards/<name>/jobs` |
| Lever | `jobs.lever.co/<name>` | `https://api.lever.co/v0/postings/<name>?mode=json` |
| Ashby | `jobs.ashbyhq.com/<name>` | `https://api.ashbyhq.com/posting-api/job-board/<name>` |

Get the careers URL from `firecrawl-account-research`. No board found: mark `unknown`, never `not hiring`.

## Phase 3: run the check

```bash
python3 ../../scripts/hiring_check.py accounts.csv --roles "growth market|performance market|demand gen" --days 45
```

It tries the board name you give (or guesses it from the domain) on all three boards, keeps the
biggest when a name exists on more than one (set `board` from the careers link to be sure), keeps posts
matching the roles from the last N days, and writes `hiring.csv` with
`domain,board,open_roles,matches,newest_match_title,newest_match_date,proof_url`.

Points for `signal_score.py`: a matching post in the last 30 days is the strongest signal on most
ladders. Use the points from `icp-signal-map` if they exist; otherwise +30 under 30 days, +15 up to 60.

## Output

`./campaigns/outbound/hiring-<date>.csv` and a note: checked, board found, hiring for a match, and the
top 10 by newest match with the title and link. These links go straight into the first line.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Which of these 356 agencies are hiring paid media people?"

```markdown
Board found for 141 of 356 · 23 have a matching post in the last 45 days
Newest: "Senior Paid Social Manager" at northwind.io, 3 days ago (link)
215 unknown: no public board. Not counted as "not hiring".
```

## What it won't do

- Scrape LinkedIn Jobs or Indeed, whose terms forbid it.
- Call a company "not hiring" because it has no board we can read.
- Use a post older than the window as a fresh signal.
