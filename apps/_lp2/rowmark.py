"""Rowmark — ページ全体が編み図の段。見出しの1行目が「今の段の印」に乗る。Figma 45:4775"""

CSS = """
:root{--bg:#F6F3EC;--ink:#22303D;--nv:#34506B;--mk:#DCE3EA;--row:48px;--p-free:#F6F3EC;--p-pro:#34506B;--rule:rgba(52,80,107,.12)}
.lined{background-color:var(--bg);background-image:repeating-linear-gradient(to bottom,transparent 0 calc(var(--row) - 1px),rgba(52,80,107,.07) calc(var(--row) - 1px) var(--row))}
.lined.white{background-color:#fff}
.rsec{position:relative;padding:calc(var(--row)*4) 0 calc(var(--row)*4)}
.rsec .row{align-items:start}
.rsec .ph{margin-top:calc(var(--row)*-2);position:relative;z-index:1}
.mk{position:relative;z-index:0}
html,body{overflow-x:clip}
.mk::before{content:"";position:absolute;z-index:-1;left:-100vw;right:-100vw;top:0;height:calc(var(--row)*2);background:var(--mk);
 transform-origin:left;transition:transform 1.1s cubic-bezier(.3,.7,.2,1)}
.js [data-in] .mk::before{transform:scaleX(0)}
.js [data-in].in .mk::before{transform:none}
.rsec h1,.rsec h2{line-height:calc(var(--row)*2)}
.rsec h1{font-size:clamp(32px,4.4vw,64px)}
.rsec .lead{line-height:var(--row);margin-top:calc(var(--row)*.5)}
.hero{padding-top:calc(var(--row)*2)}
.hero .badge{margin-top:var(--row)}
.ctr{display:flex;align-items:center;gap:14px;margin-top:calc(var(--row)*1.5)}
.ctr .box{position:relative;width:200px;height:150px;border-radius:18px;background:#EFEBE2;border:1px solid #DDD7CB;overflow:hidden}
.ctr .num{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:92px;font-weight:600;color:#1E2329;letter-spacing:-.03em}
.ctr .unit{align-self:flex-end;margin:0 24px 26px 0;font-size:22px;opacity:.7}
.ctr .m,.ctr .p{height:72px;border-radius:36px;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:600;border:0;cursor:pointer;font-family:inherit}
.ctr .m{width:72px;background:#E4E0D7;color:var(--ink)}
.ctr .p{width:220px;background:var(--nv);color:#fff}
.ctr .p:active{transform:scale(.97)}
.num span{display:block;transition:transform .45s cubic-bezier(.3,1.3,.5,1),opacity .3s}
.num span.out{transform:translateY(-60%);opacity:0}
.num span.pre{transform:translateY(60%);opacity:0;transition:none}
.chips{display:flex;flex-wrap:wrap;gap:12px;margin-top:var(--row)}
.chips span{height:48px;padding:0 24px;border-radius:24px;background:#fff;border:1px solid #DDD7CB;display:flex;align-items:center;color:var(--nv);font-weight:700;font-size:18px}
.price-sec{padding:calc(var(--row)*2.5) 0}
.xl{list-style:none;margin:calc(var(--row)) 0 0;padding:0;display:grid;grid-template-rows:repeat(10,60px);grid-auto-flow:column;grid-auto-columns:1fr;column-gap:40px}
.xl a{display:flex;align-items:center;gap:14px;height:60px;border-bottom:1px solid rgba(52,80,107,.1);text-decoration:none;font-weight:600;font-size:17px}
.xl i{font-style:normal;width:28px;text-align:right;font-size:13px;font-weight:400;color:var(--nv);opacity:.5}
.xl img{width:40px;height:40px;border-radius:9px}
.close{background:var(--nv);color:#fff;text-align:center;padding:calc(var(--row)*2.5) 0 24px}
.close .ctr{justify-content:center;margin-top:0}
.close .ctr .box{background:#1E2329;border-color:#3A4048}.close .ctr .num{color:#fff}
.close .ctr .unit{color:#fff}
.close .ctr .m{background:#3A4048;color:#fff}.close .ctr .p{background:#B7CDE6;color:#1E2329;width:200px}
.close h2{margin-top:calc(var(--row)*1.5)}
.close .badge{margin:var(--row) auto 0}
.close .foot{margin-top:calc(var(--row)*3)}
@media (max-width:820px){
 :root{--row:40px}
 .rsec{padding:calc(var(--row)*2) 0}
 .rsec .ph{margin-top:0}
 .rsec h1,.rsec h2{line-height:var(--row)}
 .mk::before{height:calc(var(--row)*2)}
 .rsec .lead{line-height:32px}
 .ctr{gap:10px}.ctr .box{width:112px;height:84px;border-radius:14px}.ctr .num{font-size:52px}.ctr .unit{font-size:16px;margin:0 4px 14px 0}
 .ctr .m{width:48px;height:48px;font-size:22px}.ctr .p{width:108px;height:48px;font-size:22px}
 .close .ctr .p{width:108px}
 .xl{grid-template-rows:none;grid-auto-flow:row;grid-template-columns:1fr}
 .chips span{font-size:15px;height:40px;padding:0 16px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 document.querySelectorAll('.ctr').forEach(c=>{
  const n=c.querySelector('.num span');
  const step=d=>{const v=+n.textContent+d;if(v<0)return;n.classList.add('out');setTimeout(()=>{n.textContent=v;n.classList.remove('out');n.classList.add('pre');
   requestAnimationFrame(()=>requestAnimationFrame(()=>n.classList.remove('pre')));},220);};
  c.querySelector('.p').addEventListener('click',()=>step(1));
  c.querySelector('.m').addEventListener('click',()=>step(-1));
  if(c.dataset.auto&&document.documentElement.classList.contains('js')&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
   const io=new IntersectionObserver(es=>{if(es[0].isIntersecting){io.disconnect();setTimeout(()=>step(1),900);}},{threshold:.6});io.observe(c);}
 });
});
"""


