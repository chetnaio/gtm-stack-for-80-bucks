---
name: qdrant-icp-match
description: Scores new accounts by how closely they resemble your best closed-won customers, using text similarity on their account profiles (a free stdlib script for small lists, Qdrant with embeddings past a few thousand), then applies hard ICP gates and signal points so the top tier is both similar and in-market. Use when someone asks for ICP scoring, lookalike accounts, "find companies like our best customers", vector search for leads, or self-hosted lead scoring with Qdrant.
when_to_use: icp scoring, lookalike accounts, companies like our best customers, vector search leads, qdrant lead scoring, score leads against customers, ai lead scoring self hosted
argument-hint: "[accounts CSV] [closed-won customers list]"
version: 0.1.0
---

# Qdrant ICP match

Load `../marketing-ground-rules/SKILL.md` first. Needs account profiles from `firecrawl-account-research`.

Similarity says "looks like a customer". It doesn't say "buying now". Score both, and gate first.

## Phase 1: the reference set

Take 10 to 30 closed-won customers you'd happily clone: profiles built the same way as the leads.
Fewer than 10 and the match mostly reflects noise; say so in the read. Leave out logos you won
on a discount or a favour.

## Phase 2: gates before scores

Drop rows that fail a hard rule (country, size band, a must-have tool, a never-sell category).
A gated-out lead with a 0.9 match is still a no.

## Phase 3: match

| Lead count | Use |
|---|---|
| Under ~5,000 | `python3 ../../scripts/icp_match.py accounts.csv customers.csv` (TF-IDF cosine, no installs) |
| More, or re-run daily | Qdrant: embed profiles with a local model through LiteLLM, upsert customers into a `customers` collection, query each lead for its top 3 neighbours |

Qdrant path, in short:

```python
from qdrant_client import QdrantClient, models
q = QdrantClient(url="http://localhost:6333")
q.create_collection("customers", vectors_config=models.VectorParams(size=768, distance=models.Distance.COSINE))
q.upsert("customers", points=[models.PointStruct(id=i, vector=v, payload={"domain": d}) for i, (d, v) in enumerate(cust)])
hits = q.query_points("customers", query=lead_vector, limit=3).points
```

`size` must match your embedding model's output size. Both paths return `match` (0 to 1) and the
nearest customer, which is the best part: "looks like Acme" tells the writer which case study to use.

## Phase 4: one score

`final = 0.4 × match × 100 + 0.6 × signal points` (signal points capped at 100), then tiers:
A = top 10% with a live signal, B = next 30%, C = the rest. Change the weights only after
checking last quarter's wins: would they have ranked A?

## Output

`./campaigns/outbound/scored-<date>.csv` with `match,nearest_customer,signal_points,final,tier`, and a
note: gated out (by rule), tier counts, the 10 tier A rows with their nearest customer, and the
backtest line (how many of the last 10 wins would have been tier A).

## Example

_Illustrative: it shows the shape of the output, not a real result._

```markdown
356 → 288 after gates · tier A 23 · B 86 · C 179
Backtest: 8 of last 10 wins would have scored A or B.
Top: northwind.io · match 0.81 · nearest: Fabrikam · hiring paid social 3 days ago
```

## What it won't do

- Call a similarity score a buying signal.
- Score people from personal data. It scores companies from their public pages.
- Report a match from fewer than 10 customers without saying it's thin.
