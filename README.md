<p align="center"><img src="assets/hero.svg" alt="GTM Stack for 80 Bucks: Outbound that runs on the AI plan you already pay for, plus one ~$80 server. No new seats" width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/skills-11-0B0B14?style=for-the-badge&labelColor=1a1a2e"> <img src="https://img.shields.io/badge/version-0.1.3-0B0B14?style=for-the-badge&labelColor=1a1a2e"> <img src="https://img.shields.io/badge/license-MIT-0B0B14?style=for-the-badge&labelColor=1a1a2e"> <a href="https://runable.com"><img src="https://img.shields.io/badge/best_on-Runable-6D28D9?style=for-the-badge&labelColor=1a1a2e"></a></p>

<h3 align="center">Runs on the AI plan you already pay for. No new seats.</h3>
<p align="center">Your agent finds the lead, checks they're hiring, writes the line and sends it.<br>The per-seat lead, enrichment and sending bills become one ~$80/mo server you own.<br><sub>Crawl4AI · Firecrawl · Browser Use · Qdrant · LiteLLM · n8n · Postal. A person approves before anything sends.</sub></p>

<p align="center"><a href="#-install-in-10-seconds"><b>Install</b></a> &nbsp;·&nbsp; <a href="#the-skills"><b>Skills</b></a> &nbsp;·&nbsp; <a href="#the-chain"><b>The chain</b></a> &nbsp;·&nbsp; <a href="#see-what-you-get"><b>Sample output</b></a> &nbsp;·&nbsp; <a href="#-all-packs"><b>All packs</b></a></p>

<br>

## ⚡ Install in 10 seconds

```bash
npx skills add chetnaio/gtm-stack-for-80-bucks
```

<table>
<tr><td>🟣 <b>Runable</b></td><td>Say <i>"install the skills from github.com/chetnaio/gtm-stack-for-80-bucks"</i> in any chat. They're saved to your account and used everywhere.</td></tr>
<tr><td>🟠 <b>Claude Code</b></td><td><code>/plugin marketplace add chetnaio/gtm-stack-for-80-bucks</code> then <code>/plugin install gtm-stack-for-80-bucks</code></td></tr>
<tr><td>⚪ <b>Cursor · Codex · Gemini CLI</b></td><td><code>npx skills add chetnaio/gtm-stack-for-80-bucks</code>, or copy a folder from <code>skills/</code></td></tr>
</table>

> [!TIP]
> Start with `oss-gtm-stack`. It tells you which paid tools are worth replacing, what the self-hosted version really costs a month, and gives you the compose file.

<br>

<a id="the-skills"></a>
<img src="assets/h-the-skills.svg" width="100%" alt="The skills">

<p align="center"><a href="skills/marketing-ground-rules/SKILL.md"><img src="assets/cards/marketing-ground-rules.svg" width="49%" alt="marketing-ground-rules: Shared rules: claim gate, data labels, count only what you saw, nothing goes live without a person, dated facts"></a> <a href="skills/brand-context/SKILL.md"><img src="assets/cards/brand-context.svg" width="49%" alt="brand-context: Start here. Writes ./brand/ (product, buyer words, voice, proof, competitors) that every other skill reads"></a></p>
<p align="center"><a href="skills/oss-gtm-stack/SKILL.md"><img src="assets/cards/oss-gtm-stack.svg" width="49%" alt="oss-gtm-stack: Map paid lead, enrichment and sending tools to open-source ones, the real monthly cost, licenses and a compose file"></a> <a href="skills/crawl4ai-lead-scrape/SKILL.md"><img src="assets/cards/crawl4ai-lead-scrape.svg" width="49%" alt="crawl4ai-lead-scrape: Company lists from directories, sponsor and member pages with Crawl4AI, de-duped, robots.txt respected"></a></p>
<p align="center"><a href="skills/firecrawl-account-research/SKILL.md"><img src="assets/cards/firecrawl-account-research.svg" width="49%" alt="firecrawl-account-research: Each company site turned into a fixed profile with a source URL on every field, self-hosted"></a> <a href="skills/hiring-signal-agent/SKILL.md"><img src="assets/cards/hiring-signal-agent.svg" width="49%" alt="hiring-signal-agent: Who&#x27;s hiring for the roles that mean they need you, from public Greenhouse, Lever and Ashby boards"></a></p>
<p align="center"><a href="skills/qdrant-icp-match/SKILL.md"><img src="assets/cards/qdrant-icp-match.svg" width="49%" alt="qdrant-icp-match: How much each account looks like your best customers, gated and combined with live signals"></a> <a href="skills/browser-agent-prospector/SKILL.md"><img src="assets/cards/browser-agent-prospector.svg" width="49%" alt="browser-agent-prospector: A Browser Use agent finds the right person from public pages, with proof. LinkedIn stays human"></a></p>
<p align="center"><a href="skills/litellm-opener-writer/SKILL.md"><img src="assets/cards/litellm-opener-writer.svg" width="49%" alt="litellm-opener-writer: One true first line per lead from its own evidence, on cheap or local models, every line checked"></a> <a href="skills/n8n-outbound-loop/SKILL.md"><img src="assets/cards/n8n-outbound-loop.svg" width="49%" alt="n8n-outbound-loop: The whole chain as an importable n8n workflow, with a person&#x27;s approval before anything sends"></a></p>
<p align="center"><a href="skills/postal-self-hosted-sending/SKILL.md"><img src="assets/cards/postal-self-hosted-sending.svg" width="49%" alt="postal-self-hosted-sending: Postal mail server, every DNS record, warm-up, sender rules and an honest go or no-go"></a></p>

