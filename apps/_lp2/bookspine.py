"""Bookspine — 背表紙の棚。読み終えた本が棚に刺さっていく。Figma 44:1652"""
import ast
import os
import re

PAL = ["#5B6B7A", "#D3CCBF", "#C2C7BB", "#C7B9A3", "#A89F86", "#6F7E6A", "#6B5E57", "#A7B4B8", "#B78F7C", "#B9A58A",
       "#4F5A55", "#8E98A6", "#7E6A73", "#8C9A7E", "#9C8576"]


def tiles():
    s = open(os.path.join(os.path.dirname(__file__), "..", "..", "build_index.py"), encoding="utf-8").read()
    return ast.literal_eval(re.search(r"TILE = (\{.*?\n\})", s, re.S).group(1))


def shelf(seed, n, hmin, hmax, cls=""):
    """背表紙の列（高さ・幅・色は決まった乱数）。高さは％で、棚の線に下端をそろえる。"""
    st = [seed]

    def r():
        st[0] = (st[0] * 9301 + 49297) % 233280
        return st[0] / 233280
    out = ""
    for i in range(n):
        w = 22 + int(r() * 30)
        h = hmin + r() * (hmax - hmin)
        c = PAL[int(r() * len(PAL))]
        out += '<i style="flex-grow:%d;height:%.0f%%;background:%s;transition-delay:%.2fs"></i>' % (w, h, c, i * 0.04)
    return '<div class="shelf %s" data-in>%s</div>' % (cls, out)


CSS = """
:root{--bg:#EFEBE4;--ink:#23201A;--p-free:#fff;--p-pro:#3B3833}
.white{background:#fff}
.hero{background:var(--bg);padding-bottom:0}
.hero .row{margin-top:40px;align-items:start}
.hero h1{font-size:clamp(30px,4.3vw,62px)}
.shelf{display:flex;align-items:flex-end;gap:2px;border-bottom:2px solid rgba(35,32,26,.35);height:240px}
.shelf i{display:block;border-radius:2px 2px 0 0;flex-basis:0;transform-origin:bottom;transition:transform .7s cubic-bezier(.3,1.2,.5,1),opacity .4s}
.js .shelf:not(.in) i{transform:translateY(-40px);opacity:0}
.hero .shelf{margin:-150px 20px 0;height:236px;position:relative;z-index:0}
.hero .ph{position:relative;z-index:1}
.pg{display:flex;gap:16px;align-items:center;margin-top:40px}
.track{flex:1;max-width:560px;height:10px;border-radius:5px;background:#E4DED4;overflow:hidden}
.track i{display:block;height:100%;width:54%;background:#5B6B7A;border-radius:5px;transition:width .6s cubic-bezier(.3,.8,.3,1)}
.plus10{margin-top:28px;height:52px;padding:0 26px;border-radius:26px;background:var(--ink);color:#fff;font-weight:700;font-size:18px;border:0;cursor:pointer;font-family:inherit}
.plus10:active{transform:scale(.97)}
.r2{grid-template-columns:minmax(240px,420px) 1fr}
.cropbox{border-radius:40px;overflow:hidden;box-shadow:0 24px 60px -20px rgba(0,0,0,.28);width:100%;max-width:420px}
.cropbox .crop{border-radius:0}
.shelf2{height:290px;max-width:680px;margin-top:56px}
.yr{display:grid;grid-template-columns:repeat(12,1fr);gap:16px;align-items:end;height:240px;max-width:560px;border-bottom:1px solid rgba(35,32,26,.4);margin-top:56px}
.yr i{display:block;transform-origin:bottom;transition:transform .8s cubic-bezier(.3,1.1,.5,1)}
.js .yr:not(.in) i{transform:scaleY(0)}
.yrl{display:grid;grid-template-columns:repeat(12,1fr);gap:16px;max-width:560px;font-size:13px;opacity:.6;text-align:center;margin-top:10px}
.pro{font-size:15px;opacity:.6;margin-top:10px}
.spines{list-style:none;padding:0;margin:48px 0 0;display:flex;align-items:flex-end;gap:3px;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-top:12px;border-bottom:2px solid rgba(35,32,26,.35)}
.spines li{flex:1 0 34px;max-width:38px}
.spines a{display:flex;flex-direction:column;align-items:center;gap:10px;border-radius:3px 3px 0 0;padding:6px 0 12px;text-decoration:none;
 transition:transform .25s}
.spines a:hover{transform:translateY(-10px)}
.spines img{width:28px;height:28px;border-radius:6px}
.spines span{writing-mode:vertical-rl;font-size:14px;font-weight:600}
.close{background:var(--bg);text-align:center;padding:130px 0 24px}
.close h2{font-size:clamp(28px,3.6vw,52px)}
.close .badge{margin:40px auto 0}
.close .shelf{margin:110px 0 0;height:200px}
.close .foot{margin-top:40px}
@media (max-width:820px){
 .hero .shelf{margin:40px 0 0;height:160px}
 .shelf2{height:200px}
 .yr{gap:6px;height:180px}.yrl{gap:6px;font-size:11px}
 .close .shelf{height:140px}
 .r2{grid-template-columns:1fr}.cropbox{justify-self:center;max-width:340px}
 .spines li{flex:0 0 34px}
 .spines span{font-size:12px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 const b=document.querySelector('.plus10'),t=document.querySelector('.track i');let w=54;
 b&&b.addEventListener('click',()=>{w=Math.min(100,w+4);t.style.width=w+'%';});
});
"""


