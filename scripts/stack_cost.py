#!/usr/bin/env python3
"""What a self-hosted outbound stack really costs next to the tools you pay for now. All prices are your inputs
or labelled defaults; check them against your host and model provider.
Usage: python3 stack_cost.py --saas 1400 --leads 3000 [--server 48] [--mail-server 24] [--domains 6]
       [--domain-yearly 15] [--tokens-per-lead 1500] [--usd-per-m-tokens 0.3] [--local-share 0.8]
       [--upkeep-hours 6] [--hourly 40]"""
import argparse
p = argparse.ArgumentParser()
p.add_argument("--saas", type=float, required=True, help="what you pay a month today for the tools this replaces")
p.add_argument("--leads", type=int, required=True, help="leads researched and written to per month")
p.add_argument("--server", type=float, default=48, help="8 GB VPS for Crawl4AI, Qdrant, LiteLLM, n8n (default 48)")
p.add_argument("--mail-server", type=float, default=24, help="Postal server, 4 GB (default 24, 0 if you keep a paid sender)")
p.add_argument("--domains", type=int, default=6); p.add_argument("--domain-yearly", type=float, default=15)
p.add_argument("--tokens-per-lead", type=int, default=1500, help="research + opener + check")
p.add_argument("--usd-per-m-tokens", type=float, default=0.3, help="blended paid model price per million tokens")
p.add_argument("--local-share", type=float, default=0.8, help="share of tokens run on a local model")
p.add_argument("--upkeep-hours", type=float, default=6); p.add_argument("--hourly", type=float, default=40)
a = p.parse_args()
models = a.leads * a.tokens_per_lead * (1 - a.local_share) / 1e6 * a.usd_per_m_tokens
domains = a.domains * a.domain_yearly / 12
cash = a.server + a.mail_server + models + domains
time_cost = a.upkeep_hours * a.hourly
print(f"Today (your number):     ${a.saas:,.0f}/mo")
print(f"Servers:                 ${a.server + a.mail_server:,.0f}/mo")
print(f"Model tokens:            ${models:,.2f}/mo  ({a.local_share:.0%} local, ESTIMATED)")
print(f"Domains:                 ${domains:,.2f}/mo  ({a.domains} at ${a.domain_yearly:.0f}/yr)")
print(f"Self-hosted cash:        ${cash:,.0f}/mo")
print(f"Upkeep:                  {a.upkeep_hours:g} h/mo ≈ ${time_cost:,.0f} at ${a.hourly:.0f}/h")
save = a.saas - cash - time_cost
print(f"Net saving incl. time:   ${save:,.0f}/mo (ESTIMATED)")
print("Read:", "worth it." if save > 5 * a.hourly else "not worth it on cost alone. Keep the paid tool for this job, or self-host only scraping.")
