---
name: lekiw-product-growth-research
description: "Research and visualize how a SaaS or tool product grew in overseas markets (global/North America priority) across five pillars: 1) social/media (X, Reddit, Facebook, Instagram, TikTok — owned + paid), 2) KOL/PR, 3) community, 4) paid ads, 5) SEO/GEO. Also collects all public videos/interviews and a last-3-months growth-action log. Also supports a batch competitor scan (compare several rivals' landing pages / pricing / blog / social entry points via WebFetch + Playwright, no extra CLI) as a horizontal pre-step to deep research. Trigger phrases include 研究一下 X 的海外增长, X 是怎么做海外冷启动的, 复盘 X 的渠道打法, X 的社媒/KOL/PR/社区/投放/SEO 表现, X 近三个月做了什么增长动作, 做一个竞品海外增长分析, 扫一下这几个竞品/对手, 对比这些产品的落地页/定价, or any request to map a product's international growth path as a five-pillar breakdown plus social-platform matrix."
---

# SaaS 海外增长调研（Overseas Growth Research）

## Overview

This skill turns a product name into a structured, visualized breakdown of how that SaaS / tool product
grew in overseas markets (global / North America priority). It organizes all findings into **five pillars**
and produces a self-rendering HTML report with a five-pillar overview, a **social-platform matrix**
(brand-owned vs paid, per X / Reddit / Facebook / Instagram / TikTok), a growth **timeline**, an SEO/GEO
scorecard, a **public videos & interviews** list, a **last-3-months growth-action** section, and an
**ICP (ideal customer profile)** section.

All research is done via public web search (WebSearch / WebFetch) and public ad libraries. No paid SEO tools
are required, but SEO/GEO numbers are treated as **public-signal estimates**, never fabricated precision.

## When to use

- User names a SaaS / tool product and asks how it grew overseas.
- User wants a competitive teardown of a rival's international GTM.
- User wants a **batch competitor scan** (compare landing pages / pricing / blog / social entry points across several rivals) — load `references/competitor-scan.md`. This is a structured horizontal scan, NOT a substitute for the full five-pillar deep dive; if the user then wants depth on one product, continue with Phase 0–9 using the scan as Phase 0 input.
- User asks about any of the five pillars: 社媒 / KOL·PR / 社区 / 投放 / SEO·GEO.
- User wants the **social-platform breakdown** (what the brand posted vs what it advertised on each platform).
- User wants all **public videos / interviews** collected, or the **last-3-months growth actions**.
- User wants a presentable timeline + channel matrix deliverable.

If the product is clearly a consumer brand / mobile game / e-commerce DTC rather than SaaS, still proceed
but weight channels toward the product type; the framework in `references/channel-framework.md` can be adapted.
For a strictly different category, note the assumption in the output.

### B2C adaptation rules (learned from the Zeta teardown, 2026-09)

When the product is a **consumer app**, apply these substitutions — they materially improve output quality:

1. **Replace the ICP module with "user-layer segmentation."** Do not force firmographics onto a consumer
   product. Instead segment by **the role the user plays on the platform**, e.g. for a UGC/content platform:
   consumers (the revenue base) · creators/supply side (note explicitly whether they are paid) ·
   platform migrants (the word-of-mouth engine). Pair this with hard demographics (age band, gender split,
   avg. daily time spent vs. YouTube/TikTok/Instagram) and the underlying social/psychological driver.
   State in the deliverable that the ICP module was replaced and why.
2. **Add a mandatory "market-by-market" section** whenever the user asks which market is performing best.
   Build a comparison table across dimensions: entry date · user scale · download trend · revenue
   contribution · signature milestone · competitive state · primary risk. Then write a per-market narrative.
3. **Add a "differentiated GTM" matrix** (growth engine / localization effort / primary paid channel /
   content-supply strategy / monetization emphasis / discourse home turf / brand moments / compliance posture
   per market). This is usually the highest-value table in the whole report for a consumer product.
4. **Check whether revenue growth has decoupled from user growth.** For consumer apps the interesting
   story is often ARPMAU/RPD, not MAU. Explicitly compare download curves against revenue curves.
