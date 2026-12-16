# 投放强制检查清单（Paid Ads — Mandatory）

> 2026-12-15 补。之前做五支柱时，「投放」这一栏动不动就一句「未检到」带过，结果把一堆投得很猛的
> 产品写成了「没投放」。**本文件对所有产品（SaaS / 工具 / 消费 App）强制生效**：
> 写「未检到投放」之前，先把这份清单逐平台走完，并把「查了什么 / 看到什么 / 为什么没有」记进 research-brief。

## 为什么必须查（反面案例）

2026-12-14 的 **Tressy**（AI 写真 App）一期，投放栏写成「未检到」。
实际 AppInsider 的下载来源模型给出 **Paid (ads) 15%**（方法：Google Ads Transparency 追踪点名广告），
AppBrain 上还有 4 条逐字用户原话在骂「ads one after another」。
**这是覆盖漏洞，不是产品没投放。**

## 硬纪律

1. **「抓不到一手素材」≠「没有投放」。** 写「未检到」之前必须能回答：Meta 广告库搜了吗？
   第三方情报站搜了吗？同开发者/同工厂的其它产品搜了吗？Google Ads Transparency 搜了吗？答不上来就回去查。
2. **Meta 广告库搜索免费、无需登录。** IG 没有独立广告库，IG 广告就在 Meta 库里用 `Platform=Instagram` 过滤；
   只有「下载搜索结果」和 IG 主页 Active ads 子入口才需要登录。
   WebFetch 抓不动是**反爬拦截**或**本机网络出口拦截**，不是登录墙 —— 别拿「需登录态」当查不到的理由。
3. **不许写「无投放」。** 拿不到一手素材就写「未取到一手素材，但有 X/Y 间接证据（待核实）」，并列清查过什么。
4. **官方库抓不动时的出口**：让用户用她自己的网络查/截图（给具体路径），**不要让用户交账号密码**。

## 检查清单（逐个平台/渠道跑）

| 平台 / 渠道 | 必查动作 | 能看到什么 |
|---|---|---|
| **Meta 广告库**（FB + IG） | `facebook.com/ads/library`：选国家 → All ads → 搜品牌名并从建议里**选主页**（不是关键词）→ Filters → Platform = **Instagram** → Media type = **Videos**；再看顶部 **Branded Content** 标签页 | 在投广告、开始日期、版本数、竖版 9:16 素材（Reels/Stories）、`Brand with Creator` 合作广告、付费合作帖（creator / 形式 / 日期 / 链接） |
| **第三方情报站镜像**（Meta 被反爬时的主力） | WebSearch `"{product}" Meta ads library`、`site:stringers.io {product}`、`site:trycrush.ai/ad-library {product}`、`{product} adlibrary`；再查**同开发者/同工厂的其它产品**（共用买量账户与主页） | 广告条数、起止日、主页粉丝、EU transparency 标签、落地页、广告文案逐字、page↔app 对应 |
| **Google Ads Transparency** | `adstransparency.google.com` 搜产品名 / 包名 / 广告主 | 广告主数量、点名投放；AppInsider「Where downloads come from」的 Paid % 就是据此建模 |
| **TikTok** | 品牌号 recent posts + `Sponsored` / `Paid partnership` 标签；TikTok Creative Center 查素材；第三方 KOL 库（Scrumball / Exolyt / HypeAuditor） | 达人矩阵、投放视频、montage 混剪、affiliate code |
| **LinkedIn / Reddit / X / YouTube** | LinkedIn Ad Library、Reddit Ads、`{name} reddit ads`、`{name} youtube ads` / pre-roll、X Ads（部分可见） | B2B 产品的 LinkedIn 投放；Reddit 贴片；YouTube 前贴片 |
| **达人 / KOL 关键词** | `{product} influencer / creator / partnership / UGC / seeded / affiliate`；非英语区加本地词（es：`anuncio / publicidad / patrocinado / colaboración / creador`；ja / ko / de / fr 同理） | 软广、种草、affiliate、code |

**Meta 广告库速查**：IG 主页 → 三点菜单 → About this account → Active ads（需登录）；同页还能看到账号注册国家、曾用名。
竖版 9:16 = Reels/Stories 原生制作；方形横版 = Feed 裁剪。**跑几个月 + 多版本 = 一直在付费的赢家。**

## 抓不动官方库时的绕行顺序

1. WebSearch 第三方情报站（**stringers.io** 最深、trycrush.ai/ad-library、adlibrary.com、openadlibrary.com、adtoolbench.com）；
2. 搜**同开发者 / 同工厂的其它产品** —— 共用买量账户和主页，姐妹产品的 Meta 广告实证可直接佐证；
3. Google Ads Transparency + AppInsider paid% 建模交叉；
4. 让用户用她自己的浏览器登录态查/截图（给具体路径：哪页、点什么、截什么）。

## 拿不到一手广告时，至少用间接证据交叉

- AppInsider「Downloads come from」里的 **Paid (ads) %**
- 应用内广告密度 —— 评论里的原话（「ads one after another」）。**AppBrain 的 app profile 页底部 Comments 区**
  常有逐字评论 + 日期 + 星级，这是最容易捡到 quote 的地方
- 工厂模式：多个同模板产品共用买量
- 明确 brand deal 的 KOL 帖

## 置信度写法

| 拿到了什么 | 写什么 |
|---|---|
| Ad Library 截图/素材，或 stringers.io 一类情报站给出广告条数/日期/主页粉丝/落地页 | **较可信**（注明是第三方情报站转述） |
| 只有 AppInsider paid% 模型，或评论里的广告抱怨 | **待核实**（单源/间接） |
| 姐妹产品/同公司产品的买量实证 | **待核实到中等**（写明是哪家的哪个产品、什么证据，推断本产品同打法） |
| 确实什么都没取到 | 写清「WebFetch 被 Meta 反爬 / 网络拦截，未取到一手素材」+ 列出已查的情报站 / 关键词 / 间接证据，**不写「未检到」「无投放」** |
