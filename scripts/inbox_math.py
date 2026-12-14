#!/usr/bin/env python3
"""How many sending domains and inboxes a cold email volume needs, and the warm-up ramp.
Usage: python3 inbox_math.py --per-day 1200 [--per-inbox 30] [--inboxes-per-domain 3] [--warmup-weeks 3]"""
import argparse, math
p = argparse.ArgumentParser()
p.add_argument("--per-day", type=int, required=True, help="new cold emails you want to send per working day")
p.add_argument("--per-inbox", type=int, default=30, help="max new cold emails per inbox per day (house rule 30)")
p.add_argument("--inboxes-per-domain", type=int, default=3)
p.add_argument("--warmup-weeks", type=int, default=3)
p.add_argument("--reply-rate", type=float, default=0.03, help="for the ESTIMATED replies line, e.g. 0.03")
a = p.parse_args()
inboxes = math.ceil(a.per_day / a.per_inbox)
domains = math.ceil(inboxes / a.inboxes_per_domain)
print(f"Target: {a.per_day:,} new cold emails a day")
print(f"Inboxes: {inboxes}  (at {a.per_inbox}/inbox/day)")
print(f"Domains: {domains}  (at {a.inboxes_per_domain} inboxes each, never the main domain)")
print(f"Warm-up: {a.warmup_weeks} weeks before full volume. Ramp per inbox:")
for w in range(1, a.warmup_weeks + 1):
    per = max(5, round(a.per_inbox * w / (a.warmup_weeks + 1)))
    print(f"  week {w}: {per}/inbox/day = {per * inboxes:,} a day")
print(f"  week {a.warmup_weeks + 1}+: {a.per_inbox}/inbox/day = {a.per_inbox * inboxes:,} a day")
print(f"Replies a week at full volume: ~{round(a.per_day * 5 * a.reply_rate):,} (ESTIMATED at {a.reply_rate:.0%})")
