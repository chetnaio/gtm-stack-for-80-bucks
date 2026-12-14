# Search and AI-answer facts

checked: 2026-09-02 (compiled from Google I/O, Similarweb, Ahrefs, Seer, Princeton GEO and Google Search Central) · good-for: 90 days · how to re-check: search "AI Overviews citation study <year>", "zero-click rate study <year>", "Google rich results changelog", "ChatGPT search weekly users <year>" and update every figure.

**Plumbing, controls and the 2026-12-12 section were re-verified on 2026-12-12. Traffic and citation figures are still from 2026-09-02: refresh before quoting them to a client.**

## Traffic reality
- Google AI Overviews 2.5B+ monthly users, AI Mode 1B+ (Google I/O, May 2026).
- Zero-click is the default now: roughly two in three US Google searches (68%, Jan to Apr 2026) produced no click at all. An AI Overview shows on one search in five or more, and when it does, click-through drops by around 60%.
- AI-referred visitors convert better than classic organic (4 to 5× in larger 2026 samples) but are still ~1% of sessions. Goal: be the cited source, not recover raw clicks.

## What gets cited (strongest first)
1. **Lead with the answer**: about 44% of ChatGPT's citations land in the first 30% of a page. Give each question-shaped heading a reply that makes sense on its own, in the first sentence or two below it.
2. **Something only you have**: your own numbers or a clear stance get quoted; recycled stats rarely do.
3. **A visible date**: passages that get cited usually show a recent published or updated date.
4. **Entity clarity**: one consistent name for brand, product, people.
5. **Schema**: common on cited pages, but a matched test found no citation lift. Use it for rich results and attribution, never sell it as an AI lever.

## Controlled evidence
- Rank is upstream on Google: the #1 organic result was cited for ~43% of queries, ~5% by position 7.
- The Princeton GEO paper tested edits head to head: pages that gained named quotes, numbers and source links were surfaced about 30 to 40% more in generated answers, while stuffing in keywords gave nothing or made things worse.
- Ahrefs (2025) found that how often a brand is talked about across the web tracks AI visibility about three times more closely than its backlink count. A correlation, so treat it as a hint.

## Churn
- Only ~11% of cited URLs persisted over 28 days; repeated runs of one ChatGPT prompt share ~21% of sources. A one-off "AI visibility score" is a snapshot. Monitor.
- Reddit's share differs by engine (high on Perplexity, low on Gemini) and moves fast.

## Schema status
- Google dropped HowTo rich results in Sep 2023, so don't write HowTo JSON-LD.
- FAQ rich results went away for every site in May 2026. Keep FAQ markup only where the page genuinely is questions and answers.
- Organization/Person with `sameAs` still matters for attribution.

## Plumbing
- ChatGPT search retrieves with OAI-SearchBot (index) and ChatGPT-User (live fetch): allow both, core content in server-rendered HTML. GPTBot is training only; blocking it doesn't remove you from ChatGPT search.
- IndexNow reaches Bing/Copilot; ping on publish.
- llms.txt: near-zero cost, no engine confirmed to reward it; Google's AI optimization guide says it isn't needed. Report, never score.
- Search Console has a Generative AI performance report for AI Overview/AI Mode impressions.

## Added 2026-12-12 (verified by search this day)

- **Search generative AI control** in Search Console (Settings): Include / Exclude / Inherit, rolled out
  to all sites 31 Aug 2026. Exclude removes the site from AI Overviews, AI Mode and Discover's AI
  features. Only visible with account access. https://support.google.com/webmasters/answer/16908024
- **Google's AI optimization guide** says llms.txt, special "AI" markup and chunking content aren't
  needed; normal SEO applies. https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- **Cloudflare defaults** changed 15 Sep 2026: on ad-supported pages Training and Agent crawlers are
  blocked by default for new domains, so a site can lose AI fetchers without touching robots.txt.
  https://blog.cloudflare.com/content-independence-day-ai-options
- **Anthropic runs three bots**: ClaudeBot (training), Claude-SearchBot (search index), Claude-User
  (live fetch). Only the last two decide Claude citations.
  https://support.claude.com/en/articles/8896518
- **Search Console's generative AI performance report** (AI Overviews + AI Mode) shows clicks and CTR
  as well as impressions since 1 Dec 2026, by page, country, device and date. No queries, no position.
  A new "Generative AI features" card in Search Console Insights groups queries and shows impression share
  in 20% bands (groups over 100 impressions; rolling out to some properties first).
  https://developers.google.com/search/blog/2026/12/search-generative-ai-insights
- **Same data in the Search Analytics API** since 9 Dec 2026: add `"scope": "generativeAi"` to a query.
  History goes back to 18 May 2026. https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms
- **Shared AI-training opt-out in robots.txt** (IETF AIPREF token) is planned, not live: Google aims to support
  it in 2027. Heads-up: once live, opting out of training with it while not naming Google-Extended will count
  as disallowing Google-Extended, which also drops Gemini app grounding.
  https://developers.google.com/search/blog/2026/10/ai-training-control
- **December 2026 updates:** spam update ran 8 to 9 Dec; a core update was pre-announced 24 Nov. Read any
  traffic drop in that window against https://status.search.google.com before blaming the site.
- **Google-Extended** controls Gemini app grounding and training, not AI Overviews or rankings.
- Most AI fetchers don't run JavaScript; Googlebot and Applebot do. Content only in JS is invisible to
  ChatGPT, Claude and Perplexity fetches.
- Core Web Vitals pass at p75 field data: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. FID is retired.
- Googlebot reads the first 2 MB of an HTML file.
