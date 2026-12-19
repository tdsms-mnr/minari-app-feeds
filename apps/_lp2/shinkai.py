"""Stilldeep — 本当にある深海で、生き物を飼う。Figma 44:2839（下へ行くほど深くなる・右端に水深の目盛り）"""

CSS = """
:root{--bg:#040D13;--ink:#D9CFC4;--p-free:#163545;--p-pro:#22485A;--p-pro-ink:#D9CFC4;--rule:rgba(217,207,196,.18)}
html{background:#040D13}
body{background:linear-gradient(#2A5F6E 0,#123446 35%,#040D13 100%)}
.depth{position:absolute;top:0;right:28px;width:60px;height:100%;pointer-events:none;z-index:0}
.depth .ax{position:absolute;top:150px;bottom:0;left:40px;width:1px;background:rgba(217,207,196,.3)}
.depth .tk{position:absolute;top:150px;bottom:0;left:18px;width:22px;
 background:repeating-linear-gradient(transparent 0 249px,rgba(217,207,196,.55) 249px 250px),
 repeating-linear-gradient(90deg,transparent 0 12px,transparent 12px);}
.depth .tk2{position:absolute;top:150px;bottom:0;left:30px;width:10px;background:repeating-linear-gradient(transparent 0 39px,rgba(217,207,196,.3) 39px 40px)}
.depth b{position:absolute;top:110px;left:14px;font-size:13px;opacity:.6;font-weight:500}
main{position:relative}
.dot{position:absolute;right:42px;top:134px;width:12px;height:12px;border-radius:50%;background:#E58F6B;z-index:1}
.js .dot{transform:scale(0);transition:transform .6s cubic-bezier(.3,1.6,.5,1)}
.js .in>.dot,.js .dot.in{transform:none}
section,header{position:relative}
.hero .w{display:grid;grid-template-columns:1fr 400px;gap:80px;align-items:center;min-height:1000px;padding-bottom:60px}
.hero h1{font-size:clamp(34px,4.4vw,64px)}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{border:1px solid rgba(217,207,196,.35);border-radius:19px;padding:5px 16px;font-size:15px;opacity:.85}
.lead{opacity:.75}
.hero .lead{opacity:.8}
.calm{padding:200px 0 160px}
.calm .lead{max-width:none}
.areas{list-style:none;margin:40px 0 0;padding:0;max-width:560px;border-top:1px solid rgba(217,207,196,.25)}
.areas li{display:flex;gap:34px;align-items:baseline;padding:22px 0;border-bottom:1px solid rgba(217,207,196,.25);font-size:22px;font-weight:700}
.areas em{font-style:normal;color:#E58F6B;font-size:16px;font-weight:600}
.js .areas li{opacity:0;transform:translateX(-16px);transition:opacity .6s,transform .6s}
.js .areas.in li{opacity:1;transform:none}
.lamp{position:relative;justify-self:center;width:400px;max-width:100%}
.lamp::before{content:"";position:absolute;left:-140px;right:-140px;top:0;bottom:-10px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(232,217,176,.22),rgba(232,217,176,0));z-index:0}
.js .lamp::before{opacity:0;transform:scale(.6);transition:opacity 1.6s ease,transform 1.6s ease}
.js .lamp.in::before{opacity:1;transform:none}
.lamp .ph{position:relative;z-index:1}
.row{grid-template-columns:1fr 400px}
.row.rev{grid-template-columns:400px 1fr}
.price .pp{font-size:22px}
.pnote2{font-size:13px;opacity:.6;margin:12px 0 0}
.areabuy{display:grid;grid-template-columns:1fr auto;gap:8px 40px;background:#163545;border-radius:28px;padding:30px 40px;margin-top:24px}
.areabuy b{font-size:20px}.areabuy em{font-style:normal;font-weight:700;font-size:26px;grid-row:span 2;align-self:start}
.areabuy span{font-size:15px;opacity:.8}
.terms a{color:inherit}
.xl{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:0 48px}
.xl a{display:flex;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid rgba(217,207,196,.12);text-decoration:none;font-size:17px;font-weight:600}
.xl img{width:40px;height:40px;border-radius:9px}
.closing{text-align:center;padding:200px 0 30px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin-top:40px}
.closing .foot{margin-top:200px}
@media (prefers-reduced-motion:reduce){.js .dot,.js .areas li,.js .lamp::before{transition:none;transform:none;opacity:1}}
@media (max-width:820px){
 .depth,.dot{display:none}
 .hero .w{grid-template-columns:1fr;gap:48px;min-height:0;padding-top:20px}
 .hero .ph{width:min(72vw,320px);justify-self:center}
 .row,.row.rev{grid-template-columns:1fr}
 .calm{padding:110px 0 90px}
 .areas li{font-size:18px;gap:20px}
 .lamp{width:min(72vw,320px)}
 .lamp::before{left:-40px;right:-40px}
 section{overflow-x:clip}
 .phead{flex-direction:column;align-items:flex-start;gap:6px}
 .areabuy{grid-template-columns:1fr;padding:24px}
 .areabuy em{grid-row:auto}
 .xl{grid-template-columns:1fr 1fr;gap:0 20px}
 .xl a{font-size:14px;gap:10px}.xl img{width:32px;height:32px}
}
"""


