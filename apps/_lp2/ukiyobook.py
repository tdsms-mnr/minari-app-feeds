"""Ukiyobook — 浮世絵を壁紙に。飾った絵は、自分の画帖へ。Figma 44:3531
画帖の見開き。空き枠に絵が1枚ずつ貼られていき、締めでは見開きに朱の印。"""

# explore 画面の絵（幅600×高さ1304の画面での位置）
PICS = [(25, 276), (311, 276), (25, 553), (311, 556), (25, 832), (311, 832)]
PW, PH = 264, 217

CSS = """
:root{--bg:#EFE7D8;--ink:#26303F;--hero:#45597A;--cream:#F7F2E8;--p-free:#F7F2E8;--p-free-ink:#26303F;--p-pro:#45597A;--p-pro-ink:#F3EDE2}
.hero{background:var(--hero);color:#F3EDE2;padding-bottom:64px}
.hero .row{min-height:826px}
.hero h1{font-size:clamp(34px,4.7vw,68px)}
.hero .badge img{outline:1px solid #6F809D;border-radius:9px}
.edo{text-align:center;padding:150px 24px 110px;font-size:clamp(18px,1.8vw,26px);line-height:1.9}
.albumsec{text-align:center;padding:40px 0 150px}
.albumsec .lead{margin:28px auto 0;max-width:none}
.spread{display:grid;grid-template-columns:1fr 2px 1fr;background:var(--cream);border-radius:4px;box-shadow:0 30px 70px -30px rgba(38,48,63,.4);
 max-width:1160px;margin:80px auto 0;aspect-ratio:2/1;align-items:center}
.spread .gutter{height:100%;background:#D9CFBD}
.leaf{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(8px,1.7vw,24px) clamp(8px,1.6vw,23px);padding:0 9%}
.slot{aspect-ratio:139/114;border-radius:2px;background:rgba(255,255,255,.35);outline:1px solid rgba(154,143,124,.6);outline-offset:-1px}
.slot .crop{width:100%;height:100%;border-radius:2px}
.js .spread .slot .crop{opacity:0;transform:scale(1.08);transition:opacity .7s ease,transform .7s cubic-bezier(.3,.7,.2,1)}
.js .spread.in .slot .crop{opacity:1;transform:none}
.seal{position:absolute;width:5%;aspect-ratio:1;background:#B4513F;opacity:.9;border-radius:4px;left:40.4%;top:86%}
.js .seal{transform:scale(1.8);opacity:0;transition:transform .5s cubic-bezier(.3,1.5,.5,1) 1.6s,opacity .3s 1.6s}
.js .in .seal{transform:none;opacity:.9}
.sec .row{min-height:782px}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:32px 0 0;padding:0;list-style:none}
.tags li{background:rgba(255,255,255,.6);border:1px solid #C9BFAD;border-radius:4px;padding:6px 18px;font-weight:700;font-size:19px}
.price-sec .pcard{border-radius:6px}
.price-sec .pcard.free{border:1px solid #DCD2C0}
.closing{background:var(--hero);color:#F3EDE2;text-align:center;padding:110px 0 40px}
.closing .spread{max-width:700px;margin:0 auto;position:relative}
.closing h2{margin-top:100px;font-size:clamp(26px,3.1vw,44px)}
.closing .badge{margin:44px auto 0}
.closing .badge img{outline:1px solid #6F809D;border-radius:9px}
.closing .foot{margin-top:120px}
@media (max-width:820px){
 .hero .row,.sec .row{min-height:0}
 .edo{padding:90px 20px 60px}
 .albumsec{padding-bottom:90px}
 .spread{margin-top:48px}
 .leaf{padding:0 6%}
 .tags li{font-size:16px;padding:4px 14px}
}
"""


def spread(k, filled, seal=False, cls=""):
    """見開き：左右3×2の枠。filled＝埋まっている枠の数（左上から）。"""
    slots = []
    for i in range(12):
        if i < filled:
            sx, sy = PICS[i]
            slots.append('<div class="slot">%s</div>' % k.crop("explore", sx, sy, PW, PH, r="2px",
                                                               style="transition-delay:%.2fs" % (0.25 * i)))
        else:
            slots.append('<div class="slot"></div>')
    left, right = "".join(slots[:6]), "".join(slots[6:])
    s = '<div class="seal" aria-hidden="true"></div>' if seal else ""
    return ('<div class="spread %s" data-in role="img" aria-label="画帖の見開き"><div class="leaf">%s</div><div class="gutter"></div>'
            '<div class="leaf">%s</div>%s</div>' % (cls, left, right, s))


def build(k, cur):
    tags = "".join("<li>%s</li>" % t for t in ["波", "妖怪", "猫", "富士", "雨", "雪", "花", "鳥"])
    body = f"""
<header class="hero">
 {k.nav('ukiyobook')}
 <div class="w row">
  <div data-r>
   <h1>浮世絵を壁紙に。<br>飾った絵は、<br>自分の画帖へ。</h1>
   <p class="lead">神奈川沖浪裏から広重の雨まで、浮世絵447点。<br>壁紙に飾った絵が、一枚ずつ自分の画帖に貼られていきます。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('decorate', alt='浮世絵をロック画面に飾る画面')}
 </div>
</header>

<p class="edo" data-r>江戸の人は、買った錦絵を帖に貼り込んで残していました。<br>Ukiyobookも同じです。</p>

<section class="albumsec">
 <div class="w">
  <h2>空き枠を埋めていく。<br>最後の一枚で、朱の印。</h2>
  <p class="lead">ロック画面やホーム画面に飾った絵が、シリーズの空き枠を一枚ずつ埋めていきます。<br>富嶽三十六景・名所江戸百景・東海道五拾三次・諸国瀧廻りを全図。最後の一枚を貼ると、見開きに朱の印が押されます。</p>
  {spread(k, 4)}
 </div>
</section>

<section class="sec">
 <div class="w row rev">
  <div data-r><h2>何が描かれているかが、<br>分かる。</h2><p class="lead">どの絵にも、題（日本語と英語）・絵師・年・描かれているものの短い解説が付いています。</p></div>
  {k.phone('work')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w row">
  <div data-r><h2>モチーフで探す。</h2><p class="lead">波・妖怪・猫・富士・雨・雪・花・鳥。</p><ul class="tags">{tags}</ul></div>
  {k.phone('explore')}
 </div>
</section>

<section class="sec price-sec" style="padding-top:0">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['447点すべてを見る・解説を読む', '壁紙の保存は何枚でも', '富嶽三十六景の画帖', '広告なし・アカウント不要'],
           'Ukiyobook Pro', '¥1,300',
           ['すべてのシリーズの画帖', '縦いっぱいの壁紙と余白の色', '好きな絵だけを集める自分の画帖', 'ホーム画面に画帖を（MediumとLargeのウィジェット）'],
           '買い切り・サブスクなし。')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">
  <h2 class="h3" style="font-size:24px">ほかのアプリ</h2>
  {k.others('ukiyobook', 'grid')}
 </div>
</section>

<section class="closing">
 <div class="w">
  {spread(k, 6, seal=True)}
  <h2>飾った絵は、自分の画帖へ。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("ukiyobook", cur, body, CSS, theme="#45597A")
