"""Petalweek — 10枚の花びらで40週。ひと月1枚が週ごとに色づく。Figma 45:3413"""

BG, INK, ROSE, PEONY, OFF, DEEP = "#FBF3F4", "#3A2B30", "#E5A3B1", "#C77D93", "#F0E4E7", "#8E4F62"


def flower(colored, partial=0.0, col=ROSE, cls="", label=""):
    ps = ""
    for i in range(10):
        if i < colored:
            st, c = ' class="on" style="--c:%s;transition-delay:%.2fs"' % (col, 0.15 + i * 0.12), col
        elif i == colored and partial:
            st = ' class="on" style="--c:%s;fill-opacity:%s;transition-delay:%.2fs"' % (col, partial, 0.15 + i * 0.12)
        else:
            st = ' style="--c:%s"' % OFF
        ps += '<ellipse cx="0" cy="-50" rx="18" ry="40" transform="rotate(%d)"%s/>' % (i * 36, st)
    return ('<svg class="fl %s" viewBox="-100 -100 200 200" role="img" aria-label="%s" data-in>%s'
            '<circle r="8" fill="%s" fill-opacity=".85"/></svg>' % (cls, label, ps, DEEP))


CSS = f"""
:root{{--bg:{BG};--ink:{INK};--p-free:#fff;--p-pro:{DEEP};--chip:{BG};--rule:rgba(58,43,48,.12)}}
.fl ellipse{{fill:var(--c);stroke:{BG};stroke-width:1.4;transition:fill .7s ease}}
.js .fl:not(.in) ellipse.on{{fill:{OFF}}}
.hero{{padding:0 0 120px}}
.hero .row{{grid-template-columns:1.25fr minmax(280px,480px);align-items:center;margin-top:40px}}
.hero h1{{font-size:clamp(30px,3.9vw,56px)}}
.wk{{display:flex;align-items:baseline;gap:10px;margin-bottom:10px}}
.wk b{{font-size:clamp(64px,7vw,96px);font-weight:600;letter-spacing:-.04em;line-height:1}}
.wk span{{font-size:28px;opacity:.7}}
.cap{{text-align:center;font-size:20px;font-weight:700;margin-top:16px}}
.hero .fl{{width:100%;max-width:500px}}
.white{{background:#fff}}
.left{{display:block}}
.bar{{background:{BG};border-radius:28px;padding:28px 32px;margin-top:48px;max-width:620px}}
.bar .t{{display:flex;justify-content:space-between;align-items:baseline;gap:12px}}
.bar .t b{{font-size:24px}}.bar .t span{{font-size:16px;opacity:.7}}
.track{{height:10px;border-radius:5px;background:#EAD9DD;margin-top:28px;overflow:hidden}}
.track i{{display:block;height:100%;width:61%;background:{DEEP};border-radius:5px;transform-origin:left;transition:transform 1.6s cubic-bezier(.3,.7,.2,1)}}
.js .bar:not(.in) .track i{{transform:scaleX(0)}}
.ends{{display:flex;justify-content:space-between;font-size:14px;opacity:.6;margin-top:8px}}
.crow{{grid-template-columns:1fr 1.2fr}}
.colors{{display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:20px}}
.colors figure{{margin:0;text-align:center}}
.colors .fl{{width:100%;max-width:360px;margin:0 auto}}
.colors figcaption{{font-size:20px;font-weight:700;margin-top:12px}}
.twocol{{display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:56px}}
.card{{background:{BG};border-radius:28px;padding:36px 40px}}
.card small{{font-size:15px;color:{DEEP};font-weight:700}}
.card b{{display:block;font-size:28px;margin-top:8px}}
.card p{{margin:16px 0 0;font-size:18px;opacity:.8}}
.close{{background:#F3DDE2;text-align:center;padding:120px 0 24px}}
.close .fl{{width:240px;margin:0 auto}}
.close h2{{margin-top:48px}}
.close .badge{{margin:40px auto 0}}
.close .foot{{margin-top:100px}}
@media (max-width:820px){{
 .hero .row{{grid-template-columns:1fr}}
 .hero .fl{{max-width:300px;margin:0 auto;display:block}}
 .wk{{justify-content:center}}
 .crow{{grid-template-columns:1fr}}.colors{{gap:16px}}.colors figcaption{{font-size:16px}}
 .twocol{{grid-template-columns:1fr}}
 .card{{padding:28px 24px}}.card b{{font-size:22px}}
 .bar{{padding:22px 22px}}.bar .t b{{font-size:20px}}.bar .t span{{font-size:13px}}
}}
"""