5. **Lock down "what the product does" before anything else.** For consumer apps, the company's own
   self-definition vs. the category label often *is* the strategy (e.g. "AI fiction platform" vs. "AI chatbot"
   — the redefinition is what changed the competitive set). Quote the founder's own framing.
6. **Public data-journalism is the PR channel.** Consumer apps in KR/JP/SEA grow PR through third-party
   chart facts (Sensor Tower / AppMagic / WiseApp / Mobile Index / App Ape) rather than announcements.
   Search those platform names alongside the product name — it surfaces most of the milestone timeline.
7. **Mine the company's own recruiting JDs as first-party GTM evidence.** Job posts for marketing /
   growth roles routinely disclose what no press release will: per-market monthly ad spend, official
   social handles, named campaigns and UGC events, agency partnerships, in-house ad-tech, ASO strategy,
   and *which market the team has pivoted away from*. Search `<company> 마케터 채용` / `recruiting
   marketer <market>` on kowork.kr, 원티드, 로켓펀치, and the company careers page. This is often the
   single highest-signal source for a market-by-market GTM comparison.
8. **Record negative findings explicitly — they are usually the answer.** For consumer apps the most
   useful output is often "no celebrity endorser / no TV campaign / no official local social accounts
   detected." Do not soften these into "limited activity." State the search scope and mark as
   *not detected* rather than omitting the row.
9. **Disambiguate name collisions before searching.** Many consumer products share a name with an
   unrelated B2B company (e.g. zeta the Korean AI app vs. Zeta Global the MarTech vendor; ZETA the
   Japanese EC-search company). Always pin operator + domain in Phase 0, then append it as a required
   term (`스캐터랩 제타`, `Scatter Lab zeta`) or search results will be ~100% noise.
10. **For regulatory/sentiment questions, search local-language press and broadcast, not just tech
    media.** Korea: 조선비즈/조선일보 plus investigative programmes (MBC `PD수첩`, SBS `그것이 알고싶다`).
    A single flagship investigative episode can be the most consequential event in that market's history
    and will not appear in English tech coverage.

## Inputs

Accept from the user (ask only if genuinely missing and blocking):
- **Product name** (required).
- **Official domain** (optional; if absent, derive it in Phase 0).
- **Category keyword** (optional, e.g. "project management") — improves KOL/SEO/GEO queries.
- **Market focus** (optional; default global/North America; `cn` adds Chinese overseas queries).
- **Research year** (optional; default current year — used for last-3-months date math & queries).

## Workflow