def counter(n, auto=False):
    return ('<div class="ctr"%s><div class="box"><div class="num sf"><span>%d</span></div></div><span class="unit">段</span>'
            '<button class="m sf" aria-label="1段戻す">−</button><button class="p sf" aria-label="1段進める">+1</button></div>'
            % (' data-auto="1"' if auto else "", n))


def build(k, cur):
    feats = [
        ("ホーム画面で、\nそのまま＋1。", "Smallウィジェットは無料。＋1と−1を、アプリを開かずにそのまま押せます。\nProのMedium・Largeウィジェットには、繰り返しの中の位置と目標までの進み具合も。", "home", "lined", "Rowmarkのホーム画面のウィジェット", ""),
        ("編み図に、\n今の段の印。", "作品に編み図（PDFや紙の編み図の写真）を付けて、今の段に印を置いたまま数えられます。\n＋1で印も1段進みます。無料です。", "pattern", "lined white", "編み図に今の段の印", ""),
        ("作品ごとに、\n段数と繰り返し。", "作品は何個でも。目標段数（「あと78段」）と、繰り返し（「6段ごと」の中のいまの位置）を作品ごとに持てます。", "main", "lined", "Rowmarkの作品の画面",
         '<div class="chips"><span>あと78段</span><span>6段ごと</span><span>7回目 · 6/6段</span></div>'),
    ]
    secs = ""
    for i, (h, p, shot, bg, alt, extra) in enumerate(feats):
        secs += f"""
<section class="rsec {bg}">
 <div class="w row{' rev' if i % 2 else ''}">
  <div data-in><h2 class="mk">{k.br(h)}</h2><p class="lead">{k.br(p)}</p>{extra}</div>
  {k.phone(shot, alt=alt)}
 </div>
</section>"""
    xl = "".join('<li><a href="%s"><i class="sf">%d</i><img src="%s" alt="" loading="lazy"><span class="sf">%s</span></a></li>'
                 % (h, i + 1, ic, n) for i, (_, n, _, h, ic) in enumerate(k.others_items("rowmark")))
    body = f"""
<header class="rsec lined hero">
 {k.nav('rowmark')}
 <div class="w row" style="margin-top:calc(var(--row)*2)">
  <div data-in>
   <h1 class="mk">ロック画面で＋1段。<br>針を持ったまま。</h1>
   <p class="lead">アプリを開かずに、ロック画面・ダイナミックアイランド・アクションボタンから数えられます。<br>ホーム画面のウィジェットの＋1・−1は無料。</p>
   {k.badge(cur['store'])}
   {counter(41, auto=True)}
  </div>
  {k.phone('lock', alt='ロック画面の段数カウンター')}
 </div>
</header>
{secs}
<section class="price-sec" style="background:#fff">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['ホーム画面のSmallウィジェット（＋1・−1）', '編み図に今の段の印', '作品は何個でも', '広告なし・アカウント不要'],
           'Rowmark Pro', '¥1,300',
           ['ロック画面の段数カウンター（ロック画面・ダイナミックアイランド・StandBy）', 'コントロール「＋1段」（iOS 18以降）',
            'Medium・Largeウィジェット：繰り返しの位置と目標までの進み具合', 'ロック画面ウィジェット：段数と目標までのゲージ'],
           '買い切り・サブスクなし。ロック画面のカウンターは、iOSの仕様で1回につき最長8時間ほど表示されます。')}
 </div>
</section>

<section class="price-sec" style="background:#fff;padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="price-sec lined">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  <ol class="xl">{xl}</ol>
 </div>
</section>

<section class="close">
 <div class="w">
  {counter(42, auto=True)}
  <h2>針を持ったまま、＋1段。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("rowmark", cur, body, CSS, JS, theme="#F6F3EC")