def build(k, cur):
    body = f"""
<header class="hero">
 {k.nav('weeklybump')}
 <div class="w row">
  <div data-r>
   <h1>妊娠週数を、<br>ひと月1枚の花びらで。</h1>
   <p class="lead">予定日を一度入れれば、いま何週何日か、予定日まであと何日かが<br>毎日0時に更新されます。</p>
   {k.badge(cur['store'])}
  </div>
  <div class="vis">
   <div class="wk"><b class="sf">24</b><span>週3日</span></div>
   {flower(5, 0.45, label='10枚のうち6枚目の花びら')}
   <p class="cap">10枚のうち6枚目の花びら</p>
  </div>
 </div>
</header>

<section class="sec white">
 <div class="w row">
  <div data-r>
   <h2>毎日0時に、<br>ひとりでに進む。</h2>
   <p class="lead">ウィジェットは毎日0時に更新されます。花びらは、今月の1枚が週ごとに少しずつ色づいていきます。<br>ふたご・みつごのときは人数を選び、呼び名を人数ぶん入れられます。</p>
   <div class="bar" data-in>
    <div class="t"><b>あと109日</b><span>予定日 2027年4月4日</span></div>
    <div class="track"><i></i></div>
    <div class="ends"><span>0週</span><span>40週</span></div>
   </div>
  </div>
  {k.phone('main', alt='Petalweekの画面')}
 </div>
</section>

<section class="sec">
 <div class="w row crow">
  <div data-r>
   <h2>花の色を選ぶ。</h2>
   <p class="lead">設定の「外観」で、ローズとピオニーから選べます。<br>ウィジェットも同じ色になります。</p>
  </div>
  <div class="colors">
   <figure>{flower(6, 0, ROSE, label='ローズ')}<figcaption>ローズ</figcaption></figure>
   <figure>{flower(6, 0, PEONY, label='ピオニー')}<figcaption>ピオニー</figcaption></figure>
  </div>
 </div>
</section>

<section class="sec white">
 <div class="w">
  <h2 data-r>40週を、1か所に。</h2>
  <div class="twocol">
   <div class="card" data-r><small class="sf">Pro</small><b>おなかの写真アルバム</b><p>1週に1枚、40週を1か所に。<br>スライドショーで見返せます。</p></div>
   <div class="card" data-r><small class="sf">Pro</small><b>大切な日までのカウントダウン</b><p>産休やベビーシャワーなど、大切な日まで<br>あと何日かをウィジェットに出せます。</p></div>
  </div>
 </div>
</section>

<section class="sec">
 <div class="w">
  <h2 class="h3">料金</h2>
  {k.price(['アプリの中の週数・あと何日・花びら', 'Smallウィジェット', '花の色（ローズ・ピオニー）', '期限はありません', '広告なし・アカウント不要'],
           'Petalweek Pro', '¥1,500',
           ['Medium・Large・ロック画面のウィジェット', 'おなかの写真アルバム', '大切な日のカウントダウン', '週替わりのお知らせ'],
           '買い切り。サブスクではありません。')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec white">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  {k.others('weeklybump', 'chips')}
 </div>
</section>

<section class="close">
 <div class="w">
  {flower(10, label='10枚そろった花')}
  <h2>10枚そろうと、40週。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("weeklybump", cur, body, CSS, theme=BG)
