# 搜索查询配方（Search Query Recipes）

本文件列出按研究阶段拆分的 WebSearch 检索式。可直接照抄，或用 `scripts/build_queries.py` 批量生成。
约定：`{name}` = 产品名，`{domain}` = 官网域名（如 notion.so / figma.com），`{category}` = 品类词（如 "note-taking"）。
若用户只给了产品名，先用第 0 阶段确认官网域名，再执行后续阶段。

> 时间限定：近三个月动作在查询后追加 `2026`（按调研年份）或用 WebSearch 的年份过滤；"recent / last 3 months / 近三个月" 作为关键词。

---

## 第 0 阶段：识别官网与基本信息
- `{name} official website`
- `{name} SaaS`
- `{name} founded year`
- `{name} headquarters`
- `{name} crunchbase`

---

## 第 1 阶段：首发溯源（Launch Origin）
- `Product Hunt {name}`
- `{name} Show HN`
- `{name} launch`
- `{name} launch story`
- `{name} first users`
- `{name} beta waitlist`
- `{name} TechCrunch launch`
- `interview with {name} founder`
- `{name} launched year`

---

## 第 2 阶段：渠道时间线（Channel Timeline）
- `Product Hunt {name}`
- `site:news.ycombinator.com "{name}"`
- `{name} reddit` / `r/SaaS {name}`
- `{name} indie hackers`
- `{name} twitter` / `{name} x.com`
- `{name} linkedin company`
- `{name} youtube`
- `{name} review`

---

## 第 3 阶段：新媒体 / 内容 / 社媒（按平台拆 品牌自有 + 投放）

### X (Twitter) — 品牌自有
- `{name} twitter` / `{name} x.com`
- `{name} founder twitter` / `{name} CEO x`
- `{name} thread launch`
- `{name} on twitter community`

### X (Twitter) — 投放
- `{name} x ads`
- `{name} twitter ads campaign`
- (X Ads 公开度有限，注明「X 广告库可见性低，依赖第三方观察」)

### Reddit — 品牌自有
- `{name} reddit`
- `r/{name}` （官方 sub）
- `{name} ama` / `{name} ask me anything`
- `{name} site:reddit.com`

### Reddit — 投放
- `{name} reddit ads`
- `{name} sponsored post reddit`

### Facebook — 品牌自有
- `{name} facebook page`
- `{name} facebook group`
- `{name} fb community`

### Facebook / Instagram — 投放
- `Meta Ad Library {name}` （直接查广告库）
- `{name} facebook ads`
- `{name} instagram ads`

### Instagram — 品牌自有
- `{name} instagram` / `{name} instagram reels`
- `{name} on instagram`

### TikTok — 品牌自有
- `{name} tiktok`
- `{name} tiktok challenge` / `#{name} tiktok`
- `{name} on tiktok`

### TikTok — 投放
- `TikTok Creative Center {name}`
- `{name} tiktok ads`

---

## 第 4 阶段：KOL / PR
- `"{name}" TechCrunch`
- `"{name}" Forbes` / `"{name}" Bloomberg`
- `"{name}" review youtube`
- `best {category} tools {name}`
- `{name} podcast` / `{name} founder podcast`
- `{name} newsletter` / `{name} sponsored newsletter`
- `"{name}" as featured in`
- `{name} funding round` / `{name} series A`
- `{name} award` / `{name} G2` / `{name} Capterra`

---

## 第 5 阶段：社区 / 社群运营
- `r/{name}` （官方 subreddit）
- `{name} discord` / `{name} slack community`
- `{name} ambassador program` / `{name} advocate program`
- `{name} templates community` （模板/UGC 生态）
- `{name} user generated content` / `{name} community showcase`
- `{name} g2 reviews` / `{name} capterra reviews`

---

## 第 6 阶段：广告投放（付费全平台 — 强制，见 `paid-ads-mandatory.md`）
- `Meta Ad Library {name}`
- `"{name}" Meta ads library` / `site:stringers.io {name}` / `site:trycrush.ai/ad-library {name}`
- `Google Ads Transparency {name}`
- `TikTok Creative Center {name}`
- `LinkedIn Ad Library {name}`
- `{name} reddit ads`
- `{name} youtube ads` / `{name} pre-roll`
- `{name} paid acquisition` / `{name} performance marketing`
- `AppInsider {name}` / `{name} where downloads come from` （Paid % 间接证据）
- `{name} ads one after another` （评论里的广告抱怨，AppBrain Comments 区）
- `{name} anuncio` / `{name} publicidad` / `{name} patrocinado` （西语区投放词，其它语言同理）

