#!/usr/bin/env python3
"""
build_queries.py — 为「SaaS 海外增长调研」skill 生成各阶段搜索查询列表。

输入：产品名（必填），官网域名（可选），品类词（可选），调研年份（可选，默认当年）。
输出：按五大板块 + 社媒平台双维度 + 公开视频 + 近三个月分组的 WebSearch 查询列表。

用法：
  python build_queries.py "Notion" --domain notion.so --category "note-taking"
  python build_queries.py "CapCut" --market cn --year 2026
  python build_queries.py "Figma" --out queries.json
"""
import argparse
import json
import sys
from datetime import datetime

# 各阶段查询模板；{name}/{domain}/{category}/{year} 会被替换
PHASES = {
    # 0 识别
    "0_identify": [
        "{name} official website",
        "{name} SaaS",
        "{name} founded year",
        "{name} headquarters",
        "{name} crunchbase",
    ],
    # 1 首发溯源
    "1_launch_origin": [
        "Product Hunt {name}",
        "{name} Show HN",
        "{name} launch",
        "{name} launch story",
        "{name} first users",
        "{name} beta waitlist",
        "{name} TechCrunch launch",
        "interview with {name} founder",
        "{name} launched year",
    ],
    # 2 渠道时间线
    "2_channel_timeline": [
        "Product Hunt {name}",
        'site:news.ycombinator.com "{name}"',
        "{name} reddit",
        "r/SaaS {name}",
        "{name} indie hackers",
        "{name} twitter",
        "{name} linkedin company",
        "{name} youtube",
        "{name} review",
    ],
    # 3 新媒体/内容/社媒 —— 按平台拆 品牌自有 + 投放
    "3a_social_X_owned": [
        "{name} twitter",
        "{name} x.com",
        "{name} founder twitter",
        "{name} CEO x",
        "{name} thread launch",
    ],
    "3b_social_X_paid": [
        "{name} x ads",
        "{name} twitter ads campaign",
    ],
    "3c_social_Reddit_owned": [
        "{name} reddit",
        "r/{name}",
        "{name} ama",
        'site:reddit.com "{name}"',
    ],
    "3d_social_Reddit_paid": [
        "{name} reddit ads",
        "{name} sponsored post reddit",
    ],
    "3e_social_Facebook_owned": [
        "{name} facebook page",
        "{name} facebook group",
        "{name} fb community",
    ],
    "3f_social_FB_IG_paid": [
        "Meta Ad Library {name}",
        "{name} facebook ads",
        "{name} instagram ads",
    ],
    "3g_social_Instagram_owned": [
        "{name} instagram",
        "{name} instagram reels",
        "{name} on instagram",
    ],
    "3h_social_TikTok_owned": [
        "{name} tiktok",
        "{name} tiktok challenge",
        "#{name} tiktok",
        "{name} on tiktok",
    ],
    "3i_social_TikTok_paid": [
        "TikTok Creative Center {name}",
        "{name} tiktok ads",
    ],
    # 4 KOL / PR
    "4_kol_pr": [
        '"{name}" TechCrunch',
        '"{name}" Forbes',
        '"{name}" Bloomberg',
        'best {category} tools {name}',
        "{name} podcast",
        "{name} founder podcast",
        "{name} newsletter",
        "{name} sponsored newsletter",
        '"{name}" as featured in',
        "{name} funding round",
        "{name} series A",
        "{name} award",
        "{name} G2",
        "{name} Capterra",
    ],
    # 5 社区 / 社群运营
    "5_community": [
        "r/{name}",
        "{name} discord",
        "{name} slack community",
        "{name} ambassador program",
        "{name} advocate program",
        "{name} templates community",
        "{name} user generated content",
        "{name} g2 reviews",
        "{name} capterra reviews",
    ],
    # 6 广告投放（全平台）
    "6_paid": [
        "Meta Ad Library {name}",
        "Google Ads Transparency {name}",
        "TikTok Creative Center {name}",
        "LinkedIn Ad Library {name}",
        "{name} reddit ads",
        "{name} youtube ads",
        "{name} performance marketing",
    ],
    # 7 SEO / GEO
    "7_seo_geo": [
        "{domain} traffic",
        "similarweb {domain}",
        "ahrefs {domain}",
        "semrush {domain}",
        "site:{domain}",
        '"{name}" -site:{domain}',
        "{name} vs",
        "{category} tool",
        "{name} alternative",
        "{name} chatgpt recommendation",
        "{name} perplexity",
        "{name} google ai overview",
    ],
    # 8 公开视频 & 访谈（强制采集）
    "8_videos_interviews": [
        "{name} founder interview",
        "{name} podcast interview",
        "{name} on podcast",
        "{name} conference talk",
        "{name} product demo video",
        "{name} youtube channel official",
        '"{name}" founder "interview" {year}',
    ],
    # 9 近三个月增长动作
    "9_last3months": [
        "{name} news {year}",
        "{name} update {year}",
        "{name} launch {year}",
        "{name} funding {year}",
        "{name} partnership {year}",
        "{name} new feature {year}",
        "{name} changelog {year}",
        "{name} tiktok {year}",
        "{name} instagram {year}",
        "{name} reddit {year}",
        "{name} ama {year}",
        "best {category} tools {year}",
    ],
}

# 中文出海补充查询（market=cn 时启用）
CN_PHASE = {
    "cn_overseas": [
        "{name} 出海",
        "{name} 海外市场",
        "{name} 全球化",
        "{name} 海外增长",
        "{name} 北美 市场",
        "{name} 社媒 运营 海外",
    ],
}


def build(name, domain, category, market, year):
    cat = category or "<category>"
    dom = domain or "<domain>"
    result = {}
    for phase, templates in PHASES.items():
        result[phase] = [
            t.format(name=name, domain=dom, category=cat, year=year) for t in templates
        ]
    if market == "cn":
        result["cn_overseas"] = [
            t.format(name=name, domain=dom, category=cat, year=year)
            for t in CN_PHASE["cn_overseas"]
        ]
    return result


def main():
    ap = argparse.ArgumentParser(description="Generate SaaS overseas growth research queries.")
    ap.add_argument("name", help="Product name, e.g. Notion")
    ap.add_argument("--domain", default="", help="Official website domain, e.g. notion.so")
    ap.add_argument("--category", default="", help="Category keyword, e.g. project management")
    ap.add_argument("--market", default="global", choices=["global", "cn"], help="Market focus")
    ap.add_argument("--year", default=str(datetime.now().year), help="Research year, default current year")
    ap.add_argument("--out", default="", help="Optional path to write JSON query plan")
    args = ap.parse_args()

    plan = build(args.name, args.domain, args.category, args.market, args.year)

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(plan, f, ensure_ascii=False, indent=2)
        print(f"Wrote {args.out}", file=sys.stderr)

    for phase, queries in plan.items():
        print(f"\n### {phase}")
        for q in queries:
            print(f"- {q}")


if __name__ == "__main__":
    main()
