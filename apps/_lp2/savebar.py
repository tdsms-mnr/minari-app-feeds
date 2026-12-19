"""Savebar — ページそのものが大きなウィジェット。節の下をバーが走り、締めで満ちる。Figma 31:2"""

CSS = """
:root{--bg:#FAF6F0;--ink:#1F1A15;--o:#C0582F;--track:#EDE5DA;--dim:#6B6259}
.photo{position:relative;background:url(../img/lp2/okinawa.jpg) center/cover;min-height:960px;padding:36px 56px 56px;display:flex;flex-direction:column}
.photo .top{display:flex;justify-content:space-between;align-items:center}
.pill{display:flex;align-items:center;gap:12px;height:60px;padding:0 24px 0 20px;border-radius:32px;background:var(--bg);text-decoration:none;font-weight:600;font-size:18px}
.pill img{width:36px;height:36px;border-radius:9px}
.pill.lang{height:55px;padding:0 24px;font-size:16px;font-weight:400}
.wsurf{margin-top:auto;background:var(--bg);border-radius:56px;padding:52px 64px 52px}
.wsurf h1,.wsurf h2{font-size:clamp(28px,4.2vw,60px)}
.wsurf .hd{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.wsurf .badge{margin:0}
.prog{display:flex;align-items:center;gap:32px;margin-top:36px}
.prog .bw{flex:1}
.amt{display:flex;justify-content:space-between;font-size:24px;font-weight:700}
.bar{height:24px;border-radius:12px;background:var(--track);margin-top:16px;overflow:hidden}
.bar i{display:block;height:100%;border-radius:12px;background:var(--o);width:var(--w);transition:width 1.2s cubic-bezier(.3,.8,.3,1)}
.js .bar:not(.in) i{width:0}
.plus{width:96px;height:96px;border-radius:50%;background:var(--o);border:0;cursor:pointer;flex:none;display:flex;align-items:center;justify-content:center}
.plus svg{width:38px;height:38px;stroke:#fff;stroke-width:3;stroke-linecap:round}
.plus:active{transform:scale(.95)}
.done{font-size:64px;font-weight:700;color:var(--o);line-height:1;width:96px;text-align:center;flex:none}
.orange{background:var(--o);color:#fff;position:relative}
.orange .row{grid-template-columns:1fr minmax(260px,560px)}
.orange .shot{width:100%;border-radius:76px;display:block}
.orange{overflow:hidden}
.orange .sec{padding:96px 0 0;height:820px}
.orange .row{align-items:start}
.orange .row>div{padding-top:180px}
.run.abs{position:absolute;left:0;right:0;bottom:0}
.run{height:12px;background:var(--rt);position:relative}
.run i{position:absolute;left:0;top:0;bottom:0;width:var(--w);background:var(--rf);transition:width 1.4s cubic-bezier(.3,.8,.3,1)}
.js .run:not(.in) i{width:0}
.cream{background:var(--bg)}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:48px}
.duo>div{background:#fff;border-radius:48px;overflow:hidden;padding:60px 64px 0;height:824px;position:relative}
.duo h3{font-size:38px;line-height:1.45;margin:0;font-weight:700}
.duo p{font-size:18px;color:var(--dim);margin:12px 0 0}
.duo img{width:400px;max-width:100%;margin:44px auto 0;border-radius:56px;border:1px solid var(--track)}
.pricesec{background:var(--bg)}
.pcard{border-radius:40px;padding:48px}
.pcard.free{background:#fff}
.pcard.free ul{color:var(--dim);opacity:1}
.pcard.pro{background:var(--ink)}
.pcard.pro ul{color:var(--track);opacity:1}
.phead b{font-size:26px}.phead .pp{font-size:34px}
.pcard ul{font-size:18px}
.xsec{background:var(--bg)}
.xsec .xa-grid img{width:72px;height:72px;border-radius:17px}
.photo.close{min-height:900px}
.foot{background:var(--bg);color:var(--dim);margin:0;padding:40px 24px}
@media (max-width:820px){
 .photo{min-height:auto;padding:16px 12px 12px}
 .photo .top{margin-bottom:300px}
 .photo.close .top{margin-bottom:260px}
 .pill{height:48px;font-size:16px}.pill img{width:28px;height:28px}.pill.lang{height:44px}
 .wsurf{border-radius:32px;padding:28px 22px}
 .prog{gap:14px;margin-top:24px}
 .amt{font-size:16px}.bar{height:16px}
 .plus{width:56px;height:56px}.plus svg{width:24px;height:24px}
 .done{font-size:40px;width:56px}
 .wsurf .badge{margin-top:16px}
 .orange .sec{height:auto;max-height:860px;padding-top:64px}.orange .row>div{padding-top:0}
 .orange .row{grid-template-columns:1fr}.orange .shot{border-radius:44px;max-width:320px;justify-self:center}
 .duo{grid-template-columns:1fr;gap:20px}
 .duo>div{height:620px;padding:36px 24px 0;border-radius:32px}
 .duo h3{font-size:26px}
 .duo img{width:78%;border-radius:36px}
 .pcard{padding:28px 24px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 // ＋で金額を足す。数字は書かれている文（言語ごとの訳）から読む＝目標のおよそ1/30（1・2・5の切りのいい額）ずつ減らす
 const b=document.querySelector('.plus'),left=document.querySelector('.left'),goalEl=document.querySelector('.goal'),bar=document.querySelector('.hero-bar i');
 if(!b||!left||!goalEl)return;
 const num=t=>{const m=t.match(/\\d[\\d.,\\s\\u00a0\\u202f]*\\d|\\d/);return m?{s:m[0],n:+m[0].replace(/\\D/g,'')}:null};
 const g=num(goalEl.textContent),l0=num(left.textContent);if(!g||!l0)return;
 const sep=(l0.s.match(/[.,\\s\\u00a0\\u202f]/)||[''])[0];
 const fmt=n=>String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,sep);
 const tpl=left.textContent,step=(()=>{const r=g.n/30,p=Math.pow(10,Math.floor(Math.log10(r))),m=r/p;return Math.max(1,(m<1.5?1:m<3.5?2:m<7.5?5:10)*p)})();let rest=l0.n;
 b.addEventListener('click',()=>{rest=Math.max(0,rest-step);bar.style.width=((g.n-rest)/g.n*100)+'%';
  left.textContent=rest<=0?goalEl.textContent:tpl.replace(l0.s,fmt(rest));});
});
"""

