#!/usr/bin/env python3
"""すべてのアプリを並べる親ページ（/ と /ja/）を書き出す。2026-11-23。

載せるのは App Store で公開中のアプリだけ（2026-11-23 に iTunes の lookup で US・JP とも確認した17本）。
並びは累計DLの多い順（監査_推移.md §0）。新しいアプリが公開されたら APPS に1行足して流し直す。
2026-12-16：アプリの画面を主役にしたタイルに変更（先頭6本＝大きいタイル・残り＝4列）。
画面の絵は tiles/<フォルダ>_<en|ja>.jpg（大きいタイルは後ろの画面 _back.jpg も）。無いアプリは画面なしで出る。
タイルの地と文字の色は TILE（アプリの Theme の色から取る）。
使い方：python3 build_index.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://tdsms-mnr.github.io/minari-app-feeds/"

# (フォルダ, 店頭の名前, 英語の一言, 日本語の一言)
APPS = [
    ("savebar", "Savebar", "Savings goals, as a widget", "貯金の目標をホーム画面に"),
    ("datto", "Datto", "Count down to big days", "あと何日をホーム画面に"),
    ("kotoba", "Kotoba", "Your words, as a widget", "好きな言葉をホーム画面に"),
    ("mantel", "Mantel", "Your photos, as a widget", "好きな写真をホーム画面に"),
    ("bookspine", "Bookspine", "Your reads, as a widget", "読んだ本をホーム画面に"),
    ("museday", "Museday", "A painting a day, as a widget", "毎日1枚の名画をホーム画面に"),
    ("todayboard", "Todayboard", "Calendars, kept separate", "カレンダーを分けて表示"),
    ("threeline", "Threeline", "Three things today", "今日の3つをホーム画面に"),
    ("leafday", "Leafday", "Which plants need water today", "今日水をやる鉢をホーム画面に"),
    ("feelboard", "Feelboard", "A year of moods in one picture", "1年の気分を1枚の絵に"),
    ("weeklybump", "Petalweek", "Your pregnancy week, as a widget", "妊娠週数をホーム画面に"),
    ("rowmark", "Rowmark", "Count rows on the Lock Screen", "編み物の段数をロック画面で"),
    ("nightwick", "Nightwick", "Tonight's candle, from your shelf", "手元の棚から、今夜の1本を"),
    ("driftfall", "Driftfall", "Snow and petals on your photos", "自分の写真に雪と花びらを"),
    ("classicallog", "ClassicalLog", "A journal for classical concerts", "クラシック演奏会の記録"),
    ("slowdial", "Slowdial", "A timer you can watch shrink", "減っていく円盤のタイマー"),
    ("farwalk", "Farwalk", "Walk the real distance to someone", "誰かのところまで、実際の距離を歩く"),
    ("ukiyobook", "Ukiyobook", "Ukiyo-e on your wallpaper", "浮世絵を壁紙と画帖に"),
    ("backlabel", "Backlabel", "Read Japanese & Korean labels", "海外コスメの全成分を日本語で"),
    ("petalbook", "Petalbook", "Fold a flower into the book", "閉じると、花が本にはさまる"),
    ("awayglass", "Awayglass", "Fold it shut. The sand falls.", "閉じている間だけ、砂が落ちる"),
    # 2026-12-15 追加（12月公開の9本・公開後の新規DL順）
    ("star", "Star", "The real sky tonight, from your room", "今夜の本物の星空を、部屋で"),
    ("aurora", "Northwatch", "Where the aurora is tonight", "今夜、オーロラはどっちの空に"),
    ("bogday", "Bogday", "Grow carnivorous plants", "食虫植物を本物どおりに育てる"),
    ("shinkai", "Stilldeep", "Keep animals of the deep sea", "深海の生きものを飼う"),
    ("noodlepass", "Noodlepass", "A passport for instant noodles", "食べた袋麺のパスポート"),
    ("whichbloom", "Whichbloom", "Pollen, plant by plant", "今日の花粉を、植物の名前で"),
    ("dinosaur", "Bonewalk", "Walk, and fossils turn up", "歩くと、化石が出てくる"),
    ("giftline", "Giftline", "One wishlist for every shop", "どのお店の物も、一つの欲しいものリストに"),
    ("saypost", "Saypost", "Voice postcards for every season", "声で書く、季節のはがき"),
]

BIG = 6   # 先頭の何本を大きいタイルにするか

# タイルの地・文字の色（アプリの配色から）
TILE = {
    "savebar": ("#C0582F", "#FFFFFF"), "datto": ("#B0735C", "#FFFFFF"), "kotoba": ("#332B24", "#FFFFFF"),
    "mantel": ("#2E6E70", "#FFFFFF"), "bookspine": ("#D8D1C6", "#23201A"), "museday": ("#B79E83", "#1F1F1F"),
    "todayboard": ("#3B55B5", "#FFFFFF"), "threeline": ("#3F7A4A", "#FFFFFF"), "leafday": ("#8CC7A6", "#22301F"),
    "feelboard": ("#3E4A6E", "#FFFFFF"), "weeklybump": ("#EBCED3", "#3A2B30"), "rowmark": ("#34506B", "#FFFFFF"),
    "nightwick": ("#D9B98C", "#2B2427"), "driftfall": ("#3A3335", "#FFFFFF"), "classicallog": ("#23565C", "#FFFFFF"),
    "slowdial": ("#C98B86", "#3B3436"), "farwalk": ("#B5604F", "#FFFFFF"), "ukiyobook": ("#45597A", "#FFFFFF"),
    "backlabel": ("#D9DED6", "#2E332E"), "petalbook": ("#F2EFE8", "#36332E"), "awayglass": ("#46403B", "#F2EAE0"),
    "star": ("#212530", "#F3EEE4"), "aurora": ("#0B1A18", "#CBEFEB"), "bogday": ("#EEF1E8", "#2A3A30"),
    "shinkai": ("#0B222F", "#D9CFC4"), "noodlepass": ("#C2573F", "#FFFFFF"), "whichbloom": ("#D4E3EE", "#2B2F2A"),
    "dinosaur": ("#C98B6B", "#2B2522"), "giftline": ("#F2D64B", "#151515"), "saypost": ("#EEEAE3", "#1B1A18"),
}

T = {
    "en": dict(lang="en", up="", other=("ja/", "日本語"),
               title="minari — small apps for iPhone",
               desc="Small apps for iPhone by minari. No ads in any of them.",
               h1="Small apps for iPhone.",
               sub="No ads in any of them.",
               contact="Contact: "),
    "ja": dict(lang="ja", up="../", other=("../", "English"),
               title="minari — iPhoneの小さなアプリ",
               desc="minariが作るiPhoneの小さなアプリ。どれも広告なし。",
               h1='<span class="nb">iPhoneの、</span><span class="nb">小さなアプリ。</span>',
               sub="どれも広告なし。",
               contact="お問い合わせ："),
}

CSS = """
  :root { --bg:#FFFDFB; --ink:#2B2A28; --dim:#706C66; }
  @media (prefers-color-scheme: dark) { :root { --bg:#1F1E1D; --ink:#EDE9E4; --dim:#A6A29C; } }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--bg); color:var(--ink);
         font-family:-apple-system, BlinkMacSystemFont, "Helvetica Neue", "Hiragino Sans", sans-serif;
         -webkit-font-smoothing:antialiased; -webkit-text-size-adjust:100%; line-height:1.6; }
  a { color:inherit; }
  .wrap { max-width:1168px; margin:0 auto; padding:0 24px; }
  header { display:flex; justify-content:space-between; align-items:center; padding-top:32px; }
  .nb { display:inline-block; }
  .mark { font-weight:600; font-size:17px; text-decoration:none; }
  .lang { font-size:14px; color:var(--dim); text-decoration:none; }
  .hero { padding:88px 0 56px; }
  h1 { font-size:52px; line-height:1.15; font-weight:700; letter-spacing:-0.03em; margin:0 0 12px; }
  .sub { font-size:18px; color:var(--dim); margin:0; }
  .apps { list-style:none; margin:0; padding:0; display:grid; grid-template-columns:repeat(4, 1fr); gap:16px; }
  .apps + .apps { margin-top:16px; }
  .apps.big { grid-template-columns:repeat(2, 1fr); }
  .apps li { container-type:inline-size; }
  .apps a { position:relative; display:block; overflow:hidden; border-radius:24px; aspect-ratio:268/376;
            padding:24px; background:var(--t); color:var(--i); text-decoration:none; }
  .big a { border-radius:28px; aspect-ratio:552/448; padding:32px; }
  .head { display:flex; align-items:center; gap:12px; }
  .icon { width:40px; height:40px; border-radius:9px; flex:none; box-shadow:0 0 0 1px rgba(255,255,255,.22); }
  .apps b { font-weight:600; font-size:18px; line-height:1.3; }
  .line { display:block; text-wrap:balance; margin-top:12px; font-size:14px; font-weight:500; line-height:1.5; }
  .big .head { display:block; }
  .big .icon { display:block; width:56px; height:56px; border-radius:13px; margin-bottom:16px; }
  .big b { font-size:24px; }
  .big .line { margin-top:8px; font-size:16px; max-width:calc(50cqw - 44px); }
  .shot { position:absolute; left:17.2cqw; top:50.7cqw; width:65.6cqw; border-radius:8.9cqw;
          box-shadow:0 0 0 1px rgba(0,0,0,.14); transition:transform .25s ease; }
  .big .shot { left:50cqw; top:8.7cqw; width:44.2cqw; border-radius:6cqw; }
  .big .back { left:27.2cqw; top:35.5cqw; width:38.4cqw; border-radius:5.2cqw; transform:rotate(-5deg); transform-origin:0 0; }
  .apps a:hover .shot:not(.back) { transform:translateY(-8px); }
  .apps a:focus-visible { outline:3px solid var(--ink); outline-offset:3px; }
  footer { padding:80px 0 48px; color:var(--dim); font-size:14px;
           display:flex; flex-wrap:wrap; gap:8px 24px; justify-content:space-between; }
  @media (max-width: 1000px) { .apps { grid-template-columns:repeat(3, 1fr); } }
  @media (min-width: 761px) and (max-width: 1180px) {
    .big a { padding:24px; }
    .big .icon { width:44px; height:44px; border-radius:10px; margin-bottom:12px; }
    .big b { font-size:20px; }
    .big .line { margin-top:6px; font-size:14px; max-width:calc(50cqw - 32px); }
    .big .back { top:45cqw; }
  }
  @media (max-width: 760px) {
    .wrap { padding:0 16px; }
    .hero { padding:56px 0 40px; }
    h1 { font-size:36px; }
    .sub { font-size:16px; }
    .apps { grid-template-columns:repeat(2, 1fr); gap:12px; }
    .apps + .apps { margin-top:12px; }
    .apps.big { grid-template-columns:1fr; }
    .apps a { aspect-ratio:173/272; border-radius:20px; padding:14px; }
    .big a { aspect-ratio:358/344; border-radius:24px; padding:20px; }
    .head { gap:8px; }
    .icon { width:28px; height:28px; border-radius:6px; }
    .apps b { font-size:14px; }
    .line { margin-top:8px; font-size:12px; }
    .big .icon { width:44px; height:44px; border-radius:10px; }
    .big b { font-size:20px; }
    .big .line { margin-top:6px; font-size:14px; max-width:calc(48cqw - 28px); }
    .shot { left:16cqw; top:60cqw; width:68cqw; border-radius:9.2cqw; }
    .big .shot { left:48.6cqw; top:8.9cqw; width:45.8cqw; border-radius:6.2cqw; }
    .big .back { left:25.7cqw; top:48cqw; width:39.1cqw; border-radius:5.3cqw; }
    footer { padding-top:48px; font-size:12px; }
  }
  @media (prefers-reduced-motion: reduce) { .shot { transition:none; } }
  :lang(ja) h1 { letter-spacing:0.01em; line-height:1.35; font-size:48px; }
  @media (max-width: 760px) { :lang(ja) h1 { font-size:30px; } }
  :lang(ja) body { word-break:auto-phrase; }
"""


def page(t):
    e = html.escape
    rows = []
    for folder, name, en, ja in APPS:
        has_ja = os.path.exists(os.path.join(HERE, "apps", folder, "ja", "index.html"))
        href = f"{t['up']}apps/{folder}/" + ("ja/" if t["lang"] == "ja" and has_ja else "")
        line = en if t["lang"] == "en" else ja
        bg, ink = TILE.get(folder, ("#E9E4DC", "#2B2A28"))
        big = len(rows) < BIG
        def shot(tail, cls):
            f = f"tiles/{folder}_{t['lang']}{tail}.jpg"
            lazy = "" if len(rows) < 2 else ' loading="lazy"'
            return f'<img class="shot{cls}" src="{t["up"]}{f}" alt=""{lazy}>' if os.path.exists(os.path.join(HERE, f)) else ""
        rows.append(f'  <li><a href="{href}" style="--t:{bg};--i:{ink}">{shot("_back", " back") if big else ""}{shot("", "")}'
                    f'<span class="head"><img class="icon" src="{t["up"]}icons/{folder}.png" alt=""><b>{name}</b></span>'
                    f'<span class="line">{e(line)}</span></a></li>')
    url = BASE + ("" if t["lang"] == "en" else "ja/")
    items = [{"@type": "ListItem", "position": i + 1, "name": name, "description": en if t["lang"] == "en" else ja,
              "url": f"{BASE}apps/{folder}/" + ("ja/" if t["lang"] == "ja" and os.path.exists(os.path.join(HERE, "apps", folder, "ja", "index.html")) else "")}
             for i, (folder, name, en, ja) in enumerate(APPS)]
    org = {"@type": "Organization", "@id": BASE + "#minari", "name": "minari", "url": BASE, "email": "minariapps@gmail.com"}
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        org, {"@type": "WebSite", "name": "minari", "url": BASE, "inLanguage": ["en", "ja"], "publisher": {"@id": org["@id"]}},
        {"@type": "ItemList", "name": t["title"], "numberOfItems": len(items), "itemListElement": items}]}, ensure_ascii=False, indent=1)
    og_img = next((p for p in (["og/index_ja.png"] if t["lang"] == "ja" else []) + ["og/index.png"] if os.path.exists(os.path.join(HERE, p))), None)
    og = "".join(f'<meta property="og:{k}" content="{e(v)}">\n' for k, v in (
        ("type", "website"), ("site_name", "minari"), ("title", t["title"]), ("description", t["desc"]), ("url", url)))
    if og_img:
        og += f'<meta property="og:image" content="{BASE}{og_img}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
    og += f'<meta name="twitter:card" content="{"summary_large_image" if og_img else "summary"}">\n'
    return f"""<!doctype html>
<html lang="{t['lang']}">
<meta charset="utf-8">
<script src="/minari-app-feeds/legacy-notice.js" defer></script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="ja" href="{BASE}ja/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
{og}<script type="application/ld+json">
{ld}
</script>
<style>{CSS}</style>

<div class="wrap">
<header><a class="mark" href="{t['up'] or './'}">minari</a><a class="lang" href="{t['other'][0]}">{t['other'][1]}</a></header>
<section class="hero">
  <h1>{t['h1']}</h1>
  <p class="sub">{e(t['sub'])}</p>
</section>
<ul class="apps big">
{chr(10).join(rows[:BIG])}
</ul>
<ul class="apps">
{chr(10).join(rows[BIG:])}
</ul>
<footer><span>{t['contact']}minariapps@gmail.com</span><span>© 2026 minari</span></footer>
</div>
"""


for lang, t in T.items():
    d = HERE if lang == "en" else os.path.join(HERE, "ja")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(page(t))
    print("wrote", os.path.relpath(os.path.join(d, "index.html"), HERE))
