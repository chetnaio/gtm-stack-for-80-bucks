---
name: postal-self-hosted-sending
description: Sets up Postal, the open-source mail server, for outbound you own, with server and IP checks, every DNS record (A, MX, SPF, return path, DKIM, DMARC, PTR), sending domains away from the main one, the IP warm-up, Gmail and Yahoo sender rules, bounce and reply webhooks into the loop, and an honest call on when a self-hosted IP will hurt more than help. Use when someone asks to self-host cold email sending, set up Postal, replace Instantly or a sending tool, configure DKIM and SPF on their own server, or why their self-hosted mail goes to spam.
when_to_use: postal mail server, self hosted email sending, replace instantly, own smtp server cold email, dkim spf setup, warm up ip, self hosted email goes to spam, open source sending platform
argument-hint: "[sending volume per day] [domains you'll send from]"
version: 0.1.0
---

# Postal self-hosted sending

Load `../marketing-ground-rules/SKILL.md` first. The copy and the stop rules live in
`cold-email-sequence` (gtm-engineering-skills); this skill is the pipe.

## Phase 1: should you, yet?

A new server IP has no reputation. Gmail and Outlook judge new IPs harshly, and cold email is
exactly the mail that earns complaints. Say this plainly:

| Volume | Pick |
|---|---|
| Under ~300 a day | Google Workspace or Microsoft 365 inboxes on look-alike domains. Postal adds risk, not savings. |
| 300 to 3,000 a day, 6+ weeks of patience | Postal on 1 to 2 clean IPs with a slow warm-up |
| Opted-in mail, replies, transactional | Postal is a good fit at any volume |

No tool earns a fixed inbox rate. Placement depends on your IP, domains, list and complaints.
Treat any "99% inbox" claim as unverified.

## Phase 2: server and IP

From Postal's own prerequisites: its own server, 4 GB RAM, 2 cores, 25 GB disk, Docker with
Compose, and outbound port 25 open (many cloud hosts block it; ask before you buy). Check the IP on
public blocklists before using it; if it's listed, get another one.

Install: clone the installer, `postal bootstrap postal.yourdomain.com`, fill `postal.yml`,
`postal initialize`, `postal make-user`, `postal start`, put Caddy in front for TLS.
Docs: https://docs.postalserver.io/getting-started/installation

## Phase 3: DNS, every record

Server-level, from https://docs.postalserver.io/getting-started/dns-configuration :
`A`/`AAAA` for `postal.yourdomain.com`, a global SPF at `spf.postal.yourdomain.com`, the return path
`rp.` records (A, MX, SPF, DKIM from `postal default-dkim-record`) and a **PTR** (reverse DNS) that
matches the hostname Postal says HELO with. Set the PTR at your host; DNS can't do it.

Per sending domain (never the main company domain): SPF including your Postal SPF, the DKIM record
Postal gives for that domain, and DMARC starting at `p=none` with reports on, moving to
`p=quarantine` once reports are clean. Verify each in Postal before the first send.

## Phase 4: sender rules and warm-up

- Gmail's sender rules: every sender needs SPF or DKIM, valid reverse DNS and TLS; bulk senders
  (5,000+ a day to Gmail) need SPF and DKIM, DMARC, one-click unsubscribe (RFC 8058
  `List-Unsubscribe-Post`) and spam complaints under 0.3%. Aim under 0.1%.
  https://support.google.com/a/answer/81126 · Yahoo: https://senders.yahooinc.com/best-practices/
- Warm-up: start with mail people want (replies, your own contacts), then add cold volume slowly.
  Size domains and inboxes with `python3 ../../scripts/inbox_math.py --per-day <n>`.
- Watch Google Postmaster Tools for each domain from day one.

## Phase 5: wire it into the loop

SMTP credentials or Postal's HTTP API for `n8n-outbound-loop`; Postal webhooks for bounces and
deliveries into the log; replies routed to a real inbox that a person reads, with a webhook that
marks the lead stopped.

## Output

`./campaigns/outbound/postal-setup.md`: the go or no-go from Phase 1, the DNS table with each record's check
result, the warm-up calendar, webhook URLs and the stop rules. End with the read and one move.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Set up Postal so we can stop paying for a sender. We want 1,200 a day."

```markdown
Read: go, but not cold on day one. 2 IPs, 8 domains, cold volume from week 3, full by week 7.
DNS: 31 of 32 records pass · PTR missing on IP 2 (set at host) · DMARC p=none for 30 days
Move: send replies and newsletter only for 2 weeks, watch Postmaster Tools.
```

## What it won't do

- Send cold email from the main company domain.
- Skip unsubscribe headers or hide who's sending.
- Promise an inbox rate.
