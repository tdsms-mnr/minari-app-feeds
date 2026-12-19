"""Kotoba — 色の札が重なっていく。札の中は「タグ · 出典」と言葉（アプリの札と同じ組み）。Figma 32:236"""

FAN = ["#6F5B4E", "#C0775C", "#B98E8C", "#7C8C6E", "#6B6B47", "#A8998A", "#6E5566", "#3E4C5E", "#3A3A3C", "#E8D5C8", "#CAD2BE"]
ROT = [46, 42, 38, 34, 29, 25, 21, 17, 13, 8, 4]

CSS = """
:root{--bg:#FAF7F2;--ink:#332B24;--iv:#EFE7DB}
body{background:var(--bg)}
.hero{text-align:center;padding:0 0 120px}
.hero .nav{padding:44px 80px}
.hero h1{margin-top:60px;font-size:clamp(32px,5vw,72px)}
.tags{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:32px}
.tags span{height:41px;padding:0 22px;border-radius:24px;background:var(--iv);font-weight:700;font-size:16px;display:flex;align-items:center}
.tags span.on{background:#B0735C;color:#fff}
.hero .badge{margin-top:40px}
.cards{padding:0 40px 40px}
.card{position:relative;border-radius:56px;padding:60px 72px 124px;margin-top:-64px;box-shadow:0 -12px 40px -16px rgba(0,0,0,.18);color:#fff}
.card:first-child{margin-top:0}
.card .src{font-size:20px;margin:0;opacity:.9}
.card .q{font-size:clamp(28px,3.6vw,52px);font-weight:700;margin:8px 0 0;line-height:1.4;letter-spacing:.04em}
.card.lt{color:var(--ink)}
.card .lead{opacity:.9}
.js .card{transform:translateY(60px);opacity:.0;transition:transform 1s cubic-bezier(.2,.8,.2,1),opacity .6s}
.js .card.in{transform:none;opacity:1}
.card .row{grid-template-columns:1fr minmax(260px,500px);align-items:start}
.card .ph{border-radius:12.5%/5.752%;box-shadow:0 30px 60px -24px rgba(0,0,0,.35)}
.fan{position:relative;height:520px;max-width:700px;margin:-120px 0 0 auto}
.fan i,.fan .top{position:absolute;left:50%;top:40px;width:520px;height:355px;margin-left:-260px;border-radius:43px;
 box-shadow:0 10px 30px -12px rgba(0,0,0,.25);transform-origin:30% 100%;transition:transform 1.1s cubic-bezier(.3,1,.3,1)}
.js .fan:not(.in) i{transform:none!important}
.fan .top{background:var(--iv);color:var(--ink);padding:40px 44px;text-align:left}
.fan .top small{font-size:17.7px;display:block}
.fan .top b{font-size:42.5px;line-height:1.4;display:block;margin-top:10px}
.price{margin-top:36px}
.pcard{border-radius:36px}
.pcard.free{background:#fff;color:var(--ink)}
.pcard.free ul{color:#6B6B6B;opacity:1}
.pcard.pro{background:var(--ink)}
.pcard.pro ul{color:var(--iv);opacity:1}
.phead b{font-size:24px}.phead .pp{font-size:32px}
.xtags{list-style:none;padding:0;margin:44px 0 0;display:flex;flex-wrap:wrap;gap:14px}
.xtags a{display:flex;align-items:center;gap:12px;height:60px;padding:0 22px 0 8px;border-radius:32px;background:#FAF7F2;color:var(--ink);text-decoration:none;font-weight:600;font-size:17px}
.xtags img{width:44px;height:44px;border-radius:11px}
.card.close{text-align:center;padding-bottom:80px}
.card.close h2{font-size:clamp(30px,4.4vw,64px)}
.card.close .badge{margin-top:40px}
.after{padding:40px 24px 0}
@media (max-width:820px){
 .hero .nav{padding:20px}
 .cards{padding:0 10px 20px}
 .card{border-radius:32px;padding:36px 22px 90px;margin-top:-40px;overflow:hidden}
 .card .src{font-size:15px}
 .card .row{grid-template-columns:1fr}.card .row>.ph{width:min(72vw,300px);justify-self:center}
 .fan{height:330px;margin:20px auto 0;max-width:300px}
 .fan i,.fan .top{width:300px;height:205px;margin-left:-150px;border-radius:26px}
 .fan .top{padding:22px 24px}.fan .top small{font-size:12px}.fan .top b{font-size:24px}
 .xtags a{height:48px;font-size:15px}.xtags img{width:34px;height:34px}
 .phead b{font-size:20px}.phead .pp{font-size:26px}
}
"""


