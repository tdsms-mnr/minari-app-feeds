"""Bonewalk — 歩くと、化石が出てくる。Figma 45:1522（方眼紙から下へ地層が重なる・左端に歩数の目盛り）"""

WAVE = ('<svg class="wave" viewBox="0 0 1440 43" preserveAspectRatio="none" aria-hidden="true"><path fill="%s" d="M0 13C120-4.3 240-4.3 360 13'
        'S600 30.3 720 13 960-4.3 1080 13 1320 30.3 1440 13V43H0Z"/></svg>')

CSS = """
:root{--bg:#F3EBDD;--ink:#2B2522;--chip:#F6EEDF}
.grid{background-color:#F3EBDD;background-image:linear-gradient(rgba(43,37,34,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(43,37,34,.07) 1px,transparent 1px);background-size:40px 40px}
.layer{position:relative}
.layer .wave{position:absolute;left:0;top:-30px;width:100%;height:43px;display:block}
.layer .steps{position:absolute;left:24px;top:60px;font-size:13px;opacity:.6}
.lt{color:#F6EEDF}
.hard{border:3px solid #2B2522;box-shadow:6px 6px 0 #2B2522}
.ph.hard{background:#2B2522}
.hero .w{display:grid;grid-template-columns:1fr 400px;gap:80px;align-items:center;min-height:1000px;padding-bottom:60px}
.hero h1{font-size:clamp(34px,4.6vw,66px)}
.hero .lead{opacity:.85}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{background:#F6EEDF;border:1px solid #2B2522;border-radius:19px;padding:5px 16px;font-size:15px}
.kick{font-size:24px;opacity:.75;margin:0 0 8px}
.bones{display:grid;grid-template-columns:repeat(6,180px);justify-content:space-between;margin-top:80px}
.bone{background:#F6EEDF;border:3px solid #2B2522;box-shadow:6px 6px 0 #2B2522;border-radius:22px;padding:13px 13px 12px;text-align:center;font-weight:700;font-size:20px}
.bone i{display:block;height:140px;border-radius:14px;background:var(--c);margin-bottom:12px}
.bone.empty i{border:2px dashed rgba(43,37,34,.35);background:#F6EEDF}
.js .bone:not(.empty) i{transform:scale(.2);opacity:0;transition:transform .6s cubic-bezier(.3,1.5,.5,1),opacity .4s}
.js .bones.in .bone i{transform:none;opacity:1}
.count{text-align:right;font-size:18px;opacity:.7;margin-top:30px}
.sites{display:flex;flex-wrap:wrap;gap:24px;margin-top:44px}
.sites div{background:#F6EEDF;color:#2B2522;border:3px solid #2B2522;box-shadow:6px 6px 0 #2B2522;border-radius:20px;padding:14px 22px;min-width:266px}
.sites b{display:block;font-size:22px}.sites span{font-size:15px;opacity:.7}
.row{grid-template-columns:1fr 380px}.row.rev{grid-template-columns:380px 1fr}
.price .pcard{border:0}
.price .pp{font-size:22px}
.buy{background:#F6EEDF;color:#2B2522;border-radius:28px;padding:30px 40px;margin-top:24px}
.buy b{font-size:20px}.buy p{margin:8px 0 0;font-size:15px;opacity:.8}
.terms a{color:inherit}
.closing{text-align:center;padding:180px 0 30px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin-top:40px}
.closing .foot{margin-top:200px}
.xa-chips a{border:1px solid #2B2522;color:#2B2522}
@media (prefers-reduced-motion:reduce){.js .bone:not(.empty) i{transition:none;transform:none;opacity:1}}
@media (max-width:820px){
 .hero .w{grid-template-columns:1fr;gap:48px;min-height:0;padding-top:20px}
 .hero .ph{width:min(72vw,320px);justify-self:center}
 .layer .steps{top:24px;left:16px}
 .kick{font-size:17px}
 .bones{grid-template-columns:repeat(3,1fr);gap:22px 16px;margin-top:48px}
 .bone{font-size:15px;padding:8px 8px 8px;border-radius:16px}
 .bone i{height:80px;border-radius:10px;margin-bottom:6px}
 .row,.row.rev{grid-template-columns:1fr}
 .sites div{min-width:0;flex:1 1 100%}
 .phead{flex-direction:column;align-items:flex-start;gap:6px}
 .buy{padding:24px}
}
"""


