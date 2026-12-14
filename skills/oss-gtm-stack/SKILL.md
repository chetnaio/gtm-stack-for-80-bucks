---
name: oss-gtm-stack
description: Plans and stands up a self-hosted outbound stack on free open-source tools (Crawl4AI, Firecrawl, Browser Use, Qdrant, LiteLLM, n8n, Postal) in place of paid lead, enrichment and sending tools, with a docker compose file, the real monthly cost, each tool's license and the order to switch things over. Use when someone asks for a free alternative to Apollo, Clay or Instantly, an open-source GTM stack, self-hosted outbound, "stop paying for lead tools", or how to chain scraping, enrichment and sending agents.
when_to_use: free apollo alternative, clay alternative open source, instantly alternative, open source gtm stack, self hosted outbound, cheap lead gen stack, replace saas with open source, chain scraping agents
argument-hint: "[what you pay for today, monthly] [leads per month you need]"
version: 0.1.0
---

# Open-source GTM stack

Load `../marketing-ground-rules/SKILL.md` first. Read `./brand/` if it exists.

The software is free. The stack isn't: you pay for a server, model tokens, sending domains and
your own time keeping it alive. This skill makes that trade visible, then builds it.

## Phase 1: what each job maps to

| Job | Paid tool it replaces | Open-source tool | License |
|---|---|---|---|
| Pull companies from directories and lists | lead databases | Crawl4AI | Apache-2.0 |
| Turn a company site into clean text | enrichment scrapers | Firecrawl (self-hosted) | AGPL-3.0 |
| Click through sites that need a real browser | browser automation add-ons | Browser Use | MIT |
| Match leads to your best customers | ICP scoring | Qdrant (only past ~5,000 leads) | Apache-2.0 |
| Write first lines on cheap or local models | AI writing add-ons | LiteLLM proxy | MIT outside its enterprise folder |
| Run the loop on a schedule | workflow tools | n8n | Sustainable Use License |
| Send the email | sending platforms | Postal (see `postal-self-hosted-sending`) | MIT |
| Find who's hiring | hiring signal feeds | public job-board APIs, `hiring-signal-agent` | none needed |

License notes that change a decision:
- **Firecrawl is AGPL-3.0**: fine to run for your own team. If you change it and offer it to others
  as a service, you must publish your changes.
- **n8n's Sustainable Use License** allows internal business use. Reselling n8n as a hosted product isn't allowed.
- Every tool here leaves the scraping rules to you: robots.txt, terms of use and privacy law still apply.

## Phase 2: cost it honestly

Run `python3 ../../scripts/stack_cost.py --saas <monthly spend today> --leads <per month>`. It prints
server, model and domain costs next to what they pay now, plus the hours a month of upkeep.
If the saving is under the cost of 5 hours of their time a month, say so and suggest keeping the
paid tool for that job. Mixed stacks are fine: self-host scraping, keep a paid sender.

## Phase 3: stand it up

1. One Linux server with 8 GB RAM covers Crawl4AI, Qdrant, LiteLLM and n8n. Postal needs its own
   server (4 GB, 2 cores, outbound port 25 open). Firecrawl's full server brings its own Redis,
   PostgreSQL and browser service, so give it 4 GB more or run it later.
2. Copy `references/docker-compose.yml` and `../litellm-opener-writer/references/litellm-config.yaml` into one folder, fill `.env`, run `docker compose up -d`.
3. Check each service answers: Crawl4AI `:11235/health`, Qdrant `:6333/healthz`,
   LiteLLM `:4000/health/liveliness`, n8n `:5678`.
4. Keep every port except n8n's behind a firewall or VPN. None of these should be open to the internet.

## Phase 4: chain the agents

The trick is small agents with one job each, handing a file to the next:

`crawl4ai-lead-scrape` → `firecrawl-account-research` → `hiring-signal-agent` → `qdrant-icp-match`
→ `browser-agent-prospector` (tier A only) → `litellm-opener-writer` → a person approves → `postal-self-hosted-sending`.

`n8n-outbound-loop` wires them on a schedule. Build it by hand once before you automate it.

## Output

`./campaigns/oss-stack/plan.md`: the job map with what they keep paid, the cost table, the compose
file filled in, the health check results and the switch-over order (scraping first, sending last).
End with the read (monthly saving and upkeep hours) and one move.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "We pay about $1,400 a month for lead and email tools. Can we do it on open source?"

```markdown
Read: ~$1,240/mo saved (ESTIMATED) for ~6 hours/month upkeep. Worth it for scraping and scoring.
Keep the paid sender until Postal's IP is warm (week 6).
Server $48 · models $35 · 6 domains $9/mo · Postal server $24 → $116/mo
Move: stand up Crawl4AI + n8n this week, run one list end to end by hand.
```

## What it won't do

- Promise $0: servers, tokens and domains cost money, and upkeep costs hours.
- Automate logged-in LinkedIn or any site whose terms forbid it.
- Expose a service to the internet without auth.
