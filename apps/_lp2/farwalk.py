"""Farwalk — 自分の家から誰かの家まで。Figma 44:2191
上から下へ1本の点線の道のりがあり、「あと◯km」の目盛りの上に各節が乗る。スクロールに合わせて「自分」の点が道を進む。
最後は両側から来た2つの点が真ん中で出会う。（6,400km・3,200km・1,000km は飾りの数字）"""

CSS = """
:root{--bg:#F6EFE8;--ink:#3A2A25;--acc:#B5604F;--p-free:#fff;--p-free-ink:#3A2A25;--p-pro:#B5604F;--p-pro-ink:#fff}
.hero{background:var(--acc);color:#fff;text-align:center;padding-bottom:110px;position:relative}
.hero h1{font-size:clamp(30px,4.4vw,64px);margin-top:110px}
.hero .lead{margin:28px auto 0;max-width:none;opacity:.88}
.hero .start{position:absolute;left:50%;bottom:-12px;width:24px;height:24px;border-radius:50%;background:#fff;transform:translateX(-50%);
 box-shadow:0 0 0 6px var(--acc);z-index:2}
.road{position:relative}
.road::before{content:"";position:absolute;left:50%;top:0;bottom:120px;border-left:3px dotted rgba(181,96,79,.55);transform:translateX(-1.5px)}
.me{position:absolute;left:50%;top:0;width:18px;height:18px;margin-left:-9px;border-radius:50%;background:var(--acc);box-shadow:0 0 0 5px rgba(181,96,79,.2);z-index:2;
 will-change:transform}
.stop{position:relative;padding:60px 0 120px}
.mark{position:absolute;left:50%;top:60px;width:32px;height:32px;margin-left:-16px;border-radius:50%;background:var(--acc);border:4px solid var(--bg);z-index:1}
.km{position:absolute;top:62px;font-weight:700;font-size:22px;color:var(--acc);font-family:-apple-system,"SF Pro Display",sans-serif}
.km.r{left:calc(50% + 40px)}
.km.l{right:calc(50% + 40px)}
.stop .row{margin-top:120px;grid-template-columns:1fr 1fr;gap:160px}
.stop .row>.ph{width:340px;justify-self:center}
.stop h2{font-size:clamp(28px,3.4vw,48px)}
.stop.np .row{grid-template-columns:1fr 1fr}
.meet{text-align:center;padding:120px 0 140px;position:relative}
.pair{position:relative;height:40px;width:80px;margin:0 auto}
.pair i{position:absolute;top:0;width:40px;height:40px;border-radius:50%}
.pair i:first-child{left:0;background:var(--acc)}
.pair i:last-child{right:0;background:var(--ink)}
.js .pair i:first-child{transform:translateX(-220px);transition:transform 1.8s cubic-bezier(.3,.7,.2,1)}
.js .pair i:last-child{transform:translateX(220px);transition:transform 1.8s cubic-bezier(.3,.7,.2,1)}
.js .pair.in i{transform:none}
.meet h2{margin-top:60px}
.meet .lead{margin:32px auto 0;max-width:none}
.price-sec .pcard.free{border:1px solid #EADFD5}
.closing{background:var(--acc);color:#fff;text-align:center;padding:140px 0 40px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin:44px auto 0}
.closing .foot{margin-top:100px}
@media (prefers-reduced-motion:reduce){.me{display:none}}
@media (max-width:820px){
 .hero{padding-bottom:80px}
 .hero h1{margin-top:60px}
 .road::before{left:28px}
 .me{left:28px}
 .mark{left:28px}
 .km.r,.km.l{left:62px;right:auto;font-size:18px;top:64px}
 .stop{padding:40px 0 64px}
 .stop .row,.stop.np .row{grid-template-columns:1fr;gap:40px;margin-top:90px;padding-left:44px}
 .stop .row>.ph{width:min(64vw,280px)}
 .stop .row.rev>.ph{order:0}
 .meet{padding:80px 0 100px;background:var(--bg);z-index:3}
 .hero .start{left:28px;transform:none;margin-left:-12px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const road=document.querySelector('.road'),me=document.querySelector('.me');
 const f=()=>{const r=road.getBoundingClientRect();const h=r.height-120;const y=Math.max(0,Math.min(h,innerHeight*.5-r.top));me.style.transform='translateY('+y+'px)';};
 addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f();
});
"""


