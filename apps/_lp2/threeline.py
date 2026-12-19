"""Threeline — ページ全体が3行のやること。丸をタップすると✓。Figma 44:3303"""

CSS = """
:root{--bg:#F4F3EE;--ink:#1F2A22;--g:#3F7A4A;--p-free:#fff;--p-pro:#3F7A4A;--rule:rgba(31,42,34,.12)}
.white{background:#fff}
.hero .row{margin-top:60px}
.date{color:var(--g);font-size:18px;margin:0 0 14px}
.hero h1{font-size:clamp(40px,5.3vw,76px)}
.hero{padding-bottom:100px}
.line{display:grid;grid-template-columns:132px 1fr;gap:58px;align-items:start;padding:150px 0 140px;border-bottom:1px solid var(--rule)}
.dot{width:132px;height:132px;border-radius:50%;border:2px solid var(--g);display:flex;align-items:center;justify-content:center;
 background:transparent;cursor:pointer;padding:0;margin-top:20px;transition:background .35s}
.dot svg{width:56%;height:56%;stroke:#fff;stroke-width:3.2;fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:40;stroke-dashoffset:40;transition:stroke-dashoffset .45s .1s ease}
.dot.on,html:not(.js) .dot[data-auto]{background:var(--g)}
html:not(.js) .dot[data-auto] svg{stroke-dashoffset:0}
.dot.on svg{stroke-dashoffset:0}
.line h2{font-size:clamp(28px,3.9vw,56px)}
.xrows{list-style:none;margin:40px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);column-gap:40px}
.xrows a{display:flex;align-items:center;gap:14px;padding:14px 0;border-bottom:1px solid var(--rule);text-decoration:none}
.xrows i{width:24px;height:24px;border-radius:50%;border:1.5px solid var(--g);flex:none}
.xrows a:hover i{background:var(--g)}
.xrows img{width:40px;height:40px;border-radius:9px}
.xrows b{display:block;font-size:16px}.xrows span span{font-size:13px;opacity:.7}
.close{background:var(--g);color:#fff;text-align:center;padding:150px 0 24px}
.close .dots{display:flex;justify-content:center;gap:20px}
.close .dot{width:56px;height:56px;border-color:#fff;margin:0}
.close .dot svg{stroke:var(--g)}.close .dot.on,html:not(.js) .close .dot[data-auto]{background:#fff}
.close h2{margin-top:56px;font-size:clamp(28px,3.9vw,56px)}
.close .badge{margin:40px auto 0}
.close .foot{margin-top:120px}
@media (max-width:820px){
 .line{grid-template-columns:64px 1fr;gap:20px;padding:80px 0}
 .dot{width:64px;height:64px;margin-top:4px}
 .line h2{font-size:23px}
 .xrows{grid-template-columns:1fr}
 .close .dot{width:48px;height:48px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 document.querySelectorAll('.dot').forEach(d=>d.addEventListener('click',()=>d.classList.toggle('on')));
 if(!document.documentElement.classList.contains('js')||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 const io=new IntersectionObserver(es=>{for(const x of es){if(x.isIntersecting){io.unobserve(x.target);
  x.target.querySelectorAll('.dot[data-auto]').forEach((d,i)=>setTimeout(()=>d.classList.add('on'),700+i*450));}}},{threshold:.6});
 document.querySelectorAll('.line,.close .dots').forEach(l=>io.observe(l));
});
"""

CHECK = '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'


def build(k, cur):
    lines = [
        ("ウィジェットの丸を、\nその場でタップ。", "ホーム画面のウィジェットで丸をタップすると、その場でチェック。アプリを開かなくても終えられます。", "white", True),
        ("昨日の残りは、\n持ち越すか、手放すか。", "毎朝、新しい空の1日。終わらなかったものは、持ち越すか手放すかを選べます。", "", False),
        ("付箋も、\nホーム画面に。", "ホーム画面のウィジェットに付箋を。1枚は無料です。", "white", False),
    ]
    rows = ""
    for h, p, bg, auto in lines:
        rows += f"""
<section class="{bg}" style="{'' if bg else 'background:var(--bg)'}">
 <div class="w"><div class="line">
  <button class="dot"{' data-auto="1"' if auto else ''} aria-label="チェック">{CHECK}</button>
  <div data-r><h2>{k.br(h)}</h2><p class="lead">{k.br(p)}</p></div>
 </div></div>
</section>"""
    xl = "".join('<li><a href="%s"><i></i><img src="%s" alt="" loading="lazy"><span><b class="sf">%s</b><span>%s</span></span></a></li>'
                 % (h, ic, n, k.e(l)) for _, n, l, h, ic in k.others_items("threeline"))
    body = f"""
<header class="hero" style="background:var(--bg)">
 {k.nav('threeline')}
 <div class="w row">
  <div data-r>
   <p class="date">12月16日 水曜日</p>
   <h1>3つだけ。<br>それが全部。</h1>
   <p class="lead">今日大事な3つを書いて、ホーム画面でそのままタップして終える。<br>アプリを開かなくても。30個ではなく、3つ。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('main', alt='Threelineの今日の3つ')}
 </div>
</header>
{rows}
<section class="sec" style="background:var(--bg)">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['今日の3行。毎朝、新しい空の1日', 'インタラクティブなSmallウィジェット', '昨日の残りを持ち越すか、手放すか', '付箋1枚', '広告なし・アカウント不要'],
           'Threeline Pro', '¥600',
           ['Medium・Largeウィジェット', '8週間の履歴と連続記録', '朝のリマインダー', '月と年の振り返り', '付箋を何枚でも',
            'リマインダーから選ぶ（ここで終えるとリマインダー側も完了）', 'iCloud同期'],
           '買い切り。サブスクではありません。')}
 </div>
</section>

<section class="sec" style="background:var(--bg);padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec white">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  <ul class="xrows">{xl}</ul>
 </div>
</section>

<section class="close">
 <div class="w">
  <div class="dots">{''.join('<button class="dot" data-auto="1" aria-label="チェック">%s</button>' % CHECK for _ in range(3))}</div>
  <h2>30個ではなく、3つ。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("threeline", cur, body, CSS, JS, theme="#F4F3EE")
