"""Mantel — 写真が炉棚の線の上に立つ。ウィジェットの中で写真が入れ替わる。Figma 44:171"""

DOG = ("home_photo", 42, 137, 242, 240)
FRIENDS = ("main", 31, 451, 172, 147)
LAKE = ("main", 397, 292, 172, 147)
DOG2 = ("main", 214, 292, 172, 147)

CSS = """
:root{--bg:#F3F0EA;--ink:#22302F;--t:#2E6E70;--mint:#E6EEEC;--p-free:#fff;--p-pro:#2E6E70}
.teal{background:var(--t);color:#fff}
.hero h1{text-align:center;margin-top:70px;font-size:clamp(34px,5vw,72px)}
.hero .lead{text-align:center;margin:26px auto 0;opacity:.85}
.hero .badge{display:table;margin:34px auto 0}
.mantel{display:flex;justify-content:center;align-items:flex-end;gap:40px;margin:90px auto 0;max-width:1200px;padding:0 24px;
 border-bottom:2px solid rgba(255,255,255,.55)}
.mantel .crop,.frame .crop{box-shadow:0 20px 40px -16px rgba(0,0,0,.35)}
.mantel .s{width:270px;border-radius:30px}
.mantel .b{width:330px;border-radius:36px}
.js .mantel .crop{transform:translateY(30px);opacity:0;transition:transform .9s cubic-bezier(.3,1.1,.4,1),opacity .6s}
.js .mantel.in .crop{transform:none;opacity:1}
.mantel .crop:nth-child(2){transition-delay:.15s}.mantel .crop:nth-child(3){transition-delay:.3s}
.hero{padding-bottom:100px}
.cream{background:var(--bg)}.mint{background:var(--mint)}
.ledge{position:relative}
.ledge::after{content:"";position:absolute;right:-60px;left:-100px;bottom:-30px;height:2px;background:rgba(46,110,112,.35)}
.ints{display:flex;flex-wrap:wrap;gap:12px;margin-top:40px}
.ints button{height:50px;padding:0 26px;border-radius:25px;background:#fff;border:1px solid #C9D6D3;color:var(--ink);font:inherit;font-weight:700;font-size:18px;cursor:pointer}
.ints button.on{background:var(--t);border-color:var(--t);color:#fff}
.rot{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:60px;padding-bottom:40px;border-bottom:2px solid rgba(46,110,112,.3)}
.rot figure{margin:0}
.rot .crop{border-radius:40px;box-shadow:0 20px 40px -16px rgba(0,0,0,.25)}
.rot figcaption{text-align:center;font-size:16px;opacity:.6;margin-top:14px}
.frame{position:relative;max-width:330px;margin:0 auto}
.frame .crop{border-radius:36px;position:absolute;inset:0;transition:opacity 1.2s ease}
.frame .crop:first-child{position:relative}
.frame .crop:not(.on){opacity:0}
.sets{display:flex;flex-wrap:wrap;gap:12px;margin-top:40px}
.sets span{height:48px;padding:0 24px;border-radius:24px;background:var(--mint);color:var(--t);font-weight:700;font-size:18px;display:flex;align-items:center}
.pricesec{background:var(--bg)}
.pricesec .pcard.free{border:1px solid #E2DDD3}
.close{background:var(--t);color:#fff;text-align:center;padding:120px 0 24px}
.close .ledge2{display:flex;justify-content:center;border-bottom:2px solid rgba(255,255,255,.55);max-width:600px;margin:0 auto}
.close h2{margin-top:48px;font-size:clamp(28px,3.1vw,44px)}
.close .badge{margin:36px auto 0}
.close .foot{margin-top:100px}
@media (max-width:820px){
 .mantel{gap:12px;padding:0 12px}
 .mantel .s{width:28%}.mantel .b{width:36%;border-radius:20px}.mantel .s{border-radius:16px}
 .rot{grid-template-columns:1fr 1fr 1fr;gap:10px}.rot .crop{border-radius:16px}.rot figcaption{font-size:12px}
 .ledge::after{display:none}
 .close .frame{max-width:240px}
 .ints button{height:44px;padding:0 18px;font-size:16px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 document.querySelectorAll('.ints button').forEach(b=>b.addEventListener('click',()=>{
  document.querySelectorAll('.ints button').forEach(x=>x.classList.toggle('on',x===b));}));
 if(!document.documentElement.classList.contains('js')||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 // 締めの写真立て：ウィジェットと同じように写真が入れ替わる
 const f=document.querySelectorAll('.frame .crop');let i=0;
 setInterval(()=>{f[i].classList.remove('on');i=(i+1)%f.length;f[i].classList.add('on');},3200);
});
"""


