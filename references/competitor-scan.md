# 竞品批量扫描模块（Competitor Scan）

> 挂在主 skill `lekiw-product-growth-research` 下的可选模块。
> 用途：当用户要「一次扫多个竞品的落地页 / 定价 / 博客 / 变更史」，作为五支柱深调的**前置或补充**，而不是替代。
> 工具：只用已验证可用的 WebFetch / Playwright（系统 Chrome），**不装 actionbook CLI、不装新扩展**。

## 什么时候触发

- 用户说「扫一下这几个竞品」「对比 10 个对手的落地页 / 定价」「看看竞品博客最近发了什么」「找对标」。
- 用户给了一串 URL 或产品名，要**横向对比表**，而不是单个产品的深度增长复盘。
- 注意区分：如果问的是「某个产品怎么增长的 / 各渠道打法」，走主 skill 的完整五支柱流程；本模块只处理**多产品横向、结构化字段抓取**。

## 与 gr-competitor 的区别（为什么这样做）

| 维度 | gr-competitor（原版） | 本模块 |
|---|---|---|
| 底层工具 | actionbook CLI + Chrome 扩展（需另装，30 tab 并发） | WebFetch + Playwright 系统 Chrome（已具备，零安装） |
| 抓取对象 | 落地页 title/h1/intro/pricing/CTA、博客 top10、Wayback 变更 | 同上，但**增加五支柱视角字段**（社媒入口、社区入口、定价钩子） |
| 输出 | Tagline 矩阵 / 定价对比 / 共同 CTA / 差异化空隙 | 同样输出，但可直接喂给主 skill 的 `social.matrix` 与 takeaways |
| 稳定性 | 依赖外部 CLI 与扩展 | 用已验证路径：PH 用 `/products/<slug>/launches`、社媒用镜像站、TikTok 用 Playwright |

## 工作流

### Step 1 — 确认清单与字段
先问清（或按默认）：
- 目标产品 / URL 列表（默认用户给几个扫几个，**上限 10 个**，多了横向表会糊）。
- 要抓的字段（默认四件套）：`tagline / 主CTA / 定价起步价 / 社媒与社区入口`；可选 `博客近 10 篇` `Wayback 变更`。

### Step 2 — 抓取（按来源选工具）
- **官网落地页 / 定价页**：优先 `WebFetch`，prompt 明确要求返回 `title / h1 / intro / pricing tiers / CTA text` 的结构化结果。WebFetch 抓不到（JS 渲染）时，降级到 Playwright（`chromium.launch({channel:'chrome'})`，脚本用绝对路径 require，避免 NODE_PATH 失效）。
- **Product Hunt 发布史**：走 `producthunt.com/products/<slug>/launches`（首页/leaderboard 反爬），能拿全部发布记录、票数、rank badge；票数多口径时标范围。
- **博客 top10**：直接 WebFetch 博客 index 页，提取最新 10 条 title。
- **变更历史**：Wayback Machine（`web.archive.org`）抓历史版本快照；抓取失败如实标注，不臆测。
- **社媒 / 社区入口**：见主 skill 的社媒矩阵规范——每个平台只确认「官方号存在与否 + 链接」，不深挖内容（深挖走主 skill Phase 3）。

### Step 3 — 合成横向表
产出一张主表 + 三条判断：
```
| 对手 | tagline | 主CTA | 起步价 | 社媒/社区入口 | 一句话打法 |
```
- 标出「市场中位数」与「可钻的差异化空隙」。
- 与本 skill 的五支柱对齐：把抓取结果里的社媒/社区字段，映射到 `social.matrix` 的 owned 列。
- 若发现对手被用户吐槽 / 有争议，标记「可做一期深度复盘」的候选。

### Step 4 — 诚实标注
- 抓不到的站点写「未检到 / 抓取失败」，不要填空、不要编。
- 单一来源的定价 / 数字标「待核实」。
- 每个 URL 记录抓取时间（数据会变）。

## 反模式

- ❌ 一次扫 100+ 站（横向表会糊，且触发反爬）。
- ❌ 用定价页截图 + OCR 代替文本（不准，直接取 text）。
- ❌ 抓 FB/IG/LinkedIn 登录墙内容（反爬强且违 ToS）——只确认入口存在。
- ❌ 把扫描表当成完整增长复盘——它只给结构，不给因果；因果走主 skill 的 Phase 0–9。

## 与五支柱主流程的衔接

扫描完成后，若用户要深挖其中某个产品，直接把该产品的 tagline / 定价 / 社媒入口作为 Phase 0 的既定信息，跳过重复检索，从 Phase 1（首发溯源）继续。
