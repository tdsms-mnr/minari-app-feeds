"""Datto — 節ごとに「あと127→89→46→18日」と減っていき、最後は「今日」。各節の地はアプリのカードの色。Figma 43:2"""

CSS = """
:root{--bg:#FAF7F3;--ink:#2F2925;--p-free:#fff;--p-pro:#3A322D}
.ev{position:relative;padding:130px 0 110px}
.ev .row{align-items:center}
.ev .cap{font-size:18px;opacity:.75;margin:0}
.big{display:flex;align-items:baseline;gap:14px;margin:4px 0 30px}
.big small{font-size:26px;opacity:.7}
.big b{font-size:clamp(120px,15vw,220px);line-height:.95;font-weight:600;letter-spacing:-.05em;font-variant-numeric:tabular-nums}
.ev h1,.ev h2{color:var(--hd)}
.ev h1{font-size:clamp(32px,4.4vw,64px)}
.chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:40px}
.chips span{height:48px;padding:0 26px;border-radius:24px;background:rgba(255,255,255,.7);font-weight:700;font-size:18px;display:flex;align-items:center;color:var(--c)}
.prob{font-size:15px;opacity:.8;margin-top:14px;color:var(--c)}
.pal{display:grid;grid-template-columns:repeat(6,56px);gap:16px;margin-top:44px}
.pal i{width:56px;height:56px;border-radius:50%;box-shadow:inset 0 0 0 1px rgba(0,0,0,.08);transition:transform .5s cubic-bezier(.3,1.5,.5,1)}
.js .pal:not(.in) i{transform:scale(0)}
.wid{border-radius:40px;width:100%;max-width:460px;box-shadow:0 24px 60px -20px rgba(0,0,0,.28)}
.r2{grid-template-columns:1fr minmax(260px,460px)}
.pricesec{background:var(--bg)}
.pricesec .pcard.free{border:1px solid #E6DED6}
.xsec{background:var(--bg)}
.close{background:#B0735C;color:#fff;text-align:center;padding:120px 0 24px}
.close .cap{font-size:22px;opacity:.8}
.close .today{font-size:clamp(110px,14vw,200px);font-weight:700;line-height:1.15;letter-spacing:.02em}
.close h2{font-size:clamp(28px,3.4vw,48px);margin-top:40px}
.close .badge{margin:40px auto 0}
.close .foot{margin-top:100px}
@media (max-width:820px){
 .ev{padding:80px 0}
 .big small{font-size:18px}
 .pal{grid-template-columns:repeat(6,1fr);gap:10px}.pal i{width:100%;height:auto;aspect-ratio:1}
 .r2{grid-template-columns:1fr}.wid{justify-self:center;max-width:320px;border-radius:28px}
 .chips span{height:42px;padding:0 18px;font-size:16px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 if(!document.documentElement.classList.contains('js')||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 // 数字が前の節の日数から数え下がる
 const io=new IntersectionObserver(es=>{for(const x of es){if(!x.isIntersecting)continue;io.unobserve(x.target);
  const b=x.target,to=+b.dataset.to,from=+b.dataset.from,t0=performance.now(),d=1100;
  const f=t=>{const p=Math.min(1,(t-t0)/d),e=1-Math.pow(1-p,3);b.textContent=Math.round(from+(to-from)*e);if(p<1)requestAnimationFrame(f);};
  requestAnimationFrame(f);}},{threshold:.6});
 document.querySelectorAll('.big b[data-from]').forEach(b=>{b.textContent=b.dataset.from;io.observe(b);});
});
"""


def big(n, frm):
    return ('<div class="big"><small>あと</small><b class="sf" data-to="%d" data-from="%d">%d</b><small>日</small></div>' % (n, frm, n))


