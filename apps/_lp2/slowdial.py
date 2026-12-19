"""Slowdial — 読むほど減る円盤。節ごとに残りが100→76→52→30→10%と減り、料金は空の円盤の中、締めでまた満杯に。Figma 32:2"""
import math

CSS = """
@property --p{syntax:'<number>';inherits:false;initial-value:100}
:root{--bg:#FAF7F5;--ink:#3B3436;--dim:#6F6668;--rose:#C98B86;--past:#EDE7E3}
.st{position:relative;min-height:900px;display:flex;align-items:center;overflow:hidden}
.st .w{width:100%}
.disc{position:absolute;width:900px;height:900px;left:calc(50% - 130px);top:calc(50% - 450px);border-radius:50%;
 background:conic-gradient(var(--past) 0 calc((100 - var(--p)) * 1%),var(--rose) 0);transition:--p 1.6s cubic-bezier(.4,.1,.2,1)}
.disc::after{content:"";position:absolute;left:50%;top:50%;width:45px;height:45px;margin:-22.5px 0 0 -22.5px;border-radius:50%;background:var(--bg)}
.dark{background:#3B3436;--bg:#3B3436;--past:#4C4446}
.dark .tx h2{color:#FAF7F5}.dark .tx .t,.dark .tx p{color:#D8CFCC}
.tx{position:relative;z-index:1;max-width:500px;margin-left:72px}
.tx .t{font-size:28px;color:var(--dim);margin:0 0 6px;font-variant-numeric:tabular-nums}
.tx h2{font-size:clamp(30px,4.2vw,60px);color:var(--ink)}
.tx p{font-size:19px;color:var(--dim);margin:28px 0 0}
.nav{position:absolute;top:0;left:0;right:0;padding:44px 96px}
.chain{display:flex;gap:28px;margin-top:40px}
.chain div{text-align:center}
.chain i{display:block;width:112px;height:112px;border-radius:50%;position:relative;
 background:conic-gradient(var(--past) 0 calc((100 - var(--p)) * 1%),var(--rose) 0)}
.chain i::after{content:"";position:absolute;left:50%;top:50%;width:6px;height:6px;margin:-3px;border-radius:50%;background:var(--bg)}
.chain b{display:block;font-size:17px;margin-top:12px}.chain span{font-size:15px;color:var(--dim)}
.cen{position:relative;min-height:1000px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.cen .disc{left:calc(50% - 450px);top:calc(50% - 450px)}
.cen .disc::after{display:none}
.pr{position:relative;z-index:1;text-align:center;max-width:440px;padding:0 20px}
.pr h2{font-size:clamp(28px,3vw,44px)}
.pr .two{display:grid;grid-template-columns:1fr auto;gap:56px;text-align:left;margin:28px auto 0;max-width:380px}
.pr .two b{font-size:22px}.pr .two ul{list-style:none;padding:0;margin:8px 0 0;font-size:17px;color:var(--dim);line-height:1.8}
.pr .note{font-size:17px;font-weight:700;margin-top:24px}
.clock{position:relative;height:1300px;max-width:1440px;margin:0 auto}
.clock h2{position:absolute;left:0;right:0;top:620px;text-align:center;font-size:32px}
.clock a{position:absolute;width:68px;margin:-34px 0 0 -34px;text-align:center;text-decoration:none;font-size:13px;color:var(--ink)}
.clock img{width:68px;height:68px;border-radius:16px}
.clock a span{display:block;margin-top:4px;white-space:nowrap;margin-left:-20px;margin-right:-20px}
.cfaq{padding:0 24px 120px}
.foot{color:var(--dim)}
.close .disc::after{display:none}
.close .pr h2{font-size:clamp(32px,3.9vw,56px)}
.close .badge{margin-top:32px}
@media (max-width:980px){
 .st{min-height:auto;padding:120px 0;align-items:flex-start}
 .st .disc{width:560px;height:560px;left:auto;right:-220px;top:auto;bottom:-240px;opacity:.95}
 .tx{max-width:none;margin-left:0;padding-bottom:300px}
 .nav{padding:20px}
 .chain{gap:14px}.chain i{width:84px;height:84px}
 .cen{min-height:640px}.cen .disc{width:600px;height:600px;left:calc(50% - 300px);top:calc(50% - 300px)}
 .pr .two{gap:28px}
 .clock{height:auto;padding:80px 24px}
 .clock h2{position:static;text-align:left;margin-bottom:32px}
 .clock .ring{display:grid;grid-template-columns:repeat(auto-fill,minmax(76px,1fr));gap:22px 8px}
 .clock a{position:static;margin:0;width:auto}.clock img{width:56px;height:56px;border-radius:12px;margin:0 auto}
 .clock a span{margin:4px 0 0;font-size:11px}
}
@media (prefers-reduced-motion:reduce){.disc{transition:none}}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 if(!document.documentElement.classList.contains('js')||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 // 円盤は前の節の残りから、この節の残りまで減る。時刻も一緒に数え下がる
 const io=new IntersectionObserver(es=>{for(const x of es){if(!x.isIntersecting)continue;io.unobserve(x.target);
  const d=x.target.querySelector('.disc'),t=x.target.querySelector('.t');if(!d)continue;
  d.style.setProperty('--p',d.dataset.to);
  if(t){const a=+t.dataset.from,b=+t.dataset.to,t0=performance.now();
   const f=n=>{const p=Math.min(1,(n-t0)/1600),v=Math.round(a+(b-a)*(1-Math.pow(1-p,2)));t.textContent=Math.floor(v/60)+':'+String(v%60).padStart(2,'0');if(p<1)requestAnimationFrame(f);};requestAnimationFrame(f);}
 }},{threshold:.45});
 document.querySelectorAll('[data-dial]').forEach(s=>{const d=s.querySelector('.disc');if(d)d.style.setProperty('--p',d.dataset.from);io.observe(s);});
});
"""


