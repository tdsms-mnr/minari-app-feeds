"""紹介ページ（2026-12 作り直し・アプリごとに別デザイン）の共通部品。

各アプリは apps/_lp2/<slug>.py に build() を書き、ここの部品で本文を組む。
  python3 apps/_lp2/run.py <slug> [<slug> ...]   # apps/<slug>/ja/index.html を書く（all＝全部）
デザインの元＝Figma Lf0SwSshNIaMLn8geTL2vs「03 紹介ページ 案（2026-12-17）」。文言は Figma のまま（変えない）。

今のページ（apps/<slug>/ja/index.html）から、タイトル・説明・canonical・hreflang・構造化データ・よくある質問・
App Store のリンク・プライバシーのリンク・言語の行を読み取って引き継ぐ。OGP は公開前に seo_tags.py が入れ直す。
"""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
APPS = os.path.dirname(HERE)
ROOT = "https://tdsms-mnr.github.io/minari-app-feeds/"
e = html.escape

# 並び＝Figma の「ほかのアプリ」と同じ（親ページの並び）
ALL = [
    ("savebar", "Savebar", "貯金の目標をホーム画面に"), ("datto", "Datto", "あと何日をホーム画面に"),
    ("kotoba", "Kotoba", "好きな言葉をホーム画面に"), ("mantel", "Mantel", "好きな写真をホーム画面に"),
    ("bookspine", "Bookspine", "読んだ本をホーム画面に"), ("museday", "Museday", "毎日1枚の名画をホーム画面に"),
    ("todayboard", "Todayboard", "カレンダーを分けて表示"), ("threeline", "Threeline", "今日の3つをホーム画面に"),
    ("leafday", "Leafday", "今日水をやる鉢をホーム画面に"), ("feelboard", "Feelboard", "1年の気分を1枚の絵に"),
    ("weeklybump", "Petalweek", "妊娠週数をホーム画面に"), ("rowmark", "Rowmark", "編み物の段数をロック画面で"),
    ("nightwick", "Nightwick", "手元の棚から、今夜の1本を"), ("driftfall", "Driftfall", "自分の写真に雪と花びらを"),
    ("classicallog", "ClassicalLog", "クラシック演奏会の記録"), ("slowdial", "Slowdial", "減っていく円盤のタイマー"),
    ("farwalk", "Farwalk", "誰かのところまで、実際の距離を歩く"), ("ukiyobook", "Ukiyobook", "浮世絵を壁紙と画帖に"),
    ("backlabel", "Backlabel", "海外コスメの全成分を日本語で"), ("petalbook", "Petalbook", "閉じると、花が本にはさまる"),
    ("awayglass", "Awayglass", "閉じている間だけ、砂が落ちる"), ("star", "Star", "今夜の本物の星空を、部屋で"),
    ("aurora", "Northwatch", "今夜、オーロラはどっちの空に"), ("bogday", "Bogday", "食虫植物を本物どおりに育てる"),
    ("shinkai", "Stilldeep", "深海の生きものを飼う"), ("noodlepass", "Noodlepass", "食べた袋麺のパスポート"),
    ("whichbloom", "Whichbloom", "今日の花粉を、植物の名前で"), ("dinosaur", "Bonewalk", "歩くと、化石が出てくる"),
    ("giftline", "Giftline", "どのお店の物も、一つの欲しいものリストに"), ("saypost", "Saypost", "声で書く、季節のはがき"),
]
NAME = {s: n for s, n, _ in ALL}
STORE_ID = {"farwalk": "6812917975", "slowdial": "6816011464"}


def _one(pat, t, default=""):
    m = re.search(pat, t, re.S)
    return m.group(1) if m else default


L = "ja"  # 今組んでいるページの言語（サイトのフォルダ名。en＝アプリの直下）。i18n.render が切り替える


def page_path(slug, lang):
    return os.path.join(APPS, slug, "index.html") if lang == "en" else os.path.join(APPS, slug, lang, "index.html")