def build(k, cur):
    T = tiles()
    heights = [300, 330, 280, 320, 300, 340, 290, 310, 330, 280, 300, 320, 290, 340, 310, 300, 330, 280, 320, 300, 290, 310, 340, 300, 320, 280, 310, 330, 300]
    sp = "".join('<li style="height:%dpx"><a href="%s" style="background:%s;color:%s;height:100%%"><img src="%s" alt="" loading="lazy"><span class="sf">%s</span></a></li>'
                 % (heights[i % len(heights)], h, T[s][0], T[s][1], ic, n) for i, (s, n, _, h, ic) in enumerate(k.others_items("bookspine")))
    yr = [(88, "#5B6B7A"), (132, "#8C9A7E"), (44, "#B9A58A"), (176, "#7E6A73"), (88, "#A7B4B8"), (132, "#C7B9A3"),
          (220, "#6F7E6A"), (88, "#9C8576"), (132, "#D3CCBF"), (176, "#4F5A55"), (88, "#B78F7C"), (132, "#8E98A6")]
    bars = "".join('<i style="height:%.1f%%;background:%s;transition-delay:%.2fs"></i>' % (h / 220 * 100, c, i * 0.06) for i, (h, c) in enumerate(yr))
    body = f"""
<header class="hero">
 {k.nav('bookspine')}
 <div class="w row">
  <div data-r>
   <h1>いま読んでいる本が、<br>ホーム画面に。</h1>
   <p class="lead">本を1冊入れると、表紙（または背表紙）と進み具合がホーム画面に並びます。<br>ウィジェットを押すだけで、アプリを開かずに読んだぶんを足せます。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('home', alt='Bookspineのウィジェットがあるホーム画面')}
 </div>
 {shelf(7, 35, 66, 100)}
</header>

<section class="sec white">
 <div class="w row rev r2">
  <div data-r>
   <h2>ウィジェットの上で<br>「+10ページ」。</h2>
   <p class="lead">小ウィジェットは無料：いま読んでいる本と、どこまで読んだか。<br>ウィジェットを押すだけで、アプリを開かずに読んだぶんを足せます。</p>
   <div class="pg"><div class="track"><i></i></div></div>
   <button class="plus10">+10ページ</button>
  </div>
  <div class="vis cropbox">{k.crop('home', 0, 79, 600, 800)}</div>
 </div>
</section>

<section class="sec" style="background:var(--bg)">
 <div class="w row">
  <div>
   <h2 data-r>読み終えた本は、<br>棚に刺さっていく。</h2>
   <p class="lead" data-r>読み終えた本は、古い順に棚へ刺さっていきます。<br>表紙が見つからない本は、色と書名の背表紙として描くので、<br>棚に灰色の穴ができません。</p>
   {shelf(23, 17, 78, 100, 'shelf2')}
  </div>
  {k.phone('main', alt='Bookspineの本棚')}
 </div>
</section>

<section class="sec white">
 <div class="w row rev">
  <div>
   <h2 data-r>一年の振り返り。<br>去年以前も。</h2>
   <p class="lead" data-r>月ごとの冊数、読んだページ、一番厚かった本、その年の棚。</p>
   <p class="pro sf">Pro</p>
   <div class="yr" data-in>{bars}</div>
   <div class="yrl sf">{''.join('<span>%d</span>' % m for m in range(1, 13))}</div>
  </div>
  {k.phone('yearreview', alt='一年の振り返り')}
 </div>
</section>

<section class="sec" style="background:var(--bg)">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['冊数は無制限', '小ウィジェット：いま読んでいる本と、どこまで読んだか', 'ウィジェットの上で「+10ページ」', '広告なし・アカウント不要'],
           'Bookspine Pro', '¥1,300',
           ['中ウィジェット：表紙・進捗バー・あと何ページ・今年の冊数', '大ウィジェット：今年の本棚', 'ロック画面ウィジェット・読書目標のウィジェット',
            '「これから読む」棚のウィジェット', '一年の振り返り（去年以前も）', '棚を背表紙で見るか、表紙で見るか・背表紙の色を選ぶ',
            'ほかの読書記録アプリから取り込む（CSV）', 'iCloud同期'],
           '買い切り・サブスクではありません。本のデータはOpen Libraryを使っています。')}
 </div>
</section>

<section class="sec" style="background:var(--bg);padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec white">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  <ul class="spines">{sp}</ul>
 </div>
</section>

<section class="close">
 <div class="w">
  <h2>読み終えた本が、<br>棚に並んでいく。</h2>
  {k.badge(cur['store'])}
 </div>
 <div style="padding:0 20px">{shelf(41, 35, 62, 100)}</div>
 {k.footer(cur)}
</section>
"""
    return k.page("bookspine", cur, body, CSS, JS, theme="#EFEBE4")