def disc(to, frm=None):
    frm = to if frm is None else frm
    return '<div class="disc" style="--p:%s" data-from="%s" data-to="%s" aria-hidden="true"></div>' % (to, frm, to)


def tlabel(sec, frm):
    return '<p class="t sf" data-from="%d" data-to="%d">%d:%02d</p>' % (frm, sec, sec // 60, sec % 60)


def build(k, cur):
    secs = [
        (100, 100, 300, 300, "残り時間が、\n量で見える。", "", ""),
        (76, 100, 228, 300, "広告は\n一切出ません。", "タイマーの前にも後にも。子どもに渡しても、\n教室の前に置いても安心です。", ""),
        (52, 76, 156, 228, "ロック画面でも\n減り続ける。", "ダイナミックアイランドにも。時間になると、\n画面がロックされていても音と振動でお知らせ。", ""),
        (30, 52, 90, 156, "教室モードは、\n円盤だけ。", "画面いっぱいに出し、触っても止まりません。\n数字を消す・色を選ぶ（Pro）。", "dark"),
        (10, 30, 30, 90, "終わったら、\n次の円盤へ。", "絵と文字でつなぐ、連続タイマー（Pro）。", ""),
    ]
    out = ""
    for i, (p, pf, t, tf, h, para, cls) in enumerate(secs):
        extra = ""
        if i == 4:
            extra = ('<div class="chain"><div><i style="--p:100"></i><b>お片付け</b><span class="sf">5分</span></div>'
                     '<div><i style="--p:60"></i><b>手洗い</b><span class="sf">3分</span></div>'
                     '<div><i style="--p:0"></i><b>おやつ</b><span>&nbsp;</span></div></div>')
        top = ""
        if i == 0:
            top = k.nav("slowdial")
        out += f"""
<section class="st {cls}" data-dial>
 {top}{disc(p, pf)}
 <div class="w"><div class="tx">
  {tlabel(t, tf)}
  <h2>{k.br(h)}</h2>
  {'<p>%s</p>' % k.br(para) if para else ''}
  {k.badge(cur['store']) if i == 0 else ''}
  {extra}
 </div></div>
</section>"""
    # ほかのアプリ＝文字盤の並び（Figma の座標そのまま）
    items = k.others_items("slowdial")
    ring = ""
    n = len(items)
    for j, (_, nm, _, h, ic) in enumerate(items):
        a = -math.pi / 2 + j * 2 * math.pi / n
        x = 720 + 548 * math.cos(a)
        y = 637 + 548 * math.sin(a)
        ring += ('<a href="%s" style="left:%.1f%%;top:%dpx"><img src="%s" alt="" loading="lazy"><span class="sf">%s</span></a>'
                 % (h, x / 1440 * 100, round(y), ic, nm))
    body = f"""
{out}

<section class="cen" data-dial>
 {disc(0, 10)}
 <div class="pr">
  <h2>円盤は、ずっと無料。</h2>
  <div class="two">
   <div><b>無料</b><ul><li>減っていく円盤</li><li>プリセットと好きな時間</li><li>終わりの音と振動</li><li>ロック画面の円盤</li></ul></div>
   <div><b class="sf">Slowdial Pro</b><ul><li>教室モード</li><li>連続タイマー</li><li>インターバル</li><li>ウィジェット</li></ul></div>
  </div>
  <p class="note">Proは買い切り。サブスクではありません。</p>
 </div>
</section>

<section class="cfaq"><div class="w">{k.faq_block(cur)}</div></section>

<section class="clock">
 <h2>ほかのアプリ</h2>
 <div class="ring">{ring}</div>
</section>

<section class="cen close" data-dial>
 {disc(100, 0)}
 <div class="pr">
  <h2>広告なし。<br>サブスクなし。</h2>
  {k.badge(cur['store'])}
 </div>
</section>
{k.footer(cur)}
"""
    return k.page("slowdial", cur, body, CSS, JS, theme="#FAF7F5")