---

## 第 7 阶段：SEO / GEO 信号
- `{domain} traffic` / `similarweb {domain}`
- `ahrefs {domain}` / `semrush {domain}`
- `site:{domain}`
- `"{name}" -site:{domain}`
- `{name} vs`
- `{category} tool`
- `{name} alternative`
- `is {name} good` / `best {category} tool reddit` （GEO 线索：看 AI/社区如何评价）

### GEO（生成式引擎优化）专项
- 在 ChatGPT/Perplexity/Claude 中提问「best {category} tools」看 `{name}` 是否被推荐（需人工/工具验证，搜索中可搜 `{name} chatgpt recommendation` / `{name} perplexity`）。
- `{name} ai overview` / `{name} google ai overview`

---

## 第 8 阶段：公开视频 & 访谈（强制采集）
- `{name} founder interview`
- `{name} podcast interview` / `{name} on podcast`
- `{name} conference talk` / `{name} demo`
- `{name} youtube channel official`
- `{name} product demo video`
- `"{name}" founder "interview" 2026` （近三个月优先）

---

## 第 9 阶段：近三个月增长动作（专属）
- `{name} news 2026` / `{name} update 2026` / `{name} launch 2026`
- `{name} funding 2026` / `{name} partnership 2026`
- `{name} new feature 2026` / `{name} changelog`
- `{name} tiktok 2026` / `{name} instagram 2026` （各平台最新 campaign）
- `Meta Ad Library {name}` 按 recent 排序看新创意
- `{name} reddit 2026` / `{name} ama 2026`
- `best {category} tools 2026` （看 GEO 最新排名变化）

---

## 检索技巧
- 用英文查询为主（北美优先）；产品为中文出海时，补一轮中文查询（如 `{name} 出海`、`{name} 海外市场`）。
- 同一意图多用 2–3 种措辞，避免漏检；用 WebFetch 打开高价值结果（PH 页面、TC 文章、广告库页面）抓取细节。
- **广告库优先直接访问**：Meta Ad Library、TikTok Creative Center、Google Ads Transparency 有独立 URL，WebFetch 比搜索更准。
- 时间信号：结果里优先找含年份、版本号、"launched"、"we just hit"、"2026" 等字样的帖子。
- 证据交叉验证：单一来源标注「待核实」，两个及以上独立来源升为「较可信」。
- 若某渠道完全搜不到证据，明确写「未检到公开活动」，不要臆造。

---

## 已验证的高效取数技巧（2026-09 实战补充）

### 1. Product Hunt 发布史：绕开反爬，走两个 URL
PH 首页、`/leaderboard/daily/YYYY/M/D` 直连会被反爬（curl 常返回 0 或 11 字节空响应）。改用 WebFetch 打这两个页面，稳定可拿到：

- `https://www.producthunt.com/products/<slug>/launches` — 该产品**全部发布记录**：名称、tagline、发布日期、票数（部分带当日 rank badge）。
- `https://www.producthunt.com/@<maker>` 或 `/@<maker>/goals/<id>` — **maker history**，能拿到改名前的历史发布（如 BaseDash → Basedash: AI data analyst 的 32 次发布全表）。

> 关键判断：看到「This is the Nth launch from X」时，说明该产品把 PH 当**渠道**而非**事件**，这是最重要的 GTM 信号之一，务必在报告中点出节奏（间隔天数、票数区间）而不只是单次成绩。

### 2. 程序化 SEO 规模：直接 curl sitemap.xml 统计，比任何估算都准
```bash
curl -sL --max-time 30 -A "Mozilla/5.0" https://<domain>/sitemap.xml -o s.xml
grep -o '<loc>' s.xml | wc -l                       # 总 URL 数
```
**先看是不是二级 sitemap index**。很多 Nuxt/Next 站（实测 monid.ai 就是）的 `/sitemap.xml` 只有 2 个 `<loc>`，直接统计会得到「2 个页面」的荒谬结果。此时必须再抓一层：
```bash
grep -o '<loc>[^<]*' s.xml          # 看到 pages.xml / docs 之类 → 是 index，逐个再抓
curl -sL https://<domain>/pages.xml -o p.xml && grep -o '<loc>' p.xml | wc -l
```
同理，robots.txt 里常声明多个 sitemap（`Sitemap: .../sitemap.xml` + `Sitemap: .../docs/sitemap.xml`），文档站是单独一个，别漏。

