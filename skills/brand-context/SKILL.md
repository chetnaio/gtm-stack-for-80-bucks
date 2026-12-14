---
name: brand-context
description: The start-here skill. Interviews briefly and reads the site to write ./brand/ files (product, buyer and their words, voice, proof, competitors, offers, ads rules) that every other skill in this pack reads, so nobody re-asks the same questions. Use first on a new brand or client, when someone says set up the brand, start here, onboard a client, or when another skill finds ./brand/ missing.
when_to_use: start here, set up brand, new client onboarding, brand context, brand profile, who is our customer, voice guide, before any marketing task on a new brand
argument-hint: "[brand name] [website]"
version: 0.2.0
---

# Brand context (start here)

Load `../marketing-ground-rules/SKILL.md` first.

## Steps

1. **Read before asking.** Fetch the home, pricing, about, 2 product pages, the changelog, and
   reviews (G2, Product Hunt, app stores, Trustpilot, Reddit mentions). Draft everything you can.
2. **Ask once**, only for what the site can't say (one message, at most 6 questions):
   main buyer and the one job they hire it for · the top 3 competitors as the buyer sees them ·
   current goal (signups, revenue, awareness) and budget band · claims that must never be made ·
   proof they can share (numbers, customers, quotes) · channels in use.
3. **Write the files**:

```
brand/
  product.md      what it is in one sentence, features → outcomes, pricing (dated)
  buyer.md        who, the job, triggers, objections, and VERBATIM phrases with source
  voice.md        how it talks: 5 do / 5 don't, 3 sample lines, banned words
  proof.md        fact sheet: every usable claim with its source (the claim gate reads this)
  competitors.md  each: one-line pitch, price, where they win, where we win
  offers.md       live offers and their end dates
  ads-rules.md    standing rules learned from edits ("never pause brand campaigns")
```

4. Mark guesses `(draft, confirm)`. Show a 10-line summary and ask for corrections once.

## Rules

- Verbatim buyer language beats your paraphrase. Keep quotes in quote marks with their source.
- Every proof line has a source link or "told by <name>, <date>".
- Update, don't rewrite: when another skill learns something, it appends here with a date.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Set up the brand files for Deckly."

```markdown
./brand/product.md  : what it does, plans and prices (from the pricing page, fetched 14 Dec)
./brand/buyers.md   : 3 buyer types, with 12 quotes from G2 reviews and support tickets
./brand/voice.md    : 5 do / 5 don't, from the 3 posts the founder picked as "sounds like us"
./brand/proof.md    : 4 usable proof points, each with its source; 2 in "To make this true"
./brand/competitors.md : Gamma, Beautiful.ai, Canva, with their own one-line pitch
```

## What it won't do

- Only as current as its sources; re-run when pricing or positioning changes.
- Leaves gaps marked instead of filling them with guesses.
