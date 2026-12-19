"""Backlabel — 韓国コスメの成分表を、日本語で。Figma 44:4199
化粧品の裏のラベルそのもの。上に韓国語の全成分、下に日本語の成分名と一言。最後の行に「未確定」の札。"""

CSS = """
:root{--bg:#D9DED6;--ink:#2E332E;--green:#4F5D4F;--paper:#FBFBF7;--p-free:#FBFBF7;--p-free-ink:#2E332E;--p-pro:#4F5D4F;--p-pro-ink:#fff;--rule:rgba(46,51,46,.25)}
.hero .row{grid-template-columns:1fr minmax(300px,520px);min-height:720px}
.hero h1{font-size:clamp(32px,4vw,58px)}
.facts{font-weight:700;color:var(--green);font-size:16px;margin:28px 0 0}
.facts+.badge{margin-top:24px}
.label{background:var(--paper);border:1px solid #C4CBC0;border-radius:10px;padding:28px 36px 34px;box-shadow:0 26px 60px -30px rgba(46,51,46,.4)}
.label .ko{font-size:15px;font-weight:700;opacity:.55}
.label .kol{font-size:14px;opacity:.55;margin-top:6px;line-height:1.6}
.label .thick{height:2px;background:var(--ink);margin:18px 0 14px}
.label .jah{font-size:18px;font-weight:700}
.label ul{list-style:none;margin:8px 0 0;padding:0}
.label li{display:flex;align-items:baseline;gap:10px;border-top:1px solid rgba(46,51,46,.25);padding:10px 0;font-size:19px;font-weight:700}
.label li:last-child{border-bottom:2px solid var(--ink)}
.label li .dots{flex:1;border-bottom:2px dotted rgba(46,51,46,.3);transform:translateY(-5px)}
.label li span:last-child{font-size:16px;font-weight:500;opacity:.7}
.label li.faint>span:first-child{opacity:.45}
.tag{display:inline-block;background:#C98A5A;color:#fff;border-radius:18px;padding:3px 18px;font-size:15px;font-weight:700}
.js .label li{opacity:0;transform:translateY(8px);transition:opacity .5s,transform .5s}
.js .label.in li{opacity:1;transform:none}
.noscore{background:var(--paper);text-align:center;padding:130px 24px;border-top:2px solid rgba(46,51,46,.75);border-bottom:2px solid rgba(46,51,46,.75)}
.noscore .h2{font-size:clamp(26px,3.1vw,44px)}
.noscore .lead{margin:22px auto 0}
.feat .w>div>.thick{height:2px;background:rgba(46,51,46,.75);margin-bottom:28px;max-width:560px}
.feat .w>div>.thin{height:1px;background:var(--rule);margin-top:36px;max-width:560px}
.feat h2{font-size:clamp(28px,3.3vw,48px)}
.feat .row{min-height:782px}
.feat .tag{margin-top:34px;font-size:17px;padding:5px 22px}
.price-sec .pcard{border-radius:10px}
.price-sec .pcard.free{border:1px solid #C4CBC0}
.xa-list a{border-bottom-color:rgba(46,51,46,.2)}
.xa-list span{opacity:1}
.xa-list span b+*{opacity:.7}
.xtop{border-top:2px solid rgba(46,51,46,.75);padding-top:60px}
.closing{background:var(--green);color:#F4F6F1;text-align:center;padding:140px 0 40px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin:44px auto 0}
.closing .foot{margin-top:100px}
@media (max-width:820px){
 .hero .row{grid-template-columns:1fr;min-height:0}
 .label{padding:22px 20px 24px}
 .label li{font-size:16px}.label li span:last-child{font-size:14px}
 .feat .row{min-height:0}
 .noscore{padding:80px 20px}
 .xa-list{grid-template-columns:1fr 1fr;gap:0 16px}
 .xa-list span b+*{display:none}
 .xa-list a{font-size:0;gap:10px}
 .xa-list b{font-size:14px}
 .xa-list img{width:36px;height:36px;border-radius:8px}
}
"""


