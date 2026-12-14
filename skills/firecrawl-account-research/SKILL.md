---
name: firecrawl-account-research
description: Turns each company's website into a short, structured account profile (what they sell, who to, pricing model, team size clues, tools they use, recent news, careers page) with a self-hosted Firecrawl server or Firecrawl Local plus a cheap model, so outreach and scoring work from facts, each with the URL it came from. Use when someone asks to enrich a company list, research accounts, scrape company websites into data, build account profiles, or replace a paid enrichment tool.
when_to_use: enrich company list, account research, company profile from website, firecrawl enrichment, scrape company sites, clay alternative enrichment, research accounts before outreach
argument-hint: "[CSV of domains] [what you want to know about each]"
version: 0.1.0
---

# Firecrawl account research

Load `../marketing-ground-rules/SKILL.md` first.

## Phase 1: choose how to run Firecrawl

| Option | Gives | Needs |
|---|---|---|
| Firecrawl Local (`cargo install firecrawl-local`) | scrape, crawl and map to Markdown on your machine | Rust, a local Chrome for JS pages |
| Self-hosted server (Docker Compose from the repo) | the API on `:3002` with queues and workers | Redis, PostgreSQL, a browser service, about 4 GB RAM |

Structured JSON from a schema is a Firecrawl Cloud feature, so in both self-hosted setups get
Markdown from Firecrawl and do the extraction yourself with a model through LiteLLM. Set
`FIRECRAWL_CLOUD=off` on Firecrawl Local if nothing may leave your machine.

## Phase 2: fetch only the pages that answer the questions

Per domain: `map` the site, then scrape at most 5 pages: home, pricing, about or team, careers,
and the newest blog or changelog post. Fifty pages per company is slow and adds nothing.

```bash
firecrawl-local map https://acme.com | grep -E "pricing|about|team|careers|blog|changelog" | head -5
firecrawl-local scrape https://acme.com/pricing --markdown > pages/acme.com/pricing.md
```

## Phase 3: extract a fixed profile

Send the Markdown to a cheap model with this schema and the rule "only from the text; unknown if
it isn't there":

```
domain, sells (one line), sells_to, pricing_model (free/self-serve/sales-led/unknown),
price_from, team_size_clue, tools_seen, latest_news + date, careers_url, evidence {field: url}
```

Every filled field needs its URL in `evidence`. A field with no URL becomes `unknown`.
Spot-check 10 rows by hand against the pages before trusting the batch.

## Output

`./campaigns/outbound/accounts-<date>.csv` (one row per domain, the fields above) and
`./campaigns/outbound/accounts-<date>.md`: coverage per field (e.g. pricing found for 61%), the
spot-check result, and failed domains with the reason (blocked, timeout, no site).

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Research these 120 domains before we write to them."

```markdown
120 domains · 114 fetched · 6 blocked
Coverage: sells 100% · pricing model 74% · careers page 58% · latest news 41%
Spot check: 10 of 10 correct on "sells", 1 wrong price (old pricing page cached).
```

## What it won't do

- Guess a field the pages don't state.
- Use Cloud-only features while calling the setup self-hosted.
- Crawl past robots.txt (Firecrawl respects it by default; keep it on).
