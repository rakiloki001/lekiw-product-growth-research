# lekiw-product-growth-research

An agent skill that turns a product name into a structured, evidence-backed teardown of how it grew in overseas markets — organized into **five pillars** and rendered as a self-contained HTML report.

> 把一个产品名变成一份结构化的海外增长拆解：五大板块 + 社媒平台矩阵 + 时间线 + SEO/GEO 评分卡，最终产出可自渲染的 HTML 报告。适用于任何支持 Agent Skills 的助手（WorkBuddy、Claude Code 等）。

## The Five Pillars

| # | Pillar | What gets researched |
|---|--------|----------------------|
| 1 | **Social / Media** | Per-platform (X, Reddit, Facebook, Instagram, TikTok) breakdown — brand-owned content **and** paid ads, pulled from public ad libraries |
| 2 | **KOL / PR** | Tech media coverage, reviewers, newsletters, podcasts, funding PR, awards |
| 3 | **Community** | Discord/Slack/subreddits, ambassador programs, UGC ecosystems, AMAs |
| 4 | **Paid Ads** | Cross-platform spend signals from Meta Ad Library, TikTok Creative Center, Google Ads Transparency, etc. |
| 5 | **SEO / GEO** | Traffic & keyword estimates with confidence labels; whether AI engines (ChatGPT/Perplexity/Claude) recommend the product |

Plus three mandatory cross-cutting sections: a **growth timeline** (cold-start → validation → expansion → scale), a **public videos & interviews** collection, and a **last-90-days growth-action log**.

## Repo Structure

```
├── SKILL.md                        # Entry point: workflow (Phase 0–9), hard rules, B2C adaptation rules
├── references/
│   ├── channel-framework.md        # Five-pillar taxonomy + social-platform matrix + scorecard
│   ├── search-queries.md           # Per-phase search query recipes + field-verified techniques
│   ├── evidence-sourcing.md        # Evidence-sourcing & link standard (English-first, A/B/C levels)
│   ├── paid-ads-mandatory.md       # Mandatory paid-ads checklist (run before writing "未检到")
│   ├── xhs-copy-style.md           # Xiaohongshu copy style (optional, #lekiw series)
│   └── competitor-scan.md          # Optional batch module: horizontal multi-product scan
├── scripts/
│   └── build_queries.py            # Generates the full query plan for any product (optional)
└── assets/
    └── report-template.html        # Self-rendering HTML report template
```

## Install

Works with any host that loads the Agent Skills format (a folder with `SKILL.md`). Pick your host below.

### 1. Codex (CLI / IDE extension / app) — recommended

Clone into your **user skills directory**:

```bash
git clone https://github.com/rakiloki001/lekiw-product-growth-research.git ~/.agents/skills/lekiw-product-growth-research
```

For a team / repo-only install, clone into `<repo-root>/.agents/skills/lekiw-product-growth-research` and commit it. Codex auto-detects new skills; restart if it doesn't show up. Invoke explicitly with `$lekiw-product-growth-research` (or browse with `/skills`), or just ask naturally — Codex selects it when the task matches the `description`.

Official docs: https://developers.openai.com/codex/customization/overview

### 2. Claude Code

Clone into your personal skills directory:

```bash
git clone https://github.com/rakiloki001/lekiw-product-growth-research.git ~/.claude/skills/lekiw-product-growth-research
```

Restart the session. Invoke with `/lekiw-product-growth-research`, or let Claude select it automatically from the `description`. For a team, put it in `<repo-root>/.claude/skills/` and commit. Other skills-compatible hosts use the same pattern: drop the folder into their skills directory.

Official docs: https://docs.claude.com/en/docs/claude-code/skills

### 3. WorkBuddy

Clone (or copy) into the WorkBuddy user skills directory:

```bash
git clone https://github.com/rakiloki001/lekiw-product-growth-research.git ~/.workbuddy/skills/lekiw-product-growth-research
```

Restart the session, then ask naturally (e.g. 「研究一下 Notion 的海外增长」) to trigger the skill.

### Requirements

The skill is a workflow/methodology layer — the host agent must have **web search and web fetch** capabilities; it does not bundle its own search engine. Optional dependencies (it degrades gracefully without them):

- `python` (for `scripts/build_queries.py` query generation)
- Playwright with system Chrome (fallback for JS-rendered pages; WebFetch covers most cases)

## Usage

Just ask your agent naturally. Trigger examples:

- 「研究一下 Notion 的海外增长」
- 「CapCut 是怎么做海外冷启动的？」
- 「复盘 Zeta 的渠道打法」
- 「扫一下这几个竞品的落地页 / 定价」(batch competitor scan)
- 「X 近三个月做了什么增长动作」

The skill runs Phase 0 (product identification) through Phase 9 (last-90-days actions), then assembles the HTML report with evidence links and confidence labels on every number.

## Design Principles

- **No fabricated metrics.** Every SEO/GEO/PR number is a public-signal estimate labeled with confidence (`待核实` / `较可信`). Missing channels are reported as `未检到公开活动` — never guessed.
- **The social matrix is two-dimensional.** For every platform, both what the brand *posted* and what it *advertised*. The paid column is where most teardowns go blind.
- **"Not detected" must be earned.** Before anything is reported as `未检到`, the mandatory paid-ads checklist (`references/paid-ads-mandatory.md`) must be run: Meta Ad Library (free, no login) → third-party mirrors (stringers.io, trycrush.ai/ad-library) → same-developer sibling products → Google Ads Transparency → AppInsider Paid % / review complaints. "Couldn't fetch first-hand creative" ≠ "didn't run ads". Only then does the report ask *where the money actually went*.
- **Field-tested collection tricks baked in**: Product Hunt launch-history URLs that bypass anti-scraping, sitemap.xml pagination for programmatic-SEO scale, `llms.txt`/robots.txt as one-glance GEO infrastructure signals, recruiting JDs as first-party GTM evidence for consumer apps, third-party traffic estimates always annotated with their data window.

## B2C Adaptation Rules Included

Learned from consumer-app teardowns (AI companion / fiction / music apps): user-layer segmentation instead of firmographics, market-by-market GTM matrix, revenue-vs-download decoupling check, name-collision disambiguation, and local-language press mining (e.g. Korean investigative TV shows as a PR event source).

## Changelog

- **2026-12-15** — Mandatory paid-ads checklist (`references/paid-ads-mandatory.md`): the paid pillar and every per-platform "paid" column can no longer be closed with a one-line `未检到`. Adds the escalation path (Meta Ad Library → third-party mirrors → same-developer sibling products → Google Ads Transparency → AppInsider paid% / review complaints), indirect-evidence fallbacks, confidence wording, and the Tressy counter-example.
- **2026-12-14** — Evidence-sourcing standard (`references/evidence-sourcing.md`): English-first sourcing, clickable source link for every traceable claim, A/B/C evidence levels. Xiaohongshu copy style (`references/xhs-copy-style.md`) for #lekiw deliverables.

## License

MIT — see [LICENSE](LICENSE).

---

Made by Karen Wei (**lekiw**) · 小红书 series「一天一个产品增长分析」#lekiw
