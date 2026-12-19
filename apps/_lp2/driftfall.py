"""Driftfall — 自分の写真に、雪や桜を降らせて。Figma 44:826
ページ全体に花びらと雪がゆっくり降る（文字や画面の後ろ）。"""

CSS = """
:root{--bg:#3A3335;--ink:#F4EEEA;--p-free:#463E40;--p-free-ink:#F4EEEA;--p-pro:#EBC3C6;--p-pro-ink:#3A3335;--chip:#4A4245;--rule:rgba(244,238,234,.16)}
.fall{position:fixed;inset:0;pointer-events:none;z-index:0;overflow:hidden}
.fall i{position:absolute;top:-30px;display:block;animation:fall linear infinite}
.fall i.s{width:6px;height:6px;border-radius:50%;background:#fff;opacity:.75}
.fall i.p{width:11px;height:8px;border-radius:80% 10% 80% 10%;background:#EBC3C6;opacity:.85}
@keyframes fall{0%{transform:translate3d(0,0,0) rotate(0)}50%{transform:translate3d(var(--dx),55vh,0) rotate(180deg)}100%{transform:translate3d(0,112vh,0) rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.fall{display:none}}
main{position:relative;z-index:1}
.hero{text-align:center;padding-bottom:40px}
.hero h1{margin-top:80px}
.hero .lead{margin:28px auto 0}
.hero .badge img{outline:1px solid #6B6164;border-radius:9px}
.trio{display:flex;justify-content:center;gap:20px;margin-top:100px;align-items:flex-start}
.trio .ph{width:300px}
.trio .ph:nth-child(1){transform:rotate(-6deg);margin-top:40px}
.trio .ph:nth-child(3){transform:rotate(6deg);margin-top:60px}
.kinds{text-align:center;padding:100px 0 120px}
.kinds .lead{margin:0 auto;font-size:22px}
.kinds h2{margin-top:6px;font-size:clamp(30px,3.9vw,56px)}
.tags{display:flex;flex-wrap:wrap;justify-content:center;gap:14px;margin-top:90px;padding:0;list-style:none}
.tags li{background:#4A4245;border-radius:28px;padding:10px 28px;font-size:20px;font-weight:700}
.sec .row{min-height:826px}
.price-sec{padding-top:100px}
.xsec{padding-top:40px}
.xsec h2{font-size:24px}
.xa-chips a{color:#F4EEEA}
.closing{text-align:center;padding:160px 0 40px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin:56px auto 0}
.closing .badge img{outline:1px solid #6B6164;border-radius:9px}
.closing .foot{margin-top:140px}
@media (max-width:820px){
 .trio{gap:0;margin-top:64px}
 .trio .ph{width:31%}
 .trio .ph:nth-child(2){position:relative;z-index:1;width:36%;margin:0 -2%}
 .kinds{padding:72px 0 40px}
 .kinds .lead{font-size:17px}
 .tags{margin-top:48px;gap:10px}
 .tags li{font-size:16px;padding:8px 20px}
 .sec .row{min-height:0}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const f=document.querySelector('.fall');const n=innerWidth<820?18:34;
 for(let i=0;i<n;i++){const d=document.createElement('i');d.className=i%3?'s':'p';
  d.style.left=(Math.random()*100)+'vw';d.style.setProperty('--dx',(Math.random()*80-40)+'px');
  const dur=14+Math.random()*16;d.style.animationDuration=dur+'s';d.style.animationDelay=(-Math.random()*dur)+'s';
  if(d.className==='s'){const s=3+Math.random()*4;d.style.width=d.style.height=s+'px';}
  f.appendChild(d);}
});
"""


def build(k, cur):
    tags = "".join("<li>%s</li>" % t for t in ["桜", "紅葉", "雪", "蛍", "星くず", "雨", "シャボン玉"])
    feats = [
        ("editor_sakura", "好きな1枚に、\n降らせるものを選ぶ。", "写真アプリから好きな1枚を選んで、降らせるものを選びます。降る量と風の強さを変えられて、写真の位置もずらせます。", True),
        ("export_snow", "ロック画面で、\n画面をつけると降り出す。", "Live Photoとして保存して、壁紙に設定します。iPhoneの画面をつけたとき、少しのあいだ降り出します。", False),
        ("editor_maple", "動く写真にして、\n送る。", "つなぎ目なくループする短い動画にして、メッセージやInstagramなど好きなところへ送れます。", True),
    ]
    secs = "".join(f"""
<section class="sec">
 <div class="w row{' rev' if rev else ''}">
  <div data-r><h2>{k.br(h)}</h2><p class="lead">{k.e(p)}</p></div>
  {k.phone(n)}
 </div>
</section>""" for n, h, p, rev in feats)
    body = f"""
<div class="fall" aria-hidden="true"></div>
<main>
<header class="hero">
 {k.nav('driftfall')}
 <div class="w">
  <h1>自分の写真に、<br>雪や桜を降らせて。</h1>
  <p class="lead">ロック画面の壁紙にも、ループする動画で送ることもできます。</p>
  {k.badge(cur['store'])}
  <div class="trio">{k.phone('editor_maple')}{k.phone('editor_sakura', alt='写真に桜を降らせる画面')}{k.phone('export_snow')}</div>
 </div>
</header>

<section class="kinds">
 <div class="w">
  <p class="lead">桜、紅葉、雪、蛍、星くず。</p>
  <h2>降らせられるのは14種類。</h2>
  <ul class="tags" data-r>{tags}</ul>
 </div>
</section>
{secs}

<section class="sec price-sec">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['14種類すべてを自分の写真で試せる', '透かし入りで1作品（写真1枚×降らせるもの1つ）まで保存・送信', '雨とシャボン玉は、いつでも透かしなし', '広告なし・アカウント不要'],
           'Driftfall Pro', '¥2,500',
           ['14種類すべてが透かしなし', 'ロック画面のLive Photo・ループする動画・GIF・静止画で保存'],
           '買い切り・サブスクなし。')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec xsec">
 <div class="w">
  <h2 class="h3">ほかのアプリ</h2>
  {k.others('driftfall', 'chips')}
 </div>
</section>

<section class="closing">
 <div class="w">
  <h2>好きな1枚に、<br>好きなものを降らせて。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
</main>
"""
    return k.page("driftfall", cur, body, CSS, JS, theme="#3A3335")