Follow the phases in order. Load `references/search-queries.md`, `references/channel-framework.md`, and
**`references/evidence-sourcing.md`** into context at the start — they hold the per-phase query recipes, the
five-pillar taxonomy used to classify findings, and the **evidence-sourcing/link standard** (mandatory: every
traceable claim must carry a clickable source link; see below).
**`references/paid-ads-mandatory.md`** is ALSO loaded at the start — the **paid-ads mandatory checklist**:
never close the "投放 / Paid" pillar (or a per-platform paid column) with a one-line "未检到" until that
checklist has been run (see Phase 3 & Phase 6 and Hard rules below). If the deliverable is a 小红书文案 (user writes
in the lekiw / #lekiw series), ALSO load **`references/xhs-copy-style.md`** — it is the user's codified copy
style (template syntax, three-level highlights, de-AI rules, title formulas, ~500-word granularity).

**Optional entry — batch competitor scan:** If the request is a horizontal multi-product scan (compare landing
pages / pricing / blogs across rivals), load `references/competitor-scan.md` and run it first. It uses only
WebFetch + Playwright (no new CLI), outputs a comparison table, and can then hand a single product off to
Phase 0–9 for a full deep dive. For a single-product growth question, skip this and start at Phase 0.

### Phase 0 — Identify the product
If no domain is given, run Phase 0 queries (`{name} official website`, `... crunchbase`, etc.) and confirm
the official domain. State the assumed domain before proceeding.

### Phase 1 — Launch origin
Run launch-origin queries (Product Hunt / Show HN date & rank, first press, founder story, early waitlist).
These become the **timeline start** and the "Launch" row of the matrix.

### Phase 2 — Channel timeline
Run channel-timeline queries across Product Hunt, Hacker News, Reddit, Indie Hackers, Twitter/X, LinkedIn,
YouTube, review aggregators. Build a **chronological timeline** of channel adoption, tagged by phase
(1 冷启动 / 2 验证 / 3 扩张 / 4 规模化).

### Phase 3 — 新媒体 / 内容 / 社媒（platform breakdown — required, two dimensions each）
For **each** of X (Twitter), Reddit, Facebook, Instagram, TikTok, find BOTH:
- **品牌自有 (Organic)**：官方号、创始人号、内容主题/频率/形式（图文/视频/Reels/Thread/直播）。
- **投放 (Paid)**：what ads it ran — **mandatory checklist, see `references/paid-ads-mandatory.md`**.
  Pull from the public ad libraries (Meta Ad Library — search is free & needs no login, IG ads filter via
  `Platform=Instagram`; TikTok Creative Center; Google Ads Transparency; LinkedIn Ad Library; Reddit Ads; X Ads),
  plus third-party mirrors (stringers.io, trycrush.ai/ad-library), sibling products from the same
  developer/company, AppInsider paid-% model, and review complaints. Note creative themes, landing pages, targeting.
Fill the **social-platform matrix** with both columns per platform. **Never** close the "paid" column with a
one-line "未检到公开广告" — you must first answer: Meta Ad Library searched? third-party mirrors searched?
same-developer sibling products searched? Google Ads Transparency searched? If not, go back and check.
If no first-hand creative can be fetched, write "未取到一手素材，但有 X/Y 间接证据（待核实）" and list what was checked.

### Phase 4 — KOL / PR
Identify tech-media coverage (TechCrunch/Forbes/Bloomberg), YouTube/TikTok reviewers, newsletter features,
podcast appearances, "as featured in" walls, funding-round PR spikes, awards (G2/Capterra/Product Hunt).
Record specific names, shows, dates.

### Phase 5 — 社区 / 社群运营
Find owned communities (Discord/Slack/FB Group/official sub), third-party subreddits, ambassador/advocate
programs, template/UGC ecosystems, AMAs, G2/Capterra review activity.

### Phase 6 — 广告投放（cross-platform）
Consolidate paid signals from Phase 3's per-platform "paid" columns + dedicated paid queries. Summarize
platforms used, creative themes, and any coordination with KOL/PR.

### Phase 7 — SEO / GEO signals
Estimate (with **confidence labels**): organic traffic, keyword count, category-keyword rankings (sample 3–5),
external mentions/backlinks (`"brand" -site:domain`), DR snapshots, content coverage. **GEO**: test whether
the product is recommended by ChatGPT/Perplexity/Claude on "best {category} tools" and whether it appears in
Google AI Overview. Never invent exact numbers — use ranges/Low-Mid-High and cite the signal.

### Phase 8 — 公开视频 & 访谈（mandatory collection）
Search founder interviews, podcast appearances, conference talks, official demos, third-party reviews.
List everything found in the **public videos & interviews** section with type/source/date/link.

### Phase 9 — 近三个月增长动作（mandatory, dedicated section）
From the research date, look back 90 days. Use the `9_last3months` queries plus ad-library "recent" filters
and per-platform recent posts. Compile concrete actions (date + pillar + content + public evidence).

### Optional — Accelerate with the script
Run `scripts/build_queries.py` with the product name (and `--domain`, `--category`, `--market cn`, `--year`)
and execute the printed per-phase queries. Example:
`python scripts/build_queries.py "Notion" --domain notion.so --category "note-taking" --year 2026`.

## Assembling the deliverable

1. Open `assets/report-template.html`. Copy it to a working path and replace the `REPORT` JS object:
   - `summary`: one-sentence conclusion.
   - `pillars`: five blocks `{social, kol_pr, community, paid, seo_geo}` each `{note, level}`.
   - `timeline[]`: dated events with phase + channel tag.
   - `social.matrix[]`: per platform `{platform, owned, paid, evidence, level, insight}` — **both owned & paid required**.
   - `kol_pr` / `community` / `paid`: `{note, items[]}`.
   - `seo_geo`: `{note, seo:{}, geo:{}}` — each KPI `{value, conf}`.
   - `publicMedia[]`: `{title, type, source, url, date}`.
   - `last3months[]`: `{date, pillar, action, evidence}`.
   - `takeaways[]`: reusable lessons.
   - `icp[]`: ideal customer profiles (3 suggested) — each `{tag, who, pain, why, source}`; `icpNote` records how the product's own team has publicly described its ICP (speeches/interviews), if found.
2. Keep evidence honest: single-source → "待核实"; 2+ independent → "较可信";
   missing channels/platforms → "未检到公开活动/广告". Do not fill matrices with guesses.
   Apply `references/evidence-sourcing.md`: every row/item carries its source URL (and mirror where relevant),
   social rows use single-content links, contest/event rows use work-showcase links, SEO rows use specific
   article URLs with data windows. Add a final "证据清单（可回链）" block to non-HTML deliverables.
3. Render the resulting HTML in the browser preview and present it to the user.

## Hard rules

- **English-first sourcing. Non-negotiable.** Every research starts with English queries and English primary sources
  (English Wikipedia / Know Your Meme / TechCrunch / Forbes / CNN / The Conversation / NY Mag / Reuters / official
  English pages / ad libraries). Chinese sources (百度百科, 头条, 搜狐, 界面, 36氪…) are **supplementary only** —
  for phenomena the English web doesn't cover, or as cross-check. Never let a whole conclusion rest on Chinese-only
  sources. Also always verify a meme/trend's **platform + original language + first-posting account** before
  labelling it "TikTok North America" vs 中文互联网 — misattributing a Chinese-internet meme to TikTok NA is a hard
  fail. (Learned 2026-12-14; see `references/evidence-sourcing.md` §0.)
- **EVERY traceable claim gets a clickable link (see `references/evidence-sourcing.md`).** Non-negotiable.
  - Social posts / UGC: give the **single-content direct link** (`.../@user/video/<ID>`), not just the account
   主页; pair with a mirror link when the platform is blocked (urlebird workflow in the reference).
  - Campaign / contest / event works: give the **work showcase page link** and the official event hub; if no
    public showcase exists, say so explicitly — never pad with unrelated content.
  - SEO / high-authority blogs / third-party data: give the **specific article URL + data window**, and list
    conflicting figures side by side with their URLs instead of picking one.
  - Label every item A (clickable primary link) / B (single-source or interested party → 待核实) / C (未检到).
  - **Never invent a URL.** Prefer "未检到公开链接" over a plausible-looking fake link. The user clicks these.
- **Paid ads is a mandatory check — "未检到" is not an allowed shortcut (see `references/paid-ads-mandatory.md`).**
  Before writing "no ads / 未检到" for any platform or for the paid pillar, you must have run: Meta Ad Library
  (search is free, no login) → third-party mirrors (stringers.io, trycrush.ai/ad-library) → same-developer
  sibling products → Google Ads Transparency → AppInsider Paid % / review complaints. Record what you checked,
  what you saw, and why nothing was found. "Couldn't fetch first-hand creative" ≠ "didn't run ads".
  Counter-example: Tressy (2026-12-14) was marked "未检到" while AppInsider showed Paid (ads) 15% and AppBrain
  carried 4 verbatim reviews complaining about ads. Leaving the paid column as one line is a delivery failure.
- **No fabricated metrics.** SEO/GEO/PR numbers are estimates from public signals; always label confidence and
  recommend connecting Ahrefs/Semrush (and ad libraries) for precision.
- **Social matrix is two-dimensional** — for every platform list BOTH brand-owned activity AND paid ads.
- **Collect all public videos & interviews** and the **last-3-months actions** — these are mandatory sections, not optional.
- **Classify consistently** using `references/channel-framework.md` so reports are comparable across products.
- **Show the timeline + social matrix** as primary visuals; prose is secondary.
- If a channel/platform has no public evidence, say so — do not fill with guesses.