def build(k, cur):
    xl = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy" width="40" height="40"><span class="sf">%s</span></a></li>'
                 % (h, i, n) for _, n, _, h, i in k.others_items("shinkai"))
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    areabuy = ('<div class="areabuy"><b>エリアを買い切りで足す</b><em>各¥600</em>'
               '<span>ほかのエリアはそれぞれ買い切り。7つをまとめたセットもあります。エリアを1つ追加すると、ホーム画面のウィジェットも使えます。</span></div>')
    price = k.price(['留守のあいだの記録（閉じているあいだに来た生き物を写真に）', '中・大・ロック画面のウィジェット', '毎月、赤い灯りとベイトカメラが1回分ずつ'],
                    '船長', '月額¥800・年額¥4,500',
                    ['8つのエリアにいつでも潜れる', '観測の記録帳', '毎月、赤い灯り3回分とベイトカメラ2回分', '観測員でできることもすべて'],
                    pro_note='年額は1週間無料で試せます。', free_title='観測員', free_price='月額¥500・年額¥3,000', extra=areabuy + terms)
    # 無料側のカードにも同じ注記（Figma どおり）
    price = price.replace('</ul></div><div class="pcard pro">', '</ul><p class="pnote">年額は1週間無料で試せます。</p></div><div class="pcard pro">', 1)
    areas = "".join('<li><em class="sf">%02d</em>%s</li>' % (i + 1, n) for i, n in
                    enumerate(["モントレー海底谷の鯨の骨", "東太平洋海膨の熱水の噴き出し口", "メキシコ湾の冷たい湧き水"]))
    dot = '<i class="dot" data-in></i>'
    body = f"""
<div class="depth" aria-hidden="true"><b>水深</b><i class="ax"></i><i class="tk"></i><i class="tk2"></i></div>
<main>
<header class="hero">
 {dot}
 {k.nav('shinkai')}
 <div class="w">
  <div data-r>
   <h1>本当にある深海で、<br>生き物を飼う。</h1>
   <p class="lead">鯨の骨、熱水の噴き出し口、沈没船。実在する8つの深海で、本当に暮らしている生き物を見守ります。</p>
   <ul class="tags"><li>広告なし</li><li>ガチャなし</li><li>何も死なない</li></ul>
   {k.badge(cur['store'])}
  </div>
  {k.phone('home', alt='Stilldeepの深海の画面')}
 </div>
</header>

<section class="calm">
 {dot}
 <div class="w" data-r>
  <h2>留守にしても、<br>おなかをすかせない。</h2>
  <p class="lead">広告も、急かすタイマーも、ガチャもありません。</p>
 </div>
</section>

<section class="sec">
 {dot}
 <div class="w row">
  <div data-r>
   <h2>はじめのエリアは、<br>3つから1つ。</h2>
   <p class="lead">1匹を担当に選んで名前を付けます。日がたつと、実際の順番どおりに新しい住人がやって来ます。</p>
   <ol class="areas" data-in>{areas}</ol>
  </div>
  {k.phone('seas', alt='はじめのエリアを選ぶ画面')}
 </div>
</section>

<section class="sec">
 {dot}
 <div class="w row rev">
  <div data-r>
   <h2>灯りで、<br>照らす。</h2>
   <p class="lead">指でなぞって住人を照らすと、ふだんのしぐさが見られます。しぐさはすべて実際に観察されたものです。毎日会いに来ると、担当の子と仲よくなります。</p>
  </div>
  <div class="lamp" data-in>{k.phone('dumbo', alt='灯りで住人を照らす画面')}</div>
 </div>
</section>

<section class="sec">
 {dot}
 <div class="w row">
  <div data-r>
   <h2>日誌に<br>残す。</h2>
   <p class="lead">見つけたものは、実際の観察にもとづく短い解説といっしょに日誌に残ります。いまの海は観察カードにして残せます。</p>
  </div>
  {k.phone('journal', alt='日誌の画面')}
 </div>
</section>

<section class="sec">
 {dot}
 <div class="w row rev">
  <div data-r>
   <h2>調査を終えると、<br>次のエリアへ。</h2>
   <p class="lead">住人、担当の子のしぐさ、訪問者。エリアの生き物をすべて日誌に残すと調査完了です。次のエリアを1つ、無料で選べます（マリアナ海溝とデビッドソン海山は除きます）。</p>
  </div>
  {k.phone('vent', alt='熱水の噴き出し口のエリア')}
 </div>
</section>

<section class="sec">
 {dot}
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {price}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  <ul class="xl">{xl}</ul>
 </div>
</section>

<section class="closing">
 <i class="dot" data-in style="top:134px"></i>
 <div class="w" data-r>
  <h2>本当にある深海で、<br>生き物を飼う。</h2>
  {k.badge(cur['store'])}
 </div>
 {k.footer(cur)}
</section>
</main>
"""
    body = body.replace('<div class="depth"', '<div class="depth"', 1)
    return k.page("shinkai", cur, body, CSS + "\nbody{position:relative}", theme="#2A5F6E")
