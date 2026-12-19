#!/usr/bin/env python3
"""アプリのページ全部に、共有したときの画像（OGP）と構造化データの足りない項目を入れる。2026-12-16。

LP・ガイド・使い方ページは作り方が何通りもある（apps/_lp.py・~/appstats/lp_kit.py・guide_kit.py・手書き）ので、
できあがった HTML に後から足す。★ページを作り直したら、公開の前に必ずこれを流す（何度流しても同じ結果になる）。
  python3 seo_tags.py            # 入れ直す
  python3 seo_tags.py --check    # 書かずに、抜けだけ出す

- OGP：title・description・canonical はページの値をそのまま使う。画像＝og/<slug>_<言語>.png（zh-Hans→zh・pt-BR→pt）があればそれ、無ければ og/<slug>.png（＝英語）。2026-12-19 言語別に。
  画像がまだ無いアプリは og:image を入れない（リンク切れを作らない）
- 構造化データ：SoftwareApplication に 画像・提供元（minari）・App Store のページ（sameAs）を足し、パンくずを入れる
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://tdsms-mnr.github.io/minari-app-feeds/"
MARK = "<!-- seo -->", "<!-- /seo -->"
ORG = {"@type": "Organization", "@id": BASE + "#minari", "name": "minari", "url": BASE}
OG_LOCALE = {"en": "en_US", "ja": "ja_JP", "ko": "ko_KR", "zh-Hans": "zh_CN", "zh-Hant": "zh_TW", "de": "de_DE", "fr": "fr_FR",
             "es": "es_ES", "it": "it_IT", "nl": "nl_NL", "pl": "pl_PL", "pt-BR": "pt_BR", "ru": "ru_RU", "th": "th_TH",
             "tr": "tr_TR", "uk": "uk_UA", "vi": "vi_VN", "id": "id_ID"}
LD = re.compile(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', re.S)


def nodes(data):
    return data["@graph"] if isinstance(data, dict) and "@graph" in data else (data if isinstance(data, list) else [data])


def one(pat, t):
    m = re.search(pat, t, re.S)
    return html.unescape(m.group(1).strip()) if m else ""


def app_name(slug):
    t = open(os.path.join(HERE, "apps", slug, "index.html"), encoding="utf-8").read()
    for _, body, _ in LD.findall(t):
        for n in nodes(json.loads(body)):
            if n.get("@type") == "SoftwareApplication":
                return n["name"]
    return re.split(r" [—–-] | \| ", one(r"<title>(.*?)</title>", t))[0]


def process(rel):
    path = os.path.join(HERE, rel)
    t = open(path, encoding="utf-8").read()
    can = one(r'<link rel="canonical" href="([^"]+)"', t)
    if 'http-equiv="refresh"' in t or re.search(r'name="robots"[^>]*noindex', t) or not can:
        return None
    slug = rel.split("/")[1]
    lang = one(r'<html lang="([^"]+)"', t) or "en"
    title, desc = one(r"<title>(.*?)</title>", t), one(r'<meta name="description" content="([^"]*)"', t)
    new = re.sub(re.escape(MARK[0]) + ".*?" + re.escape(MARK[1]) + "\n", "", t, flags=re.S)

    # 1. OGP
    e = lambda s: html.escape(s, quote=True)
    suf = {"zh-hans": "zh", "pt-br": "pt"}.get(lang.lower(), lang.lower())
    img = next((p for p in ([f"og/{slug}_{suf}.png"] if suf != "en" else []) + [f"og/{slug}.png"]
                if os.path.exists(os.path.join(HERE, p))), None)
    tags = [("property", "og:type", "website"), ("property", "og:site_name", "minari"), ("property", "og:title", title),
            ("property", "og:description", desc), ("property", "og:url", can), ("property", "og:locale", OG_LOCALE.get(lang, "en_US"))]
    if img:
        tags += [("property", "og:image", BASE + img), ("property", "og:image:width", "1200"), ("property", "og:image:height", "630")]
    tags.append(("name", "twitter:card", "summary_large_image" if img else "summary"))
    block = MARK[0] + "\n" + "".join(f'<meta {k}="{n}" content="{e(v)}">\n' for k, n, v in tags if v) + MARK[1] + "\n"
    i = new.index("\n", new.index('<link rel="canonical"')) + 1
    new = new[:i] + block + new[i:]

    # 2. 構造化データ
    name, home = app_name(slug), BASE + ("ja/" if lang == "ja" else "")
    has_ja = os.path.exists(os.path.join(HERE, "apps", slug, "ja", "index.html"))
    lp = f"{BASE}apps/{slug}/" + ("ja/" if lang == "ja" and has_ja else "")
    crumbs = [("minari", home), (name, lp)] + ([] if re.fullmatch(rf"apps/{slug}/(?:[\w-]+/)?index\.html", rel) and "/faq/" not in rel
                                              else [(re.split(r" — ", title)[0], can)])
    if crumbs[-1][1] != can and len(crumbs) == 2:
        crumbs[-1] = (name, can)     # 英・日以外の LP は自分の URL を指す
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": n + 1, "name": a, "item": b} for n, (a, b) in enumerate(crumbs)]}
    m = LD.search(new)
    if m:
        data = json.loads(m.group(2))
        graph = [n for n in nodes(data) if n.get("@type") not in ("BreadcrumbList",)]
        for n in graph:
            if n.get("@type") == "SoftwareApplication":
                n["image"] = f"{BASE}icons/{slug}.png"
                n["publisher"] = ORG
                own = one(r'name="apple-itunes-app" content="app-id=(\d+)"', t)
                if own:
                    n["sameAs"] = "https://apps.apple.com/app/id" + own
                if can.endswith(f"apps/{slug}/"):
                    n["inLanguage"] = sorted(set(re.findall(r'hreflang="([\w-]+)"', t)) - {"x-default"}) or ["en"]
                else:
                    n["inLanguage"] = [lang]
        out = {"@context": "https://schema.org", "@graph": graph + [bc]}
        new = new[:m.start(2)] + json.dumps(out, ensure_ascii=False, indent=1) + new[m.end(2):]
    else:
        out = {"@context": "https://schema.org", "@graph": [bc]}
        j = new.index(MARK[1] + "\n") + len(MARK[1]) + 1
        new = new[:j - len(MARK[1]) - 1] + '<script type="application/ld+json">\n' + json.dumps(out, ensure_ascii=False, indent=1) + "\n</script>\n" + new[j - len(MARK[1]) - 1:]
    if new != t and "--check" not in sys.argv:
        open(path, "w", encoding="utf-8").write(new)
    return dict(rel=rel, img=bool(img), desc=bool(desc), changed=new != t, slug=slug)


if __name__ == "__main__":
    rows = []
    for d, _, fs in os.walk(os.path.join(HERE, "apps")):
        for f in sorted(fs):
            if f == "index.html":
                r = process(os.path.relpath(os.path.join(d, f), HERE))
                if r:
                    rows.append(r)
    print(len(rows), "ページ／変えた", sum(r["changed"] for r in rows))
    print("画像がまだ無いアプリ:", " ".join(sorted({r["slug"] for r in rows if not r["img"]})) or "なし")
    print("description が無いページ:", [r["rel"] for r in rows if not r["desc"]] or "なし")
