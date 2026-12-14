#!/usr/bin/env python3
"""Scores and tiers a lead CSV from buying signals, with decay.
Usage: python3 signal_score.py leads.csv [--weights hiring=30,ads=25,leader=20,funding=15,tech=10,talk=10]
       [--fresh hiring=30,ads=14,leader=90,funding=60,tech=30,talk=14] [--today 2026-12-12] [--out scored.csv]
leads.csv needs a `signals` column like "hiring:2026-12-04;ads:2026-12-01" (signal:date seen).
Rows with gates_pass=no (if the column exists) are tier X. Tier A >= 50, B >= 25, else C."""
import argparse, csv, datetime as dt
def kv(s, cast): return {k: cast(v) for k, v in (x.split("=") for x in s.split(","))}
p = argparse.ArgumentParser()
p.add_argument("leads"); p.add_argument("--out")
p.add_argument("--weights", default="hiring=30,ads=25,leader=20,funding=15,tech=10,talk=10")
p.add_argument("--fresh", default="hiring=30,ads=14,leader=90,funding=60,tech=30,talk=14")
p.add_argument("--today", default=dt.date.today().isoformat())
p.add_argument("--map", help="(optional) icp-signal-map.md, kept for the record; pass weights explicitly")
a = p.parse_args()
W, F = kv(a.weights, int), kv(a.fresh, int); today = dt.date.fromisoformat(a.today)
rows = list(csv.DictReader(open(a.leads))); tiers = {}
for r in rows:
    score, live = 0, []
    for part in filter(None, (r.get("signals") or "").split(";")):
        name, _, seen = part.strip().partition(":")
        if name not in W: continue
        age = (today - dt.date.fromisoformat(seen)).days if seen else 0
        if age <= F.get(name, 30): score += W[name]; live.append(f"{name}({age}d)")
    tier = "X" if (r.get("gates_pass", "yes").lower() == "no") else ("A" if score >= 50 else "B" if score >= 25 else "C")
    r.update(score=score, tier=tier, live_signals=" ".join(live)); tiers[tier] = tiers.get(tier, 0) + 1
rows.sort(key=lambda r: -r["score"])
if a.out and rows:
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("Tiers: " + ", ".join(f"{t}={tiers.get(t, 0)}" for t in "ABCX"))
for r in rows[:10]:
    print(f"  {r['tier']} {r['score']:>3}  {r.get('domain', r.get('company', '?'))}  {r['live_signals']}")
