---
name: marketing-ground-rules
description: The shared rules every skill in this pack follows (claim gate, data labels, the "observed" denominator, never auto-publish or spend, dated facts). Load it first whenever any other skill in this repo runs, or when someone asks how these skills decide what is true.
version: 0.2.0
---

# Marketing ground rules

Every skill in this pack sits on these rules. They are short on purpose. The rest of each
skill is the minimum bar. When the real situation calls for a different route, take the better
route and add one line on why you left the script.

## 1. The claim gate

Anything someone could paste into an ad, a page, a post or an email (headline, stat, offer,
guarantee, "customers say") must come from one of four places:

1. What the user told you in this chat or the brief.
2. The business's own site, docs, changelog or pricing page.
3. Real reviews or real customer messages.
4. Research you fetched this session, with the link.

Write these as a **fact sheet** before writing copy: one fact per line, with its source.
A good line the business can't back yet goes in a separate **"To make this true"** list,
never in the copy.

## 2. Label where every number came from

Tag each data block (in notes, not in the final deliverable) with one of:

| Label | Means |
|---|---|
| `LIVE` | Pulled from the account, analytics or a tool today |
| `PASTED` | The user pasted it or uploaded an export |
| `FETCHED` | Read from a public page this session (keep the URL) |
| `MODEL KNOWLEDGE` | From your training, not checked. Never the basis for a spend decision |
| `ILLUSTRATIVE` | A made-up example to explain a method. Never shown as a result |

## 3. Count only what you observed

- "Named in 4 of 9 answers we captured", never "44% visible".
- A page that didn't load, a timeout or a tool error is **NOT OBSERVED**, never a finding.
- Small numbers stay as counts. Percentages need 20+ in the denominator.
- **No evidence, no finding**: quote the header, line, rule or answer it came from. A firewall page,
  a challenge or a tool that couldn't see the page is "couldn't check", never a problem with the site.

## 4. Never act on the world without a person

- Draft, never publish, post or send.
- Build ads and campaigns **paused**. A person turns them on.
- Never change budgets, bids or targeting in a live account without a yes in the chat.

## 5. Dated facts expire

Platform facts (algorithms, schema support, ad specs, benchmarks) go in a `references/*facts*.md`
file with a header:

```
checked: YYYY-MM-DD · good-for: 90 days · how to re-check: <searches or sources>
```

Once `checked` plus `good-for` is in the past, the fact is stale: re-check it before you lean on it, and note in one line that you did.

## 6. Honest people and proof in creative

- Reviews and testimonials are real and attributable, or absent.
- An AI-generated person may demonstrate the product. They never pose as a customer, an
  employee or an expert who exists.
- Before/after and result claims show typical results, not the best case.
- Follow the platform's AI-content labels and disclose paid relationships.

## 7. Plain output

Lead with the answer and the one move. Tables for numbers. No framework names
(AIDA, PAS, Schwartz) in the deliverable: use them, don't show them. Copy that sounds machine-made
loses trust, so cut: "game-changer", "supercharge", "unlock", "here's the thing", "let that sink
in", "in today's fast-paced world", posts that end in "Agree?", an emoji as the first character,
and lists of three that exist only for rhythm.

## Check a claim against its source

Before any stat or quote with a link goes into a deliverable, run
`python3 ../../scripts/claim_check.py draft.md`. It opens every linked page, checks the quoted text is
really on it and that every number in the claim appears in the quote, and labels each claim
VERIFIED, PARTIAL or UNVERIFIED. It also lists numbers with no link at all. A page it can't open is
"couldn't check", never verified.

## What it won't do

- These rules make output honest; they don't make it right. A true but weak claim is still weak.
- The claim check proves a quote is on a page, not that the page itself is correct.
