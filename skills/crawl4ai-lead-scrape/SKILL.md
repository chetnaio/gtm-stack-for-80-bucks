---
name: crawl4ai-lead-scrape
description: Pulls a company list from public directories, marketplaces, member lists, conference sponsor pages and "customers" pages with Crawl4AI, extracts name, domain, category and the page it came from into a de-duplicated CSV, and respects robots.txt and rate limits. Use when someone asks to scrape a directory for leads, build a company list for free, crawl a listing site, pull every exhibitor or member, or replace a paid lead database.
when_to_use: scrape directory for leads, free lead list, crawl listing site, scrape exhibitors, scrape member directory, company list from website, crawl4ai leads, replace apollo database
argument-hint: "[directory URL or the kind of list] [ICP in a sentence]"
version: 0.1.0
---

# Crawl4AI lead scrape

Load `../marketing-ground-rules/SKILL.md` first. Read `./campaigns/outbound/icp-signal-map.md` if it exists.

## Phase 1: pick sources where the ICP already gathered

Best to worst: a list that is itself a signal (sponsors of a niche event this quarter, a
marketplace's "new this month", an integration directory for a tool they'd use), then niche
directories, then broad ones. A list everyone scrapes is a list everyone emails.

For each source, check before crawling:
1. `robots.txt` allows the paths. Crawl4AI can enforce it: `CrawlerRunConfig(check_robots_txt=True)`.
2. The terms don't forbid scraping. If they do, drop the source.
3. Pagination: page numbers, a "load more" button or infinite scroll.

## Phase 2: extract with CSS, not an LLM

Listing pages repeat one card. Read one page's HTML, write a `JsonCssExtractionStrategy` schema
(`baseSelector` for the card, fields for name, link, category, location) and run it. It's free,
fast and gives the same answer every time. Use an LLM extraction only when the cards don't repeat.

```python
import asyncio, json
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig, CacheMode, JsonCssExtractionStrategy

schema = {"name": "companies", "baseSelector": ".listing-card", "fields": [
    {"name": "company", "selector": "h3", "type": "text"},
    {"name": "url", "selector": "a", "type": "attribute", "attribute": "href"},
    {"name": "category", "selector": ".tag", "type": "text"}]}

async def main(urls):
    cfg = CrawlerRunConfig(extraction_strategy=JsonCssExtractionStrategy(schema),
                           cache_mode=CacheMode.BYPASS, check_robots_txt=True)
    async with AsyncWebCrawler() as c:
        for r in await c.arun_many(urls, config=cfg):
            if r.success: print(r.url, json.loads(r.extracted_content))
asyncio.run(main([f"https://example-directory.com/agencies?page={i}" for i in range(1, 6)]))
```

Server version: the Docker image answers on `:11235` (`POST /crawl`), so n8n can call it over HTTP.

Be polite: a few pages a second at most per site, and stop on 429 or a block page. Speed
isn't the bottleneck; a burned IP is.

## Phase 3: clean and de-dupe

1. Resolve each listing link to the company's own domain (follow the "website" link, not the directory URL).
2. Normalise domains (lowercase, no `www.`, no path) and de-dupe across sources.
3. Drop current customers, open deals and do-not-contact lists. Ask for them; never guess.
4. Keep `source_url` and `scraped_on` on every row. No source, no row.

## Output

`./campaigns/outbound/scrape-<date>.csv`:

```
domain,company,category,location,source_url,scraped_on
```

Plus a short note: pages crawled, rows found, after de-dupe, blocked or skipped sources and why.
Next: `firecrawl-account-research` on the rows, or `hiring-signal-agent` to sort by who's hiring.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Get every agency listed in this partner directory."

```markdown
Crawled 18 pages · 412 cards · 377 unique domains · 21 dropped (customers or no website)
Skipped 1 source: its terms ban automated access.
Saved ./campaigns/outbound/scrape-1214.csv. Next: hiring check on all 356.
```

## What it won't do

- Scrape behind a login, or a site whose robots.txt or terms say no.
- Collect personal emails or phone numbers from listings.
- Rotate proxies to get past a block. A block is a no.