def c(k, spec, cls="", r=None):
    return k.crop(spec[0], *spec[1:], cls=cls, r=r)


def build(k, cur):
    body = f"""
<header class="teal hero">
 {k.nav('mantel')}
 <div class="w">
  <h1>自分の写真を、<br>ホーム画面に。</h1>
  <p class="lead">何枚か選ぶだけで、ウィジェットの中で写真が入れ替わります。</p>
  {k.badge(cur['store'])}
 </div>
 <div class="mantel" data-in>{c(k, FRIENDS, 's')}{c(k, DOG, 'b')}{c(k, LAKE, 's')}</div>
</header>

<section class="sec cream">
 <div class="w row">
  <div data-r>
   <h2>犬、友だち、去年の夏も、<br>いつも見ている場所に。</h2>
   <p class="lead">選んだ写真だけが、ホーム画面のウィジェットに入れ替わりで出ます。</p>
  </div>
  <div class="ledge">{k.phone('home_photo', alt='Mantelの写真ウィジェットがあるホーム画面')}</div>
 </div>
</section>

<section class="sec mint">
 <div class="w">
  <h2 data-r>切り替えの間隔と、<br>シャッフル。</h2>
  <p class="lead" data-r>Proでは、写真が替わる間隔を15分・1時間・6時間・1日から選べます。<br>シャッフルにすると、並び順ではなくランダムに。無料は1時間ごとです。</p>
  <div class="ints"><button>15分</button><button class="on">1時間</button><button>6時間</button><button>1日</button></div>
  <div class="rot">
   <figure data-r>{c(k, DOG2)}<figcaption class="sf">9:00</figcaption></figure>
   <figure data-r style="transition-delay:.15s">{c(k, LAKE)}<figcaption class="sf">10:00</figcaption></figure>
   <figure data-r style="transition-delay:.3s">{c(k, FRIENDS)}<figcaption class="sf">11:00</figcaption></figure>
  </div>
 </div>
</section>

<section class="sec cream">
 <div class="w row rev">
  <div data-r>
   <h2 style="font-size:clamp(26px,3.2vw,46px)">家族・旅・ペット、<br>ウィジェットごとに1セット。</h2>
   <p class="lead">Proはセットも1セットの枚数も無制限。無料は1セット・12枚まで。<br>上限に達しても、すでに入れたものは消えません。止まるのは追加だけです。</p>
   <div class="sets"><span>夏の海</span><span>旅</span><span>友だち</span></div>
  </div>
  {k.phone('main_sets', alt='Mantelのセットの画面')}
 </div>
</section>

<section class="sec pricesec">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['選んだ写真をウィジェットに', '1セット・12枚まで', '1時間ごとに入れ替わる', '広告なし・アカウント不要'],
           'Mantel Pro', '¥1,300',
           ['Medium・Large（iPadでは特大も）を何枚でも', 'セット無制限・1セットの枚数も無制限', '切り替えの間隔：15分・1時間・6時間・1日',
            'シャッフル', '時間でセットを切り替える', '写真に一言を重ねる', 'iCloudで同期'],
           '買い切り・サブスクではありません。')}
 </div>
</section>

<section class="sec pricesec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec mint">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  {k.others('mantel', 'grid')}
 </div>
</section>

<section class="close">
 <div class="w">
  <div class="ledge2"><div class="frame" style="width:330px">{c(k, DOG2, 'on')}{c(k, LAKE)}{c(k, FRIENDS)}</div></div>
  <h2>いつも見ている場所に。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("mantel", cur, body, CSS, JS, theme="#2E6E70")