# 見本のラベル（ko のページは日本の化粧品を韓国語で読む＝元のラベルは日本語）
LABEL_KO = '<div class="ko">전성분</div><div class="kol">정제수, 글리세린, 나이아신아마이드, 부틸렌글라이콜, 판테놀, …</div>'
LABEL_JA = '<div class="ko">全成分</div><div class="kol">水、グリセリン、ナイアシンアミド、BG、パンテノール、…</div>'


def build(k, cur):
    rows = [("水", "溶かす・薄める"), ("グリセリン", "保湿"), ("ナイアシンアミド", "肌を整える"), ({"en": "Butylene Glycol", "ko": "부틸렌글라이콜"}.get(k.L, "BG"), "保湿"), ("パンテノール", "肌を整える")]
    lis = "".join('<li style="transition-delay:%.2fs"><span>%s</span><span class="dots"></span><span>%s</span></li>' % (0.15 * i, a, b)
                  for i, (a, b) in enumerate(rows))
    lis += '<li class="faint" style="transition-delay:.9s"><span>（かすれた文字）</span><span class="dots"></span><span class="tag">未確定</span></li>'
    label = f"""<div class="label" data-in role="img" aria-label="化粧品の裏のラベルと日本語の全成分">
   {LABEL_KO if k.L != "ko" else LABEL_JA}
   <div class="thick"></div><div class="jah">全成分</div><ul>{lis}</ul></div>"""
    feats = [
        ("result", "成分ごとに、\n何のための成分かを一言で。", "韓国語・英語・日本語の全成分表を読めます。토너（化粧水）のような種類の名前も分かります。使い方と注意書きは、iPhoneの中で翻訳します。", True, ""),
        ("fix", "自信がない成分は、\nそう出す。", "かすれた文字や見慣れない名前は、当て推量で埋めずに「未確定」と出します。候補から選ぶか、名前を入力して直せます。", False, '<span class="tag">未確定</span>'),
        ("detail", "避けたい成分に印を。", "マイリストに入れた成分は、どのラベルを読んでも印が付きます。成分ごとに自分用のメモも残せます。", True, ""),
    ]
    fs = "".join(f"""
<section class="sec feat">
 <div class="w row{' rev' if rev else ''}">
  <div data-r><div class="thick"></div><h2>{k.br(h)}</h2><p class="lead">{k.e(p)}</p><div class="thin"></div>{extra}</div>
  {k.phone(img)}
 </div>
</section>""" for img, h, p, rev, extra in feats)
    body = f"""
<header class="hero">
 {k.nav('backlabel')}
 <div class="w row">
  <div data-r>
   <h1>韓国コスメの成分表を、<br>日本語で。</h1>
   <p class="lead">韓国コスメや海外コスメの裏のラベルを撮ると、全成分をラベルの順に日本語で並べて、ひとつずつ何のための成分かを添えます。</p>
   <p class="facts">点数なし ・ 広告なし ・ アカウント不要</p>
   {k.badge(cur['store'])}
  </div>
  {label}
 </div>
</header>

<section class="noscore" data-r>
 <h2 class="h2">点数や評価はつけません。</h2>
 <p class="lead">製品の良し悪しではなく、ラベルに何が書いてあるかを伝えます。</p>
</section>
{fs}

<section class="sec price-sec" style="padding-top:0">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['ラベルを読むのは何枚でも', 'マイリストとメモ', '保存は10枚まで', '広告なし・アカウント不要'],
           'Backlabel Pro', '¥1,000',
           ['ラベルを何枚でも保存', '2つのラベルをくらべる', '保存したラベルを成分で探す'],
           '買い切り・サブスクなし。')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w xtop">
  <h2 class="h3">ほかのアプリ</h2>
  {k.others('backlabel', 'list')}
 </div>
</section>

<section class="closing">
 <div class="w">
  <h2>ラベルに何が書いてあるか、<br>日本語で。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("backlabel", cur, body, CSS, theme="#D9DED6")