PLUS = '<svg viewBox="0 0 38 38"><path d="M19 6v26M6 19h26"/></svg>'


def build(k, cur):
    body = f"""
<header class="photo">
 <div class="top">
  <a class="pill" href="./"><img src="../../../icons/savebar.png" alt=""><span class="sf">Savebar</span></a>
  <a class="pill lang sf" href="../" hreflang="en">English</a>
 </div>
 <div class="wsurf">
  <div class="hd"><h1>スマホを手に取るたびに、<br>貯金の進み具合。</h1>{k.badge(cur['store'])}</div>
  <div class="prog">
   <div class="bw"><div class="amt"><span>沖縄旅行</span><span class="left">あと¥108,000</span></div>
    <div class="bar hero-bar" data-in style="--w:64%"><i></i></div></div>
   <button class="plus" aria-label="決めた金額を足す">{PLUS}</button>
  </div>
 </div>
</header>

<section class="orange">
 <div class="sec">
  <div class="w row">
   <div data-r>
    <h2 style="font-size:clamp(30px,4.4vw,64px)">欲しい物を、<br>ホーム画面に。</h2>
    <p class="lead" style="opacity:1">目標1つのバーと％、アプリを開かずに<br>決めた金額を足せるボタン。</p>
   </div>
   <img class="shot" src="../img/lp2/home.jpg" alt="Savebarのウィジェットがあるホーム画面" loading="lazy">
  </div>
 </div>
 <div class="run abs" data-in style="--rt:#D9825E;--rf:#fff;--w:73%"><i></i></div>
</section>

<section class="cream">
 <div class="sec" style="padding:80px 0 84px">
  <div class="w duo">
   <div data-r><h3>リンクを貼るだけで<br>写真と名前が入る。</h3><p>貯めて買いたい物の写真を目標に付けられます。</p>
    <img src="../img/lp2/edit.jpg" alt="目標の編集画面" loading="lazy"></div>
   <div data-r><h3>あと何日、<br>1日いくらも。</h3><p>期日を決めると「あと◯日・1日いくら」を表示。</p>
    <img src="../img/lp2/detail.jpg" alt="目標の詳細画面" loading="lazy"></div>
  </div>
 </div>
 <div class="run" data-in style="--rt:#EDE5DA;--rf:#C0582F;--w:86%"><i></i></div>
</section>

<section class="sec pricesec">
 <div class="w">
  <h2 class="h3" style="font-size:44px">料金のこと</h2>
  {k.price(['Smallウィジェット', '目標1つ', '目標に写真と商品のリンク', '期日を決めると「あと◯日・1日いくら」', '広告なし・アカウント不要'],
           'Savebar Pro', '¥1,300', ['目標は無制限', 'Medium・Largeウィジェット', 'ロック画面ウィジェット', 'Apple Watchアプリ', '買い切り・サブスクなし'])}
 </div>
</section>

<section class="sec pricesec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec xsec" style="padding-top:40px">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  {k.others('savebar', 'grid')}
 </div>
</section>

<section class="photo close">
 <div class="top" style="visibility:hidden" aria-hidden="true"><span class="pill">&nbsp;</span></div>
 <div class="wsurf">
  <div class="hd"><h2 style="font-size:clamp(26px,3.4vw,48px)">銀行連携なし・アカウント不要・<br>サブスクなし。</h2>{k.badge(cur['store'])}</div>
  <div class="prog">
   <div class="bw"><div class="amt"><span>沖縄旅行</span><span class="goal">¥300,000</span></div>
    <div class="bar" data-in style="--w:100%"><i></i></div></div>
   <span class="done sf">✓</span>
  </div>
 </div>
</section>
{k.footer(cur)}
"""
    return k.page("savebar", cur, body, CSS, JS, theme="#C0582F")