def build(k, cur):
    pal = ["#ECE6E0", "#E3E1D6", "#EFE5E1", "#E0DBD6", "#DCC9BC", "#CDBB9F", "#BAC2A8", "#AAB8BA", "#BBB1C6", "#D6B5B2", "#8F8379", "#55504C"]
    pl = "".join('<i style="background:%s;transition-delay:%.2fs"></i>' % (c, i * .04) for i, c in enumerate(pal))
    body = f"""
<header class="ev" style="background:#E9E4DF;color:#6E5F55;--hd:#2F2925;padding-top:0">
 {k.nav('datto')}
 <div class="w row" style="margin-top:40px">
  <div>
   <p class="cap">引っ越し　2027/4/22(木)</p>
   {big(127, 127)}
   <h1 data-r>開かなくても、<br>あと何日か分かる。</h1>
   <p class="lead" data-r style="color:#2F2925">残り日数は、ホーム画面に。節目のお知らせは、音を鳴らしません。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('home', alt='Dattoのウィジェットがあるホーム画面')}
 </div>
</header>

<section class="ev" style="background:#EFE5E1;color:#7A5A5E;--hd:#3A2C2E;--c:#7A5A5E">
 <div class="w row">
  <div>
   <p class="cap">記念日　2027/3/15(月)</p>
   {big(89, 127)}
   <h2 data-r>繰り返しも、<br>節目のお知らせも。</h2>
   <p class="lead" data-r style="color:#3A2C2E">繰り返しは毎年・毎月、次の年へひとりでに。<br>節目のお知らせは100日前・前日・当日など。音は鳴りません。</p>
   <div class="chips"><span>100日前</span><span>前日</span><span>当日</span></div>
   <p class="prob sf">Pro</p>
  </div>
  {k.phone('remind', alt='節目のお知らせの設定')}
 </div>
</section>

<section class="ev" style="background:#E4E2D7;color:#66683F;--hd:#2F3021">
 <div class="w row r2">
  <div>
   <p class="cap">期末試験　2027/1/31(日)</p>
   {big(46, 89)}
   <h2 data-r>色を選んで、<br>その日を登録。</h2>
   <p class="lead" data-r style="color:#2F3021">洗練された12色のパレット＋自由なカスタムカラー。<br>文字色は背景に合わせて自動で読みやすく。</p>
   <div class="pal" data-in>{pl}</div>
  </div>
  <img class="wid" src="../img/lp2/widget.jpg" alt="Dattoのウィジェット" loading="lazy">
 </div>
</section>

<section class="ev" style="background:#ECE7E2;color:#6E6258;--hd:#2F2925">
 <div class="w row">
  <div>
   <p class="cap">リスボン旅行　2027/1/3(日)</p>
   {big(18, 46)}
   <h2 data-r>試験も、<br>記念日も、旅行も。</h2>
   <p class="lead" data-r style="color:#2F2925">ウィジェット1枚と、イベント3件までは、<br>無料のままずっと使えます。</p>
  </div>
  {k.phone('list', alt='Dattoのイベントの一覧')}
 </div>
</section>

<section class="sec pricesec">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['イベント3件まで', 'スモールウィジェットに1件', '12色のパレット＋カスタムカラー', 'ダークモード', '広告なし・アカウント不要'],
           'Datto Pro', '¥1,000',
           ['ウィジェットを好きなだけ（Medium・Large・ロック画面）', 'イベントを無制限に', '繰り返し（毎年・毎月）', '節目のお知らせ（音は鳴りません）',
            '時間・分まで表示', 'カテゴリーで分ける', 'iCloudで同期'],
           '買い切り・サブスクリプションではありません。')}
 </div>
</section>

<section class="sec pricesec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec xsec" style="border-top:1px solid #E2D9D0">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  {k.others('datto', 'list')}
 </div>
</section>

<section class="close">
 <div class="w">
  <p class="cap">当日</p>
  <div class="today" data-r>今日</div>
  <h2>あと何日か、<br>もう数えなくていい。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("datto", cur, body, CSS, JS, theme="#E9E4DF")