def read_current(slug, lang="ja"):
    """今のページから引き継ぐもの。"""
    path = page_path(slug, lang)
    t = open(path, encoding="utf-8").read()
    t_noseo = re.sub(r"<!-- seo -->.*?<!-- /seo -->\n?", "", t, flags=re.S)
    lds = re.findall(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', t_noseo, re.S)
    faq = []
    for body in lds:
        data = json.loads(body)
        nodes = data["@graph"] if isinstance(data, dict) and "@graph" in data else (data if isinstance(data, list) else [data])
        for n in nodes:
            if n.get("@type") == "FAQPage":
                faq += [(q["name"], q["acceptedAnswer"]["text"]) for q in n["mainEntity"]]
    store = _one(r'href="(https://apps\.apple\.com/[^"]+)"', t)
    if not store and slug in STORE_ID:  # 今のページにリンクが無いアプリ
        store = "https://apps.apple.com/app/id%s?pt=129250766&amp;ct=lp-%s-%s&amp;mt=8" % (STORE_ID[slug], slug, lang)
    priv = _one(r'<a href="([^"]+)"[^>]*>\s*プライバシー', t) or _one(r'<a href="([^"]*privacy[^"]*)"', t)
    if priv and re.fullmatch(r"(\.\./)+privacy/", priv):  # 中身の無い仮の行き先
        priv = ""
    if not priv and lang != "ja":  # その言語のページに無ければ日本語ページのもの（外部URLだけ）
        jp = read_current(slug, "ja")["priv"] or ""
        priv = jp if jp.startswith("http") else ""
    guides = []
    for href, label in re.findall(r'<a href="([^"]*guide/[^"]*)"[^>]*>(.*?)</a>', t, re.S):
        label = re.sub(r"<[^>]+>", "", label).strip()
        if label and href not in [g[0] for g in guides]:
            guides.append((href, label))
    return dict(
        title=_one(r"<title>(.*?)</title>", t), desc=_one(r'<meta name="description" content="([^"]*)"', t),
        itunes=_one(r'(<meta name="apple-itunes-app"[^>]*>)', t), canonical=_one(r'(<link rel="canonical"[^>]*>)', t),
        alternates="\n".join(re.findall(r'<link rel="alternate" hreflang[^>]*>', t)), lds=lds, faq=faq,
        store=store, priv=priv, guides=guides, slug=slug,
        langs_row=_one(r'(<p class="langs-row".*?</p>)', t),
        html_lang=_one(r'<html lang="([^"]+)"', t, "ja"),
        badge_src=_one(r'<img[^>]*src="([^"]*badge_[^"]*\.svg)"', t),
    )


# ---------------------------------------------------------------- 部品

def img(slug, name):
    return "../img/lp2/%s.jpg" % name


def phone(name, cls="", alt="", slug=None, style=""):
    """アプリの画面（角丸の画面だけ・Figma の PH と同じ）。name＝img/lp2 の名前。"""
    return ('<figure class="ph %s"%s><img src="../img/lp2/%s.jpg" alt="%s" loading="lazy" decoding="async"></figure>'
            % (cls, ' style="%s"' % style if style else "", name, e(alt)))


def crop(name, sx, sy, sw, sh, cls="", r=None, style=""):
    """画面の一部（Figma の CROP）。座標は幅600・高さ1304の画面での値。"""
    fullh = 1304
    px = 0 if sw >= 600 else sx / (600 - sw) * 100
    py = 0 if sh >= fullh else sy / (fullh - sh) * 100
    st = ("aspect-ratio:%s/%s;background-image:url(../img/lp2/%s.jpg);background-size:%.3f%% auto;"
          "background-position:%.3f%% %.3f%%;" % (sw, sh, name, 600 / sw * 100, px, py))
    if r is not None:
        st += "border-radius:%s;" % r
    return '<div class="crop %s" style="%s%s" role="img" aria-label=""></div>' % (cls, st, style)


def badge(store, cls=""):
    return ('<a class="badge %s" href="%s"><img src="../img/badge_ja.svg" alt="App Storeからダウンロード" width="163" height="54"></a>'
            % (cls, store))


def nav(slug, cls=""):
    return ('<nav class="nav %s"><a class="nav-app" href="./"><img src="../../../icons/%s.png" alt="" width="36" height="36">'
            '<span class="sf">%s</span></a><a class="nav-lang sf" href="../" hreflang="en">English</a></nav>'
            % (cls, slug, NAME[slug]))


def price(free_items, pro_title, pro_price, pro_items, pro_note="", free_title="無料", free_price="¥0", cls="", extra=""):
    """料金の2枚（無料／Pro）。Figma の PRICE と同じ並び。extra＝カードの下に置く HTML（購読の注記など）。"""
    li = lambda xs: "".join("<li>%s</li>" % e(x) for x in xs)
    note = '<p class="pnote">%s</p>' % e(pro_note) if pro_note else ""
    return ('<div class="price %s"><div class="pcard free"><div class="phead"><b>%s</b><b class="pp">%s</b></div><ul>%s</ul></div>'
            '<div class="pcard pro"><div class="phead"><b>%s</b><b class="pp">%s</b></div><ul>%s</ul>%s</div></div>%s'
            % (cls, e(free_title), e(free_price), li(free_items), e(pro_title), e(pro_price), li(pro_items), note, extra))


def others(slug, style="grid", cls=""):
    """ほかのアプリ（自分以外の29本）。style＝grid（アイコンの格子）・chips（札）・list（3列の行）。
    ほかの見せ方はページ側で others_items() を使って組む。"""
    items = others_items(slug)
    if style == "grid":
        lis = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy" width="64" height="64"><span class="sf">%s</span></a></li>'
                      % (h, i, n) for _, n, _, h, i in items)
    elif style == "chips":
        lis = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy" width="28" height="28"><span class="sf">%s</span></a></li>'
                      % (h, i, n) for _, n, _, h, i in items)
    else:
        lis = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy" width="44" height="44"><span><b class="sf">%s</b>%s</span></a></li>'
                      % (h, i, n, e(l)) for _, n, l, h, i in items)
    return '<ul class="xa xa-%s %s">%s</ul>' % (style, cls, lis)