def build(k, cur):
    def layer(bg, steps, light, extra_cls=""):
        return ('class="layer sec %s %s" style="background:%s"' % ("lt" if light else "", extra_cls, bg),
                WAVE % bg, '<span class="steps sf">%s</span>' % steps)
    bones = "".join('<div class="bone%s"><i style="--c:%s;transition-delay:%.2fs"></i>%s</div>'
                    % ("" if c else " empty", c or "", i * 0.2, n)
                    for i, (n, c) in enumerate([("頭", "#C9785A"), ("首", "#9FB08A"), ("胴", "#E9CFA4"),
                                                ("前あし", None), ("後ろあし", None), ("尾", None)]))
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    buy = ('<div class="buy"><b>発掘地を買い切りで足す</b><p>モリソン層（アメリカ）・手取層群（福井）・熱河層群（中国）・ケムケム層群（モロッコ）・'
           'ダイナソーパーク層（カナダ）はそれぞれ買い切り。5つまとめたセット（¥2,500）もあります。</p></div>')
    price = k.price(['同時に2か所を掘る（歩数が2か所に入ります）', '今週の特別な標本（幼体・卵など。週2万歩で1つ）', '中とロック画面のウィジェット', '毎月 道具2つ', '歩いた日のカレンダー'],
                    '探検隊', '月額¥800・年額¥4,500', ['同時に3か所を掘る', '毎月 道具5つ', '毎月 発掘地を1つ開ける', '博物館の模様替え', '調査隊のすべて'],
                    free_title='調査隊', free_price='月額¥500・年額¥3,000', extra=buy + terms)
    L = {}
    for key, bg, st, lt in (("b", "#E9CFA4", "2,000歩", False), ("r", "#C9785A", "4,000歩", True), ("g", "#9FB08A", "6,000歩", False),
                            ("p", "#7E6878", "8,000歩", True), ("d", "#4E4441", "10,000歩", True), ("x", "#3A3331", "12,000歩", True)):
        L[key] = layer(bg, st, lt)
    ph = lambda n, a: k.phone(n, cls="hard", alt=a)
    body = f"""
<header class="grid hero">
 {k.nav('dinosaur')}
 <div class="w">
  <div data-r>
   <h1>歩くと、<br>化石が出てくる。</h1>
   <p class="lead">歩いた歩数で、本当にある発掘地を掘ります。骨が6つそろうと恐竜の骨格が組み上がり、あなたの博物館に並びます。</p>
   <ul class="tags"><li>広告なし</li><li>歩数は端末の外に送らない</li><li>アカウント不要</li></ul>
   {k.badge(cur['store'])}
  </div>
  {ph('s1', 'Bonewalkの発掘の画面')}
 </div>
</header>

<section {L['b'][0]}>
 {L['b'][1]}{L['b'][2]}
 <div class="w">
  <p class="kick" data-r>頭・首・胴・前あし・後ろあし・尾。</p>
  <h2 data-r>6つの骨で、ひとつの骨格。</h2>
  <div class="bones" data-in>{bones}</div>
  <p class="count sf">3 / 6</p>
 </div>
</section>

<section {L['r'][0]}>
 {L['r'][1]}{L['r'][2]}
 <div class="w row">
  <div data-r>
   <h2>本当にある<br>発掘地を掘る。</h2>
   <p class="lead" style="opacity:.92">ヘルクリーク層（アメリカ）とゴビ砂漠（モンゴル）は無料です。発掘地ごとに、そこで実際に見つかった恐竜が出てきます。小さな恐竜は2〜3日、大きな恐竜は1〜2週間ほど。</p>
   <div class="sites"><div><b>ヘルクリーク層</b><span>アメリカ・無料</span></div><div><b>ゴビ砂漠</b><span>モンゴル・無料</span></div></div>
  </div>
  {ph('s2', '発掘地の一覧の画面')}
 </div>
</section>

<section {L['g'][0]}>
 {L['g'][1]}{L['g'][2]}
 <div class="w row rev">
  <div data-r>
   <h2>骨が6つそろうと、<br>骨格になる。</h2>
   <p class="lead" style="opacity:.85">6つの骨が出そろうと、骨格が組み上がります。刷毛は次の骨までの歩数を半分に。つるはしは次の骨をその場で1本出します。</p>
  </div>
  {ph('s3', '組み上がった骨格の画面')}
 </div>
</section>

<section {L['p'][0]}>
 {L['p'][1]}{L['p'][2]}
 <div class="w row">
  <div data-r>
   <h2>掘ったものは、<br>博物館に並ぶ。</h2>
   <p class="lead" style="opacity:.92">時代・全長・見つかった年、解説と見どころ、人とくらべた大きさ、掘った日数と歩数が見られます。解説はすべて出典で確かめたものです。</p>
  </div>
  {ph('s4', '博物館の画面')}
 </div>
</section>

<section {L['d'][0]}>
 {L['d'][1]}{L['d'][2]}
 <div class="w" style="--p-free:#F6EEDF;--p-free-ink:#2B2522;--p-pro:#2B2522;--p-pro-ink:#F6EEDF">
  <h2 class="h3">料金のこと</h2>
  {price}
  <div style="margin-top:100px">{k.faq_block(cur)}</div>
 </div>
</section>

<section {L['x'][0]}>
 {L['x'][1]}{L['x'][2]}
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  {k.others('dinosaur', 'chips')}
 </div>
</section>

<section class="grid closing layer">
 {WAVE % '#F3EBDD'}
 <div class="w" data-r>
  <h2>今日の一歩から、<br>掘りはじめる。</h2>
  {k.badge(cur['store'])}
 </div>
 {k.footer(cur)}
</section>
"""
    return k.page("dinosaur", cur, body, CSS + "\n.d-faq{}\n.lt .faq{--rule:rgba(246,238,223,.2)}", theme="#F3EBDD")
