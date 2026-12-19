"""Whichbloom — 今日の花粉を、植物ごとに。Figma 44:4769（植物の名前ごとの大きな行に、アプリと同じ4段の目盛り）"""

CSS = """
html{background:#D4E3EE}
:root{--bg:#F7F4EC;--ink:#2B2F2A;--chip:#ECE9E1}
.sky{background:#D4E3EE}.cream{background:#F7F4EC}
.hero .w{display:grid;grid-template-columns:1fr 400px;gap:80px;align-items:center;min-height:960px;padding-bottom:40px}
.hero h1{font-size:clamp(34px,4.6vw,66px)}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{background:#C3D6E3;border-radius:19px;padding:5px 16px;font-size:15px}
.plants{max-width:1000px;margin:80px auto 0}
.plants .k{font-size:30px;font-weight:700;opacity:.55;margin:0 0 6px}
.prow{display:grid;grid-template-columns:1fr auto 130px;align-items:center;gap:40px;padding:18px 0;border-bottom:1px solid rgba(43,47,42,.1)}
.prow .n{font-size:64px;font-weight:700;line-height:1.3;display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.prow.hot .n{color:#A65A45}
.pill{font-size:24px;background:#F2DCD6;color:#A65A45;border-radius:64px;padding:6px 26px;line-height:1.6}
.meter{display:flex;gap:13px}
.meter i{width:35px;height:15px;border-radius:35px;background:#DCDAD2}
.meter i.on{background:#6E8A5E}
.js .meter i.on{background:#DCDAD2;transition:background .4s}
.js .in .meter i.on{background:#6E8A5E}
.prow .lv{font-size:32px;opacity:.6;font-weight:500}
.seg{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;padding:6px;background:#E4ECF1;border-radius:20px;max-width:560px;margin-top:44px}
.seg span{text-align:center;font-size:19px;padding:10px 0;border-radius:16px}
.seg .on{background:#2B2F2A;color:#fff}
.js .seg .on{background:transparent;color:inherit;transition:background .5s .3s,color .5s .3s}
.js .seg.in .on{background:#2B2F2A;color:#fff}
.sym{display:flex;flex-wrap:wrap;gap:12px 10px;margin-top:26px;max-width:560px}
.sym span{background:#ECE9E1;border-radius:23px;padding:8px 22px;font-size:18px}
.sym .on{background:#6E8A5E;color:#fff}
.bars{margin-top:60px;max-width:580px}
.bars div{display:grid;grid-template-columns:200px 1fr;gap:0;align-items:center;margin-bottom:40px;position:relative}
.bars b{font-size:28px}
.bars .hi{color:#A65A45}
.bars i{display:block;height:12px;background:#DCDAD2;position:relative}
.bars i em{position:absolute;left:0;top:0;bottom:0;background:#A65A45;width:var(--w)}
.js .bars i em{width:0;transition:width 1.2s cubic-bezier(.3,.7,.2,1)}
.js .bars.in i em{width:var(--w)}
.bars small{position:absolute;right:0;top:44px;font-size:15px;opacity:.6}
.sub{background:#2F3A2C;color:#fff;border-radius:28px;padding:40px 48px;margin-top:48px}
.sub .phead{font-size:22px}.sub ul{list-style:none;padding:0;margin:22px 0 0;font-size:17px;line-height:1.9;opacity:.9}
.sub .pnote{font-size:14px}
.terms a{color:inherit}
.xsec{padding-top:40px;padding-bottom:110px}
.closing{text-align:center;padding:180px 0 30px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin-top:40px}
.closing .foot{margin-top:180px}
@media (prefers-reduced-motion:reduce){.js .meter i.on{background:#6E8A5E;transition:none}.js .seg .on{background:#2B2F2A;color:#fff;transition:none}.js .bars i em{width:var(--w);transition:none}}
@media (max-width:820px){
 .hero .w{grid-template-columns:1fr;gap:48px;min-height:0;padding-top:20px}
 .hero .ph{width:min(72vw,320px);justify-self:center}
 .plants{margin-top:48px}
 .plants .k{font-size:20px}
 .prow{grid-template-columns:1fr auto;gap:8px 16px}
 .prow .n{font-size:40px;grid-column:1/-1;gap:12px}
 .pill{font-size:16px;padding:4px 16px}
 .meter{gap:8px}.meter i{width:28px;height:12px}
 .prow .lv{font-size:20px}
 .seg span{font-size:16px}
 .sym span{font-size:15px;padding:6px 16px}
 .bars div{grid-template-columns:100px 1fr}
 .bars b{font-size:22px}
 .sub{padding:28px 24px}
 .sub .phead{flex-direction:column;align-items:flex-start;gap:6px}
}
"""


