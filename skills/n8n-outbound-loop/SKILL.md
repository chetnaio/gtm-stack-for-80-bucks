---
name: n8n-outbound-loop
description: Builds the n8n workflow that runs the outbound chain on a schedule (scrape, research, hiring check, score, write openers, wait for a person's approval, send, log, stop on reply) as an importable JSON with one node per agent, error handling and a daily cap. Use when someone asks to automate outbound with n8n, chain the lead agents, build a find-enrich-send workflow, run the pipeline every morning, or connect Crawl4AI, Firecrawl, LiteLLM and a mail server.
when_to_use: n8n outbound workflow, automate outbound n8n, chain agents n8n, scrape enrich send workflow, lead gen automation, n8n cold email, daily outbound pipeline, self hosted automation
argument-hint: "[which steps you run today] [daily send cap]"
version: 0.1.0
---

# n8n outbound loop

Load `../marketing-ground-rules/SKILL.md` first.

Automate a loop you've already run by hand once. Automating a broken loop just breaks it faster.

## Phase 1: the shape

```
Schedule (weekdays 07:00)
 → Crawl4AI: new rows from sources        (HTTP Request → :11235/crawl)
 → De-dupe against the sheet              (Code)
 → Hiring check                           (HTTP Request ×3 boards, or Execute Command hiring_check.py)
 → Research + score                       (HTTP Request → Firecrawl / Code)
 → Openers                                (HTTP Request → LiteLLM :4000)
 → Approval: post the batch to a person   (Slack / email, then Wait for webhook)
 → Send approved rows, capped per inbox   (Send Email via SMTP to Postal, or your sender)
 → Log every send                         (Sheet / Postgres)
Reply webhook from the mail server → mark the lead stopped
```

## Phase 2: build it

1. Import `references/outbound-loop.json` (Workflows → Import from file). It has the nodes above
   wired with placeholder URLs and credentials, and the approval Wait node.
2. Replace every `YOUR_` value, and add credentials in n8n (never paste keys into nodes).
3. Set the cap in the "Daily cap" node from `inbox_math.py`, not from ambition.
4. Turn on an error workflow that messages you when any node fails.

## Phase 3: rules the workflow enforces

- Nothing sends without the approval webhook. The Wait node times out to "don't send".
- A lead that replied, bounced or unsubscribed is never emailed again; check before every send.
- Pause an inbox when its bounce rate goes over 2% or spam complaints over 0.1% (the same stop rules as `cold-email-sequence`).
- One run a day. Re-running the same day must be a no-op (the de-dupe step makes sure).

## Phase 4: test before switching on

Run it manually with 5 rows that go to your own addresses. Check each node's output, the log row
and the reply stop. Then schedule it.

## Output

The workflow JSON, filled in, at `./campaigns/outbound/n8n/outbound-loop.json`, plus a run sheet: what each
node does, its credentials, the cap, the test result and who approves batches.

## Example

_Illustrative: it shows the shape of the output, not a real result._

```markdown
Test run (5 rows to own inboxes): 9 of 9 nodes passed · approval held 4 min · 5 sent · 5 logged
Reply from test lead stopped follow-up 2. Scheduled weekdays 07:00, cap 90/day.
```

## What it won't do

- Send without a person approving the batch.
- Retry a failed send in a loop.
- Store API keys in node fields or the exported JSON.
