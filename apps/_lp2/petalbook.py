"""Petalbook — 閉じると、花が本にはさまる。Figma 45:2
押し花の台紙。実画面の標本の切り抜きに和紙テープを貼り、ラベル欄を付ける。3日・7日・14日は台紙のカード。
（ラベルの中身＝バラ・母・2026年12月1日・7日 は見本の文字）"""

CSS = """
:root{--bg:#F2EFE8;--ink:#36332E;--mount:#FBF9F4;--tape:rgba(217,201,176,.75);--p-free:#FBF9F4;--p-free-ink:#36332E;--p-pro:#5E5560;--p-pro-ink:#fff;--chip:#FBF9F4}
.hero .row{grid-template-columns:1fr minmax(300px,500px);min-height:760px;gap:60px}
.hero h1{font-size:clamp(32px,4.4vw,64px)}
.mount{position:relative;background:var(--mount);border-radius:4px;aspect-ratio:500/650;transform:rotate(2deg);box-shadow:0 26px 60px -26px rgba(54,51,46,.4)}
.mount .crop{position:absolute;left:7%;top:5.4%;width:86%;border-radius:0}
.js .mount .crop{filter:saturate(1.35) brightness(1.04);transition:filter 3.5s ease .6s}
.js .mount.in .crop{filter:none}
.tape{position:absolute;background:var(--tape);height:5.4%}
.mount .t1{left:20%;top:46%;width:24%;transform:rotate(18deg)}
.mount .t2{left:60%;top:55%;width:22%;transform:rotate(-14deg)}
.mlabel{position:absolute;right:6%;bottom:4.5%;width:52%;background:#fff;border:1px solid #BDB4A6;border-radius:2px;padding:6px 13px 8px}
.mlabel div{display:grid;grid-template-columns:74px 1fr;align-items:baseline;border-bottom:1px solid rgba(54,51,46,.15);padding:4px 0}
.mlabel small{font-size:12px;opacity:.6}
.mlabel b{font-size:15px}
.duo{background:#E8E3D9;text-align:center;padding:130px 24px}
.duo h2{font-size:clamp(24px,2.5vw,36px)}
.duo .lead{margin:24px auto 0;max-width:none}
.days{text-align:center;padding:120px 0}
.cards{display:flex;justify-content:center;gap:50px;margin-top:60px}
.dcard{position:relative;width:280px;height:300px;background:var(--mount);border-radius:4px;box-shadow:0 20px 40px -22px rgba(54,51,46,.4);display:flex;flex-direction:column;align-items:center;justify-content:center}
.dcard .tape{width:80px;height:26px;left:100px;top:-10px;transform:rotate(-6deg)}
.dcard:nth-child(2) .tape{transform:rotate(6deg)}
.dcard b{font-size:130px;line-height:1;color:#9C7A86;font-weight:600;letter-spacing:-.03em}
.dcard span{font-size:26px;opacity:.7;margin-top:14px}
.days .lead{margin:60px auto 0;max-width:none}
.sec .row{min-height:782px}
.price-sec .pcard{border-radius:6px}
.price-sec .pcard.free{border:1px solid #E1DACE}
.closing{background:#E8E3D9;text-align:center;padding:150px 0 40px}
.closing .badge{margin:44px auto 0}
.closing .foot{margin-top:110px}
@media (max-width:820px){
 .hero .row{grid-template-columns:1fr;min-height:0}
 .mount{width:min(86vw,420px);justify-self:center}
 .mlabel{padding:4px 9px 6px}.mlabel div{grid-template-columns:58px 1fr;padding:2px 0}.mlabel small{font-size:10px}.mlabel b{font-size:12px}
 .duo{padding:80px 20px}
 .days{padding:80px 0}
 .cards{gap:12px;margin-top:40px}
 .dcard{height:150px}
 .dcard b{font-size:60px}.dcard span{font-size:16px;margin-top:6px}
 .dcard .tape{width:44px;height:16px;left:calc(50% - 22px);top:-6px}
 .sec .row{min-height:0}
}
"""


def build(k, cur):
    label = "".join("<div><small>%s</small><b>%s</b></div>" % (a, b)
                    for a, b in [("名前", "バラ"), ("くれた人", "母"), ("摘んだ日", "2026年12月1日"), ("押した期間", "7日")])
    cards = "".join('<div class="dcard" data-r style="transition-delay:%.2fs"><i class="tape"></i><b class="sf">%s</b><span>日</span></div>'
                    % (i * 0.2, n) for i, n in enumerate(["3", "7", "14"]))
    body = f"""
<header class="hero">
 {k.nav('petalbook')}
 <div class="w row">
  <div data-r>
   <h1>閉じると、<br>花が本にはさまる。</h1>
   <p class="lead">もらった花を撮って閉じると、本のページにはさまります。<br>何日かして開くと、台紙に貼られた標本になっています。</p>
   {k.badge(cur['store'])}
  </div>
  <div class="mount" data-in role="img" aria-label="台紙に貼られた花の標本とラベル">
   {k.crop('detail', 99.5, 149.8, 400, 370, r='0')}
   <i class="tape t1"></i><i class="tape t2"></i>
   <div class="mlabel">{label}</div>
  </div>
 </div>
</header>

<section class="duo" data-r>
 <h2>iPhone Duoのために作りました。</h2>
 <p class="lead">スマホがそのまま本になります。ほかのiPhoneでは、閉じる代わりにPressをタップします。</p>
</section>

<section class="days">
 <div class="w">
  <h2>押すのに数日。</h2>
  <div class="cards">{cards}</div>
  <p class="lead">暦で数えるので、その間もスマホはふつうに使えます。日数がたつと、色が落ち着き、<br>和紙テープで留められ、ラベルのついた標本が台紙にできています。</p>
 </div>
</section>

<section class="sec" style="padding-top:20px">
 <div class="w row rev">
  <div data-r><h2>ラベルは、<br>自分で書く。</h2><p class="lead">名前と、くれた人を自分で書きます。場所は写真の位置情報から入ります（入っていれば）。摘んだ日と押した期間も残ります。標本は画像で保存できます。</p></div>
  {k.phone('detail')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w row">
  <div data-r><h2>標本は、<br>今年の標本箱へ。</h2><p class="lead">できた標本は、今年の標本箱に入ります。</p></div>
  {k.phone('box')}
 </div>
</section>

<section class="sec price-sec" style="padding-top:0">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['花は3輪まで（Exampleの標本は数えません）', '名前・くれた人・場所のラベル', '標本を画像で保存', '広告なし・アカウント不要'],
           'Petalbook Pro', '¥1,000', ['花の数の上限なし'], '買い切り・サブスクなし。')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">
  <h2 class="h3" style="font-size:24px">ほかのアプリ</h2>
  {k.others('petalbook', 'chips')}
 </div>
</section>

<section class="closing">
 <div class="w">
  <h2>撮って、閉じて、<br>待つだけ。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("petalbook", cur, body, CSS, theme="#F2EFE8")