def build(k, cur):
    stops = [
        ("あと9,561km", "r", "残りの距離が、\nひと目で分かる。", "残りの距離は、ロック画面とホーム画面のウィジェットにも出ます。", "home", False),
        ("あと6,400km", "l", "出発地も目的地も、\n自由に。", "住所、街、友だちの家。世界のランドマーク、自然の絶景、世界の大都市、テーマパーク、憧れのビーチも。あなたのペースで何日かかるかで分けて並びます。", "detail", True),
        ("あと3,200km", "r", "歩数から、\n距離を推測しません。", "Appleのヘルスケアの歩行＋走行の距離を、そのまま使います。Apple Watchがあると精度が上がりますが、なくても使えます。", None, False),
        ("あと1,000km", "l", "歩き終えた旅路は、\nバッジに。", "歩き終えた旅路は、すべてバッジになって残ります。無料でもProでも。", "badges", True),
    ]
    st = ""
    for km, side, h, p, img, rev in stops:
        vis = k.phone(img) if img else "<div></div>"
        st += f"""
 <section class="stop{' np' if not img else ''}">
  <div class="mark" aria-hidden="true"></div><div class="km {side}">{km}</div>
  <div class="w row{' rev' if rev else ''}">
   <div data-r><h2>{k.br(h)}</h2><p class="lead">{k.e(p)}</p></div>
   {vis}
  </div>
 </section>"""
    body = f"""
<header class="hero">
 {k.nav('farwalk')}
 <div class="w">
  <h1>自分の家から誰かの家まで。<br>その実際の距離を、歩いて。</h1>
  <p class="lead">地球上の好きな2点を選びます。Farwalkは2点間の実際の直線距離を測り、<br>Appleのヘルスケアがすでに記録している歩行距離で、あなたをその線の上で進めます。</p>
  {k.badge(cur['store'])}
 </div>
 <div class="start" aria-hidden="true"></div>
</header>

<div class="road">
 <div class="me" aria-hidden="true"></div>
 {st}
 <section class="meet">
  <div class="w">
   <div class="pair" data-in aria-hidden="true"><i></i><i></i></div>
   <h2>両端から歩けば、<br>真ん中で出会える。</h2>
   <p class="lead">旅路を共有して真ん中で出会う。ならんで歩く。ふたりで合算する。<br>共有には開発者のサーバーではなく、あなたのiCloudを使います。</p>
  </div>
 </section>
</div>

<section class="sec price-sec" style="padding-top:40px">
 <div class="w">
  <h2 class="h3">お支払いについて</h2>
  {k.price(['一度にひとつの旅路を、距離の制限なく', '歩き終えた旅路はすべて残る', 'ロック画面とホーム画面のウィジェット', '広告なし・アカウント不要'],
           'Farwalk Pro', '¥1,500',
           ['3本を同時に', '遠征（月・南極と北極・世界一周）とロケ地', '金色のバッジ', '到着予想', '自分好みのテーマカラー'],
           'もう1本¥500（何本でも購入可）・ふたりでPro¥2,500。すべて買い切り・サブスクなし。')}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">
  <h2 class="h3" style="font-size:24px">ほかのアプリ</h2>
  {k.others('farwalk', 'grid')}
 </div>
</section>

<section class="closing">
 <div class="w">
  <h2>誰かのところまで、<br>歩いてみる。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("farwalk", cur, body, CSS, JS, theme="#B5604F")