def card(bg, inner, cls="", z=1):
    return '<section class="card %s" data-in style="background:%s;z-index:%d">%s</section>' % (cls, bg, z, inner)


def build(k, cur):
    fan = "".join('<i style="background:%s;transform:rotate(%ddeg)"></i>' % (c, -r) for c, r in zip(FAN, ROT))
    xt = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy"><span class="sf">%s</span></a></li>'
                 % (h, ic, n) for _, n, _, h, ic in k.others_items("kotoba"))
    cards = "".join([
        card("#6F5B4E", '<p class="src">座右の銘 · 上杉鷹山</p><p class="q">為せば成る　為さねば成らぬ　何事も</p>', z=1),
        card("#C0775C", '<p class="src">仕事 · ことわざ</p><p class="q">急がば回れ</p>', z=2),
        card("#7C8C6E", f"""<div class="row"><div><p class="src">ホーム画面 · ロック画面</p><h2 class="q">支えの一言を、<br>毎日目に入る場所に。</h2>
          <p class="lead" style="margin-top:56px">ウィジェットに好きな一つを固定表示。<br>タップすると、その言葉をアプリで開きます。</p></div>
          {k.phone('home', alt='Kotobaのウィジェットがあるホーム画面')}</div>""", z=3),
        card("#E8D5C8", f"""<p class="src">出典 · タグ · 背景色</p><h2 class="q">出典もタグも、<br>自分の色で。</h2>
          <p class="lead" style="margin-top:56px">言葉に、出典・言った人、タグ、背景色を付けて登録。<br>タグで絞り込み、キーワードで検索できます。</p>
          <div class="fan" data-in>{fan}<div class="top"><small>休息 · ことわざ</small><b>明日は<br>明日の風が吹く</b></div></div>""", "lt", z=4),
        card("#EFE7DB", f"""<p class="src">料金のこと</p><h2 class="q">20件まで、ずっと無料。</h2>
          {k.price(['言葉を20件まで', 'ウィジェットに好きな一つを固定表示', 'タグで絞り込み、キーワードで検索', '広告なし・通知なし・アカウント不要'],
                   'Kotoba Pro', '¥1,300', ['言葉を何件でも', 'ウィジェットを何枚でも', '1時間ごと・日替わり・週替わり', '買い切り・サブスクなし'])}
          <div style="margin-top:56px">{k.faq_block(cur)}</div>""", "lt", z=5),
        card("#3E4C5E", f'<h2 class="q">ほかのアプリ</h2><ul class="xtags">{xt}</ul>', z=6),
        card("#B0735C", f'<h2>集めた言葉を、<br>毎日のそばに。</h2>{k.badge(cur["store"])}', "close", z=7),
    ])
    body = f"""
<header class="hero">
 {k.nav('kotoba')}
 <div class="w">
  <h1>心に留めたい言葉を、<br>いつも見えるところに。</h1>
  <div class="tags"><span class="on">すべて</span><span>#座右の銘</span><span>#仕事</span><span>#習慣</span><span>#休息</span></div>
  {k.badge(cur['store'])}
 </div>
</header>
<div class="cards">{cards}</div>
<div class="after">{k.footer(cur)}</div>
"""
    return k.page("kotoba", cur, body, CSS, theme="#FAF7F2")
