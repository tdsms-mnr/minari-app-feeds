"""Awayglass — 閉じている間だけ、砂が落ちる。Figma 45:3031
節の下に砂の層が1本ずつ増え、ページの一番下には12層の砂がたまる（層はスクロールで上から落ちて積もる）。"""

SAND = ["#D8C3A0", "#CDB38D", "#E2CFAF", "#C4A882", "#D3BB95", "#BFA27C", "#DCC7A4", "#D8C3A0", "#CDB38D", "#E2CFAF", "#C4A882", "#D3BB95"]

CSS = """
:root{--bg:#46403B;--ink:#F2EAE0;--p-free:#524A44;--p-free-ink:#F2EAE0;--p-pro:#D8C3A0;--p-pro-ink:#3A3430}
.strata{display:flex;flex-direction:column-reverse;position:absolute;left:0;right:0;bottom:0}
.strata i{display:block;height:20px}
.js .strata i{transform:translateY(-120px);opacity:0;transition:transform .9s cubic-bezier(.5,0,.3,1),opacity .4s}
.js .strata.in i{transform:none;opacity:1}
.sand{position:relative;padding-bottom:var(--sb)}
.hero .row{min-height:826px}
.hero h1{font-size:clamp(34px,4.7vw,68px)}
.hero .badge img{outline:1px solid #6E655E;border-radius:9px}
.duo{text-align:center;padding:150px 24px}
.duo h2{font-size:clamp(24px,2.5vw,36px)}
.duo .lead{margin:24px auto 0;max-width:none}
.sec .row{min-height:782px}
.price-sec{padding-top:80px}
.closing{text-align:center;padding:150px 0 0}
.closing .badge{margin:44px auto 0}
.closing .foot{margin-top:80px;padding-bottom:40px}
@media (prefers-reduced-motion:reduce){.js .strata i{transform:none;opacity:1}}
@media (max-width:820px){
 .hero .row,.sec .row{min-height:0}
 .duo{padding:90px 20px}
 .strata i{height:14px}
}
"""


def strata(n):
    """n 層の砂（下から1層目）。新しい層ほど遅れて落ちる。"""
    layers = "".join('<i style="background:%s;transition-delay:%.2fs"></i>' % (SAND[i], 0.12 * i) for i in range(n))
    return '<div class="strata" data-in aria-hidden="true">%s</div>' % layers


def sec(n, inner, cls=""):
    return '<section class="sand %s" style="--sb:%dpx">%s%s</section>' % (cls, 20 * n, inner, strata(n))


def build(k, cur):
    hero = f"""
 {k.nav('awayglass')}
 <div class="w row">
  <div data-r>
   <h1>閉じている間だけ、<br>砂が落ちる。</h1>
   <p class="lead">スマホを閉じている間だけ砂が落ちる砂時計です。<br>閉じていた時間が、スマホから離れていた時間になります。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('run', alt='Awayglassの砂時計の画面')}
 </div>"""
    duo = """<div class="duo" data-r><h2>iPhone Duoのために作りました。</h2>
 <p class="lead">閉じる・開くが、そのまま操作です。<br>ほかのiPhoneでは、伏せて置くと始まり、起こすと止まります。</p></div>"""
    f1 = f"""<div class="sec"><div class="w row rev">
  <div data-r><h2>1日にひとつの<br>砂時計。</h2><p class="lead">1日の目標は砂時計の大きさです。無料では3時間、Proなら1〜12時間で選べます。長く離れるほど砂が移り、いっぱいになります。動いている間は、ロック画面に今日の時間と砂のたまり具合が出ます。</p></div>
  {k.phone('today')}</div></div>"""
    f2 = f"""<div class="sec"><div class="w row">
  <div data-r><h2>1日が、<br>ひと層の砂に。</h2><p class="lead">1日がひと層の砂になって、今月の瓶に積もります。下に日ごとの一覧があります。履歴はCSVで書き出せます。</p></div>
  {k.phone('hist')}</div></div>"""
    price = f"""<div class="sec price-sec"><div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['砂時計と今日の時間', '履歴とCSVの書き出し', '3時間の砂時計', 'ロック画面のタイマー（最初の1回）', '広告なし・アカウント不要'],
           'Awayglass Pro', '¥1,000', ['ロック画面のタイマーを毎回', '砂時計の大きさを1〜12時間で'], '買い切り・サブスクなし。')}
 </div></div>"""
    closing = f"""<div class="closing"><div class="w">
  <h2>始める・止めるの<br>ボタンはありません。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div></div>"""
    body = (('<header class="sand" style="--sb:20px">%s%s</header>' % (hero, strata(1)))
            + sec(2, duo) + sec(3, f1) + sec(5, f2) + sec(6, price)
            + f"""
<section class="sec" style="padding-top:100px;padding-bottom:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>
<section class="sec" style="padding-top:100px">
 <div class="w">
  <h2 class="h3" style="font-size:24px">ほかのアプリ</h2>
  {k.others('awayglass', 'grid')}
 </div>
</section>"""
            + sec(12, closing))
    return k.page("awayglass", cur, body, CSS, theme="#46403B")