def others_items(slug):
    return [(s, n, l, "../../%s/ja/" % s, "../../../icons/%s.png" % s) for s, n, l in ALL if s != slug]


def faq_block(cur, cls=""):
    """よくある質問（今のページから引き継ぐ）。答えはテキストのまま。"""
    if not cur["faq"]:
        return ""
    qs = "".join('<details class="q"><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in cur["faq"])
    gl = ""
    if cur["guides"]:
        gl = '<p class="guides">%s</p>' % " ・ ".join('<a href="%s">%s</a>' % (h, l) for h, l in cur["guides"])
    return '<div class="faq %s"><h2 class="h3">よくある質問</h2>%s%s</div>' % (cls, qs, gl)


def footer(cur, cls=""):
    priv = cur["priv"] or "../../../privacy/"
    d = " ・ " if L == "ja" else " · "
    return ('<footer class="foot %s"><p>Made by minari%s<a href="%s">プライバシーポリシー</a>%s'
            '<a href="mailto:minariapps@gmail.com">お問い合わせ</a>%s<a href="../../../ja/">すべてのアプリ</a></p>%s</footer>'
            % (cls, d, priv, d, d, cur["langs_row"]))


def br(s):
    """Figma の改行（⏎）を <br> に。e() 済みの文に使う。"""
    return e(s).replace("\n", "<br>")


# ---------------------------------------------------------------- 共通の CSS と JS

BASE_CSS = """
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Zen Kaku Gothic New",-apple-system,BlinkMacSystemFont,"Hiragino Sans",sans-serif;
 font-weight:500;line-height:1.75;-webkit-font-smoothing:antialiased;word-break:auto-phrase;overflow-x:hidden}
img{max-width:100%;display:block}
a{color:inherit}
.sf{font-family:-apple-system,BlinkMacSystemFont,"SF Pro Display","Helvetica Neue",sans-serif;letter-spacing:-.01em}
.w{max-width:1248px;margin:0 auto;padding:0 24px;position:relative}
h1,h2,.h1,.h2,.h3{font-weight:700;margin:0;letter-spacing:.04em;line-height:1.4}
h1,.h1{font-size:clamp(34px,4.6vw,66px)}
h2,.h2{font-size:clamp(25px,3.6vw,52px)}
.h3{font-size:clamp(24px,2.8vw,40px)}
.lead{font-size:clamp(16px,1.4vw,20px);opacity:.82;margin:24px 0 0;max-width:34em}
.nav{display:flex;justify-content:space-between;align-items:center;padding:28px 48px;position:relative;z-index:3}
.nav-app{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:600;font-size:18px}
.nav-app img{width:36px;height:36px;border-radius:8px}
.nav-lang{font-size:15px;text-decoration:none;opacity:.8}
.badge{display:inline-block;margin-top:36px}
.badge img{height:54px;width:auto}
.ph{margin:0;aspect-ratio:600/1304;border-radius:12.5%/5.752%;overflow:hidden;
 box-shadow:0 24px 60px -20px rgba(0,0,0,.28);background:#000}
.ph img{width:100%;height:100%;object-fit:cover}
.crop{background-repeat:no-repeat;border-radius:28px}
.sec{position:relative;padding:clamp(80px,10vw,150px) 0}
.row{display:grid;grid-template-columns:1fr minmax(240px,380px);gap:clamp(40px,6vw,120px);align-items:center}
.row.rev{grid-template-columns:minmax(240px,380px) 1fr}
.row.rev>.ph,.row.rev>.vis{order:-1}
.price{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:48px}
.pcard{border-radius:28px;padding:36px 40px 40px;background:var(--p-free,#fff);color:var(--p-free-ink,var(--ink))}
.pcard.pro{background:var(--p-pro,#333);color:var(--p-pro-ink,#fff)}
.phead{display:flex;justify-content:space-between;align-items:baseline;gap:16px;font-size:20px}
.phead .pp{font-size:26px}
.pcard ul{list-style:none;padding:0;margin:20px 0 0;font-size:16px;line-height:1.9;opacity:.88}
.pnote{font-size:13px;opacity:.65;margin:14px 0 0}
.terms{font-size:13px;opacity:.7;margin:20px 0 0;line-height:1.8}
.xa{list-style:none;margin:40px 0 0;padding:0}
.xa a{text-decoration:none}
.xa-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:28px 12px}
.xa-grid a{display:flex;flex-direction:column;align-items:center;gap:10px;font-size:13px;text-align:center}
.xa-grid img{width:64px;height:64px;border-radius:14px;box-shadow:0 0 0 .5px rgba(0,0,0,.1)}
.xa-chips{display:flex;flex-wrap:wrap;gap:12px}
.xa-chips a{display:flex;align-items:center;gap:8px;padding:8px 16px 8px 8px;border-radius:999px;background:var(--chip,#fff);font-size:14px;font-weight:600}
.xa-chips img{width:28px;height:28px;border-radius:7px}
.xa-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:4px 32px}
.xa-list a{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:1px solid var(--rule,rgba(0,0,0,.1));font-size:14px}
.xa-list img{width:44px;height:44px;border-radius:10px}
.xa-list b{display:block;font-size:16px}
.xa-list span{opacity:.75}
.xa-list b{opacity:1}
.faq{max-width:860px;margin:0 auto}
.faq .q{border-top:1px solid var(--rule,rgba(0,0,0,.12));padding:20px 0}
.faq .q:last-of-type{border-bottom:1px solid var(--rule,rgba(0,0,0,.12))}
.faq summary{cursor:pointer;font-weight:700;font-size:17px;list-style:none;position:relative;padding-right:32px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:-2px;font-size:22px;font-weight:400;opacity:.6}
.faq details[open] summary::after{content:"−"}
.faq .q p{margin:10px 0 0;opacity:.8;font-size:16px}
.faq h2{margin-bottom:32px}
.faq .guides{margin:24px 0 0;font-size:15px}
.foot{text-align:center;font-size:13px;padding:40px 24px 24px;opacity:.8}
.foot p{margin:0 0 8px}
.foot a{text-decoration:none}
.foot .langs-row{opacity:.8}
.center{text-align:center}
.center .lead{margin-left:auto;margin-right:auto}
/* 出てくる動き（JS が html に .js を付けたときだけ） */
.js [data-r]{opacity:0;transform:translateY(28px);transition:opacity .9s ease,transform .9s cubic-bezier(.2,.7,.2,1)}
.js [data-r].in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.js [data-r]{opacity:1;transform:none;transition:none}}
@media (max-width:820px){
 .nav{padding:20px 20px}
 .row,.row.rev{grid-template-columns:1fr;gap:48px}
 .row>.ph,.row.rev>.ph{width:min(72vw,320px);justify-self:center}
 .row.rev>.ph,.row.rev>.vis{order:0}
 .price{grid-template-columns:1fr}
 .pcard{padding:28px 24px 32px}
 .xa-grid{grid-template-columns:repeat(auto-fill,minmax(76px,1fr));gap:22px 8px}
 .xa-grid img{width:56px;height:56px;border-radius:12px}
 .xa-grid a{font-size:11px}
 .badge img{height:48px}
 p br{display:none}
}
"""

BASE_JS = """
if(!/still/.test(location.search))document.documentElement.classList.add('js');
addEventListener('DOMContentLoaded',()=>{
 const io=new IntersectionObserver(es=>{for(const x of es){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}}},{rootMargin:'0px 0px -12% 0px'});
 document.querySelectorAll('[data-r],[data-in]').forEach(el=>io.observe(el));
});
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap" rel="stylesheet">')


def page(slug, cur, body, css="", js="", theme="#ffffff"):
    lds = "\n".join('<script type="application/ld+json">\n%s\n</script>' % b for b in cur["lds"])
    return f"""<!doctype html>
<html lang="ja">
<meta charset="utf-8">
<script src="/minari-app-feeds/legacy-notice.js" defer></script>
<meta name="viewport" content="width=device-width, initial-scale=1">
{cur['itunes']}
<title>{cur['title']}</title>
<meta name="description" content="{cur['desc']}">
{cur['canonical']}
{cur['alternates']}
<meta name="theme-color" content="{theme}">
{FONTS}
<style>{BASE_CSS}{css}</style>
<script>{BASE_JS}{js}</script>
{lds}
<body class="lp-{slug}">
{body}
</body>
"""


def write(slug, htmltext):
    path = os.path.join(APPS, slug, "ja", "index.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(htmltext)
    print("wrote", os.path.relpath(path, os.path.dirname(APPS)))
