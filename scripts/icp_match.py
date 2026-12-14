#!/usr/bin/env python3
"""How much each account looks like your best customers: TF-IDF cosine on profile text, standard library only.
Good up to a few thousand rows; past that, use Qdrant with embeddings (see qdrant-icp-match).
Usage: python3 icp_match.py accounts.csv customers.csv [--text sells,sells_to,tools_seen] [--out matched.csv]
Both CSVs need `domain` plus the text columns."""
import argparse, csv, math, re, sys
from collections import Counter

p = argparse.ArgumentParser()
p.add_argument("accounts"); p.add_argument("customers")
p.add_argument("--text", default="sells,sells_to,tools_seen"); p.add_argument("--out", default="matched.csv")
a = p.parse_args()
cols = a.text.split(",")
STOP = set("a an and the of for to in on with we our your you is are by from at as or that this it be".split())
tok = lambda s: [w for w in re.findall(r"[a-z0-9][a-z0-9+#.-]*", s.lower()) if w not in STOP and len(w) > 1]
text = lambda r: " ".join(r.get(c, "") or "" for c in cols)

acc = list(csv.DictReader(open(a.accounts))); cus = list(csv.DictReader(open(a.customers)))
if len(cus) < 10: print(f"Warning: only {len(cus)} customers. Matches will be noisy (aim for 10 to 30).", file=sys.stderr)
docs = [Counter(tok(text(r))) for r in cus + acc]
# IDF from the accounts plus the customers merged into one doc, so words your customers share
# aren't punished for being common among them.
pop = docs[len(cus):] + [sum(docs[:len(cus)], Counter())]
df = Counter(w for d in pop for w in d)
N = len(pop)
def vec(c):
    v = {w: (1 + math.log(n)) * math.log((1 + N) / (1 + df[w])) for w, n in c.items()}
    norm = math.sqrt(sum(x * x for x in v.values())) or 1
    return {w: x / norm for w, x in v.items()}
cv = [vec(d) for d in docs[:len(cus)]]; av = [vec(d) for d in docs[len(cus):]]
cos = lambda x, y: sum(v * y.get(w, 0) for w, v in x.items())

for r, v in zip(acc, av):
    sims = sorted(((cos(v, c), cus[i]["domain"]) for i, c in enumerate(cv)), reverse=True)
    top = sims[:3]
    r["match"] = f"{sum(s for s, _ in top) / len(top):.2f}" if top else "0"
    r["nearest_customer"] = top[0][1] if top else ""
acc.sort(key=lambda r: float(r["match"]), reverse=True)
with open(a.out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(acc[0].keys())); w.writeheader(); w.writerows(acc)
print(f"{len(acc)} accounts vs {len(cus)} customers (mean of top-3 cosine). Top 5:")
for r in acc[:5]: print(f"  {r['domain']:28} {r['match']}  nearest: {r['nearest_customer']}")
print(f"Saved {a.out}. Gate before you trust it: a high match that fails an ICP rule is still a no.")