def build(k, cur):
    def meter(n):
        return '<span class="meter">%s</span>' % "".join('<i class="%s" style="transition-delay:%.2fs"></i>' % ("on" if j < n else "", j * 0.18) for j in range(4))
    rows = ('<div class="prow hot"><span class="n">ヒノキ<span class="pill">あなたに効く</span></span>%s<span class="lv">多い</span></div>'
            '<div class="prow"><span class="n">スギ</span>%s<span class="lv">少ない</span></div>'
            '<div class="prow"><span class="n">イネ科</span>%s<span class="lv">少ない</span></div>') % (meter(3), meter(1), meter(1))
    seg = "".join('<span class="%s">%s</span>' % ("on" if s == "つらい" else "", s) for s in ["なし", "少し", "つらい", "とても"])
    sym = "".join('<span class="%s">%s</span>' % ("on" if s in ("くしゃみ", "鼻水") else "", s) for s in ["くしゃみ", "目のかゆみ", "鼻づまり", "鼻水", "薬を飲んだ"])
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    sub = ('<div class="sub"><div class="phead"><b>月額または年額</b><b class="pp">月額¥600・年額¥4,000</b></div><ul>%s</ul><p class="pnote">はじめての方は7日間無料。</p></div>'
           % "".join("<li>%s</li>" % x for x in ["自分に効く植物が分かる", "効く植物が多い日の前の晩に知らせる",
                                                 "ホーム画面とロック画面のウィジェット（植物の名前で出ます）", "街の単位（約10km）ではなく、約1km単位の花粉"]))
    body = f"""
<header class="sky hero">
 {k.nav('whichbloom')}
 <div class="w">
  <div data-r>
   <h1>今日の花粉を、<br>植物ごとに。</h1>
   <p class="lead">スギ・ヒノキ・イネ科と植物ごとに出す花粉予報です。近くに観測所がなくても、いる場所の値が出ます。</p>
   <ul class="tags"><li>広告なし</li><li>記録はiPhoneの中だけ</li><li>7日間無料で試せる</li></ul>
   {k.badge(cur['store'])}
  </div>
  {k.phone('s1', alt='Whichbloomの今日の花粉の画面')}
 </div>
</header>

<section class="sec cream">
 <div class="w">
  <h2 data-r>ひとつの数字ではなく、<br>植物の名前で。</h2>
  <div class="plants" data-in><p class="k">ヒノキが多い日</p>{rows}</div>
 </div>
</section>

<section class="sec sky">
 <div class="w row">
  <div data-r>
   <h2>つらさは、<br>2タップで残す。</h2>
   <p class="lead">くしゃみ・目のかゆみ・鼻づまり・鼻水・薬を飲んだ。つらかった時期は花粉カレンダーで振り返れます。</p>
   <div class="seg" data-in>{seg}</div>
   <div class="sym">{sym}</div>
  </div>
  {k.phone('s2', alt='つらさを残す画面')}
 </div>
</section>

<section class="sec cream">
 <div class="w row rev">
  <div data-r>
   <h2>自分に効く植物が<br>分かる。</h2>
   <p class="lead">1週間ほどで、つらかった日と花粉を重ねて、どの植物が自分に効いていそうかが分かります。出す植物は候補で、診断ではありません。</p>
   <div class="bars" data-in>
    <div><b class="hi">ヒノキ</b><i><em style="--w:67%"></em></i><small>強い</small></div>
    <div><b>スギ</b><i><em style="--w:4%"></em></i><small>弱い</small></div>
   </div>
  </div>
  {k.phone('s3', alt='自分に効く植物の画面')}
 </div>
</section>

<section class="sec sky">
 <div class="w row">
  <div data-r>
   <h2>前の晩に、<br>知らせる。</h2>
   <p class="lead">効く植物が多い日は、前の晩に知らせます。ホーム画面とロック画面のウィジェットにも、植物の名前で出ます。</p>
  </div>
  {k.phone('s4', alt='お知らせの設定画面')}
 </div>
</section>

<section class="sec cream">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {sub}
  {terms}
 </div>
</section>

<section class="sec cream" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="cream xsec">
 <div class="w">
  <h2 class="h3" style="font-size:28px">ほかのアプリ</h2>
  {k.others('whichbloom', 'chips')}
 </div>
</section>

<section class="sky closing">
 <div class="w" data-r>
  <h2>今日の花粉を、<br>植物の名前で。</h2>
  {k.badge(cur['store'])}
 </div>
 {k.footer(cur)}
</section>
"""
    return k.page("whichbloom", cur, body, CSS, theme="#D4E3EE")
