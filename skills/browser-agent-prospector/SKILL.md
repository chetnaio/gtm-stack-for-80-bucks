---
name: browser-agent-prospector
description: Uses a Browser Use agent to find the right person at each tier A account from public pages (team and about pages, leadership pages, conference speaker lists, podcast guests, press releases, public GitHub orgs), returns name, title and the URL that proves it, and leaves logged-in LinkedIn to a person. Use when someone asks to find decision makers, who to contact at a company, the head of marketing at these accounts, or to automate prospect research with a browser agent.
when_to_use: find decision makers, who to contact at company, find head of marketing, browser agent prospecting, browser use leads, research contacts, find founders of companies
argument-hint: "[accounts CSV, tier A only] [the role you sell to]"
version: 0.1.0
---

# Browser agent prospector

Load `../marketing-ground-rules/SKILL.md` first. Run on tier A accounts only: a browser agent is the
slowest and most expensive step in the chain.

## Phase 1: decide the role

From the ICP: who signs and who feels the pain. Under 50 people that is usually the founder or the
head of the function. One primary and one backup per account, never the whole team.

## Phase 2: try the cheap path first

Most answers sit on pages a plain scrape already has: `/team`, `/about`, `/leadership`, the footer
of a press release. Search the Firecrawl Markdown first. Send the browser agent only where that failed.

## Phase 3: run the agent with a narrow task

Pin the version exactly (releases move fast): `pip install 'browser-use==1.0.12'`. Left to its defaults it
uses the hosted browser and model, so pass both, as below. Add an `agent-model` entry to `litellm-config.yaml`
that points at a model good at tool use; the small opener model is too weak to drive a browser.

```python
import os
from pydantic import BaseModel
from browser_use import Agent, Browser, ChatOpenAI

class Person(BaseModel):
    name: str
    title: str
    proof_url: str

task = ("Find the person who leads marketing at acme.com. Use only public pages: the company site, "
        "conference speaker pages, podcast pages, press releases. Do not log in anywhere. "
        "Return their name, exact title and the URL that shows it. If you can't prove it, say so.")
# Local Chromium, not the hosted browser (the default). LinkedIn is off limits to the agent.
browser = Browser("chromium", prohibited_domains=["linkedin.com"])
# Your own model through the LiteLLM proxy, not the hosted default.
llm = ChatOpenAI(model="agent-model", base_url="http://localhost:4000/v1", api_key=os.environ["LITELLM_MASTER_KEY"])
result = Agent(task, llm, browser=browser, output_model_schema=Person).run_sync(max_steps=25)
print(result.structured_output, result.cost_usd)
```

Check `result.judgement` after each run: it says whether the agent hit a block or a captcha and
whether it thinks it succeeded. Treat a blocked run as no answer.

## Phase 4: LinkedIn stays human

LinkedIn's User Agreement forbids scraping and automated activity, and accounts that do it get
restricted. The agent builds a LinkedIn search URL per account (company + title); a person opens
it and confirms. https://www.linkedin.com/legal/user-agreement

## Output

Adds `first_name,last_name,title,proof_url,found_by` (`page`, `agent`, `person`) to the accounts
file, plus a note: found per method, cost per found person, accounts with no answer.
Emails come from your verify step (see `signal-lead-list` in gtm-engineering-skills), never guessed.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Find the head of growth at our 31 tier A accounts."

```markdown
Found 26 of 31: 17 from team pages (free), 7 by the agent ($0.04 each), 2 by hand on LinkedIn.
5 with no public answer: left blank, not guessed.
```

## What it won't do

- Log in to LinkedIn or any site with your account, or run with `sensitive_data` for a scrape.
- Guess an email pattern and mark it verified.
- Return a name without the URL that proves the title.