拿到真实 URL 列表后再做分布统计：
```bash
grep -o '<loc>https://<domain>/[^<]*' p.xml | sed 's|<loc>https://<domain>/||' > list.txt
awk -F/ '{print $1}' list.txt | sort | uniq -c | sort -rn      # 一级目录分布
grep -c '^blog/' list.txt                                       # 博客总量
grep -o 'hreflang="[a-zA-Z-]*"' p.xml | sort | uniq -c          # 国际化规模（0 条 = 单语言）
```
**要看的三种页面类型**（比页面总数更有信息量）：
- 程序化目录页（如 `/tools/<provider>`、`/integrations/<app>`）：统计数量与覆盖的供应商，判断供给侧宽度。
- 竞品对比页：注意 slug 形态可能是 `x-vs-y`（连字符）而非 `/vs/x-y`（目录）。**先 `grep -c '/vs/'` 再 `grep -c -- '-vs-'`，两者都要试**，否则会误判为「不做对比页」。
- 迁移页 / `*-alternatives` / `*-is-now-available-on-<brand>`（供应商上线稿，说明在做供给侧联合营销）。

### 3. GEO 基建：robots.txt + llms.txt 是一眼可见的硬信号
```bash
curl -sL "https://<domain>/robots.txt" | head -40
curl -sL "https://<domain>/llms.txt"   | head -60
```
重点看：是否显式 `Allow` GPTBot / ChatGPT-User / OAI-SearchBot / ClaudeBot / PerplexityBot / Google-Extended / CCBot / Applebot；是否有 `llms.txt`、`llms-full.txt`、`.well-known/llms.txt` 三处。**这是 2026 年最容易被忽略、也最容易拉开差距的一项**。同时读 llms.txt 正文——品牌自己写的「我不等于什么」就是最好的官方定位与 ICP 表述信源。

### 4. 创始人长文 > 任何媒体报道
优先找创始人/GTM 负责人在 PH Forum（`producthunt.com/p/<product>`）、个人 LinkedIn、垂类社区（如 H1 Gallery 的 H1 复盘）发的长文。pivot 故事、北极星指标变更、增长数字，通常只在这些地方真实披露，且比新闻稿有信息量得多。

### 5. 流量估算务必标注数据窗口
第三方站（toolify / creati.ai 等）给的 SimilarWeb 类数据，常带有几个月前的窗口期（实测遇到 2025-09～11 的窗口用于 2026-09 的调研）。**必须标注窗口期与置信度，否则会严重低估**。
同一产品在不同第三方目录站上的月访问量可以差 5 倍以上（实测 monid.ai 出现 3.3K / 18.3K / 19.6K 三个值）。**取区间并明写「按低估读」，不要取单一数字。**

### 6. 开源侧取数：npm / GitHub API 可能不可用，先备好退路
沙箱环境下 `registry.npmjs.org` 与 `api.github.com` 的 curl 可能返回**空响应**（非报错、非 403，就是空），容易误判为「没有 npm 包 / 没有开源仓库」。排查顺序：
1. 先 `curl -s -o /dev/null -w "%{http_code}"` 看状态码；空 body 通常是网络受限而非对象不存在。
2. 退路：搜 `"<name>" npm`、`<name> github`、`<name> cli install`，从第三方教程/评测里取包名、仓库名、版本号（实测有效：SKILL.md 的 frontmatter 里常带精确版本号，比 npm API 还准）。
3. 退路二：直接 WebFetch `https://github.com/<org>` 或 `https://www.npmjs.com/package/<pkg>`，走渲染层而非 API。

### 7. 「未检到」是有价值的结论，要写进报告
dev-tool / infra 类产品（尤其 pre-seed）**常见广告库零记录**。这时不要含糊带过，要明确写「Meta / Google / TikTok / LinkedIn / Reddit / X 广告库均未检到记录」，并在报告里回答替代问题：**钱花在哪了？** 通常是三处——免费额度 / 免费层（如 Monid×TinyFish 的 $0 搜索）、联盟分成比例、供应商招募分润。这三处才是这类公司真实的 CAC。