<details>
<summary><b>🧮 6 scripts</b>, plain Python with nothing to install</summary>

<br>

| Script | Does |
|---|---|
| `scripts/hiring_check.py` | Who's hiring for your roles, from public Greenhouse, Lever and Ashby boards, with the post link |
| `scripts/icp_match.py` | How much each account looks like your best customers (TF-IDF, no installs) |
| `scripts/stack_cost.py` | Self-hosted cost next to what you pay now, upkeep hours included |
| `scripts/signal_score.py` | Scores and tiers a lead CSV from dated buying signals, with decay |
| `scripts/inbox_math.py` | Domains, inboxes and warm-up ramp for a cold email volume |
| `scripts/claim_check.py` | Opens every linked source in a draft and checks the quote and numbers are really there |

</details>

<br>

<a id="the-chain"></a>
<img src="assets/h-the-chain.svg" width="100%" alt="The chain">

| Step | Agent | Tool | Hands on |
|:-:|---|---|---|
| 1 | `crawl4ai-lead-scrape` | Crawl4AI | `scrape.csv`: companies with the page they came from |
| 2 | `firecrawl-account-research` | Firecrawl + a cheap model | `accounts.csv`: what they sell, pricing, careers page, a URL per fact |
| 3 | `hiring-signal-agent` | public job-board APIs | `hiring.csv`: matching posts, dated, linked |
| 4 | `qdrant-icp-match` | Qdrant (or the free script) | `scored.csv`: match, nearest customer, tier |
| 5 | `browser-agent-prospector` | Browser Use, tier A only | the right person and the page that proves it |
| 6 | `litellm-opener-writer` | LiteLLM → local or cheap model | one checked first line per lead |
| 7 | a person | | approves the batch |
| 8 | `postal-self-hosted-sending` | Postal | sends, capped, stops on reply |

`n8n-outbound-loop` runs steps 1 to 8 every weekday morning. Run it by hand once first.

**What "free" means here:** the software costs nothing. Servers, model tokens and domains don't, and someone has to keep it running. `stack_cost.py` puts that next to your current bill, and sometimes the honest answer is to keep a paid tool.

<br>

<a id="see-what-you-get"></a>
<img src="assets/h-see-what-you-get.svg" width="100%" alt="See what you get">

```markdown
## Outbound run · agencies hiring paid media · 14 Dec 2026

The read: 412 scraped, 23 hiring for paid social in the last 45 days, 21 openers passed the check.

| Step | In | Out | Cost |
|---|---|---|---|
| Scrape (Crawl4AI) | 18 pages | 377 domains | server time |
| Hiring check | 356 | 23 hiring · 215 unknown | $0 |
| Match + tier | 288 after gates | tier A 23 | $0 |
| Openers (91% local) | 23 | 21 · 2 SKIP | $0.01 |

Next move: approve the 21, send from 3 warm inboxes at 30 a day each.
```

