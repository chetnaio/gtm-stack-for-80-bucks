#!/usr/bin/env python3
"""Check every linked claim in a Markdown draft against the page it links to.

Usage: python3 claim_check.py draft.md [--quote-file quotes.json]

For each sentence with a [text](url) link it downloads the page and labels the claim:
  VERIFIED    a supporting quote is on the page and every number in the claim is in that quote
  PARTIAL     the quote is on the page but a number in the claim is missing from it
  UNVERIFIED  no quote given / quote not on the page
  NOT CHECKED the page could not be downloaded (paywall, JS-only, blocked): never a pass

Quotes come from --quote-file (JSON: {"<url>": "exact quote", ...}) or, if none is given for a URL,
the script searches the page for the claim's numbers and shows the best matching sentence for a
person to judge (label stays UNVERIFIED until a quote is supplied).
It also lists numbers in the draft that carry no link at all. The tally is counted here, not by a model.
"""
import json, re, sys, html, urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
NUM = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?\s?%?")


def norm(s):
    s = html.unescape(s).replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def nums(s):
    return {n.replace(",", "").replace(" ", "") for n in NUM.findall(s)}


def fetch(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            raw = r.read(4_000_000)
            ctype = r.headers.get("Content-Type", "")
        if "pdf" in ctype or url.lower().endswith(".pdf"):
            return None, "PDF: read it by hand or convert with pdftotext"
        text = raw.decode("utf-8", "ignore")
        text = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", text)
        text = re.sub(r"(?s)<[^>]+>", " ", text)
        text = norm(text)
        if len(text) < 300 or "just a moment" in text[:500] or "enable javascript" in text[:2000]:
            return None, "page looks empty, blocked or JS-only"
        return text, ""
    except Exception as e:  # network, 4xx, 5xx
        return None, f"{type(e).__name__}: {e}"


def sentences(md):
    md = re.sub(r"(?m)^#+ .*$", "", md)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\[])|\n{2,}", md) if s.strip()]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    md = open(sys.argv[1], encoding="utf-8").read()
    quotes = {}
    if "--quote-file" in sys.argv:
        quotes = json.load(open(sys.argv[sys.argv.index("--quote-file") + 1], encoding="utf-8"))
    pages, rows, uncited = {}, [], []
    for s in sentences(md):
        links = LINK.findall(s)
        plain = LINK.sub(lambda m: m.group(1), s)
        if not links:
            if nums(plain) - {"1", "2", "3"}:
                uncited.append(plain[:160])
            continue
        for _, url in links:
            if url not in pages:
                pages[url] = fetch(url)
            text, why = pages[url]
            claim_nums = nums(plain)
            if text is None:
                rows.append(("NOT CHECKED", plain, url, why))
                continue
            q = quotes.get(url)
            if q:
                if norm(q) not in text:
                    rows.append(("UNVERIFIED", plain, url, "quote not found on the page"))
                    continue
                missing = claim_nums - nums(q)
                if missing:
                    rows.append(("PARTIAL", plain, url, f"quote is on the page but lacks {', '.join(sorted(missing))}"))
                else:
                    rows.append(("VERIFIED", plain, url, f'"{q[:140]}"'))
            else:
                best = ""
                for sent in re.split(r"(?<=[.!?])\s", text):
                    if claim_nums and claim_nums & nums(sent):
                        best = sent[:200]
                        break
                hint = f'closest line: "{best}"' if best else "no sentence on the page shares the claim's numbers"
                rows.append(("UNVERIFIED", plain, url, f"no quote supplied; {hint}"))
    tally = {}
    for r in rows:
        tally[r[0]] = tally.get(r[0], 0) + 1
    print(f"## Claim check: {sys.argv[1]}")
    print(f"**{len(rows)} linked claims:** " + ", ".join(f"{v} {k.lower()}" for k, v in sorted(tally.items())))
    for label, claim, url, note in rows:
        print(f"\n### {label}: {claim[:160]}\nSource: {url}\nNote: {note}")
    if uncited:
        print(f"\n### Numbers with no link ({len(uncited)})")
        for u in uncited:
            print(f"- {u}")


if __name__ == "__main__":
    main()
