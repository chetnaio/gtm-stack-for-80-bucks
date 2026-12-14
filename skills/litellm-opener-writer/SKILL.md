---
name: litellm-opener-writer
description: Writes one personal first line per lead from that lead's own evidence (a job post, a pricing change, a launch, a podcast quote) through a LiteLLM proxy that sends the work to a local or cheap model and falls back to a stronger one, with a budget cap, a claim check on every line and the cost per 1,000 openers. Use when someone asks for personalised openers at scale, AI first lines, cheap models for outreach copy, a LiteLLM setup for outbound, or to cut the cost of AI personalisation.
when_to_use: personalized openers, ai first lines cold email, personalization at scale, cheap llm outreach, litellm setup, local model cold email, cut ai personalization cost, icebreakers
argument-hint: "[scored leads CSV with evidence] [offer in a sentence]"
version: 0.1.0
---

# LiteLLM opener writer

Load `../marketing-ground-rules/SKILL.md` first. Read `./brand/voice.md` if it exists.

A first line is only personal if it names something true about them that you could only know by
looking. No evidence, no opener: the lead gets the plain version of the email.

## Phase 1: route models through LiteLLM

Copy `references/litellm-config.yaml`. It defines two names your code calls:
- `opener-cheap`: a local model on Ollama, falling back to a small paid model if it's down.
- `opener-check`: a stronger model that only grades lines, never writes them.

Start it with `litellm --config litellm-config.yaml --port 4000` (or the compose file in
`oss-gtm-stack`). Every call goes to `http://localhost:4000/v1/chat/completions` in the OpenAI
format, so swapping models never touches your code. Set a key budget so a loop can't run up a bill.

## Phase 2: write from evidence only

Per lead, send only: first name, company, the one freshest piece of evidence with its date and
URL, and the offer. Prompt rules:
1. One sentence, under 25 words, about them, not you.
2. Name the specific thing (the post title, the launch, the number on their page).
3. No flattery words (love, impressed, amazing), no "I noticed", no questions.
4. If the evidence doesn't support a line, return `SKIP`.

## Phase 3: check every line

1. `opener-check` grades each line against its evidence: true / stretched / false. Anything but
   true is rewritten once, then skipped.
2. Run the batch through `python3 ../../scripts/claim_check.py openers.txt`.
3. A person reads 20 at random. If 2 or more are off, fix the prompt and re-run; don't patch by hand.

## Phase 4: cost

LiteLLM logs spend per call. Report cost per 1,000 openers and how many fell back to the paid model.
A local model costs server time, not $0: say which.

## Output

`./campaigns/outbound/openers-<date>.csv` with `domain,first_name,opener,evidence_url,model,grade`, and a
note: written, skipped (no evidence), rewritten, failed check, cost per 1,000, sample of 5.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Lead evidence:** Greenhouse post "Senior Paid Social Manager", 3 days ago.

```
Saw Northwind is hiring its first senior paid social manager, so I'm guessing Meta is about to get more budget.
```

```markdown
300 leads · 241 openers · 59 SKIP (no fresh evidence) · 12 rewritten · 0 false after check
Cost: $0.38 per 1,000 on the fallback model (ESTIMATED); 91% ran locally.
```

## What it won't do

- Invent a detail, a mutual connection or a compliment.
- Write the whole email. The body comes from `cold-email-sequence` (gtm-engineering-skills).
- Send anything. A person approves the batch first.
