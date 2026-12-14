#!/usr/bin/env python3
"""Checks who's hiring for the roles you care about, from public Greenhouse, Lever and Ashby job boards.
No keys, no scraping: these are the boards' own public APIs.
Usage: python3 hiring_check.py accounts.csv --roles "growth market|demand gen" [--days 45] [--out hiring.csv]
The CSV needs a `domain` column; an optional `board` column gives the board name from the careers link.
A guessed name can belong to another company on another board: when it matters, set `board`."""
import argparse, csv, json, re, sys, time, urllib.request
from datetime import datetime, timezone

p = argparse.ArgumentParser()
p.add_argument("csv"); p.add_argument("--roles", required=True, help="regex on job titles, case-insensitive")
p.add_argument("--days", type=int, default=45); p.add_argument("--out", default="hiring.csv")
a = p.parse_args()
role = re.compile(a.roles, re.I); now = datetime.now(timezone.utc)

def get(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "hiring-check/0.1"})
        with urllib.request.urlopen(req, timeout=20) as r: return json.load(r)
    except Exception: return None

def iso(s):
    try: return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except Exception: return None

def boards(name):
    """All three boards can share a name with a different company, so read all and keep the biggest."""
    found = []
    d = get(f"https://boards-api.greenhouse.io/v1/boards/{name}/jobs")
    if d and d.get("jobs"):
        found.append(("greenhouse", [(j["title"], iso(j.get("first_published") or j.get("updated_at", "")), j["absolute_url"]) for j in d["jobs"]]))
    d = get(f"https://api.lever.co/v0/postings/{name}?mode=json")
    if isinstance(d, list) and d:
        found.append(("lever", [(j["text"], datetime.fromtimestamp(j["createdAt"] / 1000, timezone.utc), j["hostedUrl"]) for j in d]))
    d = get(f"https://api.ashbyhq.com/posting-api/job-board/{name}")
    if d and d.get("jobs"):
        found.append(("ashby", [(j["title"], iso(j.get("publishedAt", "")), j["jobUrl"]) for j in d["jobs"]]))
    if not found: return None, []
    return max(found, key=lambda f: len(f[1]))

rows = list(csv.DictReader(open(a.csv)))
out, hits = [], 0
for r in rows:
    dom = r["domain"].strip().lower().removeprefix("www.")
    names = [r.get("board") or ""] + [dom.split(".")[0], dom.split(".")[0].replace("-", "")]
    board, jobs, used = None, [], ""
    for n in [x for x in dict.fromkeys(names) if x]:
        board, jobs = boards(n)
        if board: used = n; break
        time.sleep(0.2)
    fresh = [(t, d, u) for t, d, u in jobs if role.search(t) and d and (now - d).days <= a.days]
    fresh.sort(key=lambda x: x[1], reverse=True)
    if fresh: hits += 1
    out.append({"domain": dom, "board": f"{board}:{used}" if board else "unknown", "open_roles": len(jobs),
                "matches": len(fresh), "newest_match_title": fresh[0][0] if fresh else "",
                "newest_match_date": fresh[0][1].date().isoformat() if fresh else "",
                "days_ago": (now - fresh[0][1]).days if fresh else "", "proof_url": fresh[0][2] if fresh else ""})
    print(f"{dom:30} {out[-1]['board']:22} {len(fresh)} match", file=sys.stderr)

with open(a.out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
found = sum(1 for o in out if o["board"] != "unknown")
print(f"Checked {len(out)} · board found {found} · hiring for a match in {a.days} days: {hits} · unknown {len(out) - found} (not the same as 'not hiring')")
print(f"Saved {a.out}")
