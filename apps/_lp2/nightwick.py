"""Nightwick — 手元の棚から、今夜の1本を。Figma 44:2
暗い地の中で、灯した光のまわりだけが温かい。節の区切りごとに小さな灯がともる（炎がゆらぐ）。"""

CSS = """
:root{--bg:#2B2427;--ink:#F2E6D6;--p-free:#372E31;--p-free-ink:#F2E6D6;--p-pro:#D9B98C;--p-pro-ink:#2B2427;--rule:rgba(242,230,214,.16)}
body{background:#2B2427}
.glow{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(227,166,92,.34),rgba(227,166,92,0));pointer-events:none;z-index:0}
.sec>.w,.hero>.w{z-index:1}
.flame{position:absolute;left:50%;top:44px;width:80px;height:90px;transform:translateX(-50%);pointer-events:none}
.flame::before{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(closest-side,rgba(227,166,92,.45),rgba(227,166,92,0))}
.flame i{position:absolute;left:34px;top:30px;width:12px;height:20px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#F6D7A0;
 box-shadow:0 0 14px 3px rgba(246,215,160,.55);transform-origin:50% 90%;animation:flick 2.6s ease-in-out infinite}
@keyframes flick{0%,100%{transform:scale(1,1) rotate(-1deg)}30%{transform:scale(.94,1.06) rotate(1.5deg)}55%{transform:scale(1.04,.95) rotate(-1deg)}80%{transform:scale(.97,1.04) rotate(.8deg)}}
.js .flame{opacity:0;transition:opacity 1.6s ease}
.js .flame.in{opacity:1}
.hero{position:relative;overflow:hidden;padding-bottom:70px}
.hero .row{min-height:820px}
.hero h1{font-size:clamp(36px,5vw,72px)}
.hero .badge img{outline:1px solid #6A5C55;border-radius:9px}
.sec{overflow:hidden}
.sec .row{min-height:826px}
.sec h2{font-size:clamp(30px,3.6vw,52px)}
.sec.url h2{font-size:clamp(26px,3.2vw,46px)}
.price-sec{padding-top:170px}
.xsec h2{font-size:24px}
.closing{position:relative;overflow:hidden;text-align:center;padding:120px 0 40px}
.closing .big{position:relative;width:600px;height:600px;margin:-60px auto -260px;max-width:100%}
.closing .big .glow{inset:0}
.closing .big .flame{top:190px;width:120px;height:130px}
.closing .big .flame::before{display:none}
.closing .big .flame i{left:51px;top:40px;width:18px;height:30px}
.closing h2{position:relative;font-size:clamp(28px,3.4vw,48px)}
.closing .badge{position:relative;margin:56px auto 0}
.closing .badge img{outline:1px solid #6A5C55;border-radius:9px}
.closing .foot{margin-top:150px}
@media (prefers-reduced-motion:reduce){.flame i{animation:none}}
@media (max-width:820px){
 .hero .row,.sec .row{min-height:0}
 .sec{padding-top:150px}
 .closing .big{width:100%;height:420px;margin:-40px auto -180px}
 .closing .big .flame{top:120px}
}
"""


def flame():
    return '<div class="flame" data-in aria-hidden="true"><i></i></div>'


def glow(style):
    return '<div class="glow" aria-hidden="true" style="%s"></div>' % style


def build(k, cur):
    sections = [
        ("lit", "灯す。", "初めての夜は、大きさから「この時刻まで灯す」の目安が出ます。表面まで溶かすための目安です。火を消すときは「また今度灯す」か「使い切った」を選びます。",
         True, "", "左"),
        ("add", "お店のURLを貼るだけ。\n写真・名前・香りが入ります。", "お店のページのURLを貼ると、写真・名前・香り・容量が入ります。自分で撮って入れることもできます。",
         False, "url", "右"),
        ("albumpage", "使い切った1本は、\nアルバムへ。", "使い切った1本は、灯した夜と時間と一緒にアルバムへ移ります。アルバムは無料で、いつでも見られます。",
         True, "", "左"),
    ]
    secs = ""
    for name, h, p, rev, cls, side in sections:
        g = glow("left:1%;top:180px;width:50%;height:760px") if side == "左" else glow("right:1%;top:180px;width:50%;height:760px")
        secs += f"""
<section class="sec {cls}">
 {flame()}{g}
 <div class="w row{' rev' if rev else ''}">
  <div data-r><h2>{k.br(h)}</h2><p class="lead">{k.e(p)}</p></div>
  {k.phone(name)}
 </div>
</section>"""
    body = f"""
<header class="hero">
 {glow("left:53%;top:140px;width:44%;height:760px")}
 {k.nav('nightwick')}
 <div class="w row">
  <div data-r>
   <h1>手元の棚から、<br>今夜の1本を。</h1>
   <p class="lead">持っているキャンドルを、1つの棚に。<br>押した1本が、今夜の1本になります。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('home', alt='Nightwickの今夜の1本の画面')}
 </div>
</header>
{secs}

<section class="sec price-sec">
 {flame()}
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['手元のキャンドル3本まで', '灯す・初めての夜の目安', 'アルバム', '香りの傾向', '広告なし・アカウント不要'],
           'Nightwick Pro', '¥1,300',
           ['キャンドルを何本でも', '灯している間のロック画面', '今夜の1本を出すホーム画面のウィジェット', '機種を変えても残るiCloud', '次に試す香りの系統'],
           '買い切り・サブスクなし。')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec xsec" style="padding-top:40px">
 <div class="w">
  <h2 class="h3">ほかのアプリ</h2>
  {k.others('nightwick', 'grid')}
 </div>
</section>

<section class="closing">
 <div class="big">{glow("")}<div class="flame" data-in aria-hidden="true"><i></i></div></div>
 <div class="w">
  <h2>持っているキャンドルを、<br>1つの棚に。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("nightwick", cur, body, CSS, theme="#2B2427")