**Say this to your agent:**

| | |
|:-:|---|
| 1 | *We pay $1,400 a month for lead and email tools. Can we do it on open source?* |
| 2 | *Which of these 356 agencies are hiring paid media people right now?* |
| 3 | *Find companies like our 15 best customers in this list* |
| 4 | *Build the n8n workflow that runs this every morning, with my approval before sending* |

<br>

<a id="run-it-on-runable"></a>
<img src="assets/h-run-it-on-runable.svg" width="100%" alt="Run it on Runable">

<p align="center"><a href="https://runable.com"><img src="assets/runable.svg" width="100%" alt="Best on Runable: every top model, 3,000+ plugins, a real browser, ad launches, creative and schedules"></a></p>

The skills work in any agent. On [Runable](https://runable.com) they go further: it has a computer to run the compose file on, a real browser for the prospecting step, and schedules that re-run the chain every morning and send you the batch to approve.

<br>

<img src="assets/h-how-they-think.svg" width="100%" alt="How they think">

| | Rule | In practice |
|:-:|---|---|
| 🎯 | **Decide, don't list** | Every skill ends with one read and one move, not 40 best practices |
| 🏷️ | **Every number is labelled** | `OBSERVED` from your data · `ESTIMATED` from a tool · `MODEL KNOWLEDGE` unverified |
| 🔗 | **A fact needs its URL** | Every scraped field and every first line carries the page it came from, or it's left blank |
| ✋ | **A person ships it** | Nothing sends without an approval. LinkedIn stays manual. A block is a no |
| 📁 | **Files, not chat** | Each agent writes a CSV to `./campaigns/outbound/` so the next one builds on it |

<br>

## 🧩 All packs

<table><tr><td align="center" width="33%"><a href="https://github.com/chetnaio/one-person-marketing-team"><b>🧩 one-person-marketing-team</b></a><br><sub>Everything, 33 skills</sub></td><td align="center" width="33%"><a href="https://github.com/chetnaio/get-cited-by-chatgpt"><b>🤖 get-cited-by-chatgpt</b></a><br><sub>Get named and cited by ChatGPT, Perplexity, Gemini and AI Overviews</sub></td><td align="center" width="33%"><a href="https://github.com/chetnaio/outrank-anyone"><b>🗺️ outrank-anyone</b></a><br><sub>Keyword plans, briefs, programmatic pages and technical checks that make a decision</sub></td></tr><tr><td align="center" width="33%"><a href="https://github.com/chetnaio/google-ads-autopilot"><b>🔎 google-ads-autopilot</b></a><br><sub>Audit, mine search terms, diagnose CPA and build campaigns that can learn</sub></td><td align="center" width="33%"><a href="https://github.com/chetnaio/meta-ads-autopilot"><b>📱 meta-ads-autopilot</b></a><br><sub>Facebook and Instagram ads where the creative does the targeting</sub></td><td align="center" width="33%"><a href="https://github.com/chetnaio/fix-my-landing-page"><b>⚖️ fix-my-landing-page</b></a><br><sub>Positioning, landing pages, A/B maths and posts that earn the click</sub></td></tr><tr><td align="center" width="33%"><a href="https://github.com/chetnaio/pipeline-on-autopilot"><b>🧲 pipeline-on-autopilot</b></a><br><sub>Signal-based outbound, DMs, tracking, attribution and the stack that moves leads</sub></td><td align="center" width="33%"><a href="https://github.com/chetnaio/gtm-stack-for-80-bucks"><b>🛠️ gtm-stack-for-80-bucks</b></a><br><sub>Outbound on the AI plan you already pay for, plus one ~$80 server</sub><br><sub><b>← you are here</b></sub></td></tr></table>

Pairs with [pipeline-on-autopilot](https://github.com/chetnaio/pipeline-on-autopilot): `icp-signal-map`, `signal-lead-list` and `cold-email-sequence` live there.

## 🔄 Updating

I use these on real work every week. When one gets something wrong, I fix it, bump its `version`, add a changelog line and commit as `skill-name: what changed`. ⭐ Star or watch to get updates.

<br>

<p align="center"><sub>Made by <a href="https://github.com/chetnaio"><b>Chetna Sharma</b></a> · MIT License</sub></p>
