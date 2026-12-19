"""Bogday — 食虫植物を、窓辺で育てる。Figma 44:1432（窓辺の棚に画面が鉢のように立つ）"""

CSS = """
:root{--bg:#EEF1E8;--ink:#2A3A30;--p-free:#E2E8D8;--p-pro:#33463A;--chip:#fff}
.l{background:#EEF1E8}.d{background:#E5EAdd}
.shelf{position:relative;padding-bottom:90px}
.shelf::before{content:"";position:absolute;left:0;right:0;bottom:72px;height:18px;background:#C8B79C;z-index:1}
.shelf::after{content:"";position:absolute;left:0;right:0;bottom:26px;height:46px;background:#DCD6C6}
.shelf .ph{position:relative;z-index:2;align-self:end;margin-bottom:0;box-shadow:0 18px 40px -24px rgba(42,58,48,.45)}
.hero{padding-top:0}
.hero .w{display:grid;grid-template-columns:1fr 400px;gap:80px;align-items:end;min-height:940px}
.hero .txt{align-self:center;padding-bottom:120px}
.hero h1{font-size:clamp(34px,4.4vw,64px)}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{background:#DFE5D5;border-radius:19px;padding:5px 16px;font-size:15px}
.hero .badge{margin-top:42px}
.care{display:flex;gap:38px;margin-top:64px}
.care div{text-align:center;font-weight:700;font-size:20px}
.care i{display:grid;place-items:center;width:132px;height:132px;border-radius:50%;margin-bottom:20px;position:relative}
.care i::after{content:"";width:40px;height:40px;border-radius:50%;background:var(--c)}
.care i::before{content:"";position:absolute;inset:0;border-radius:50%;background:var(--c);opacity:.28}
.js .care i::before{transform:scale(.3);opacity:0;transition:transform 1s cubic-bezier(.2,.8,.2,1),opacity 1s}
.js .care.in i::before{transform:none;opacity:.28}
.r460{grid-template-columns:1fr 460px}
.care2{max-width:460px;justify-self:end;width:100%}
.care2 .crop{border-radius:36px;box-shadow:0 24px 60px -24px rgba(42,58,48,.35)}
.s3 .w{display:grid;grid-template-columns:1fr 400px;gap:80px;align-items:end;min-height:920px}
.s3 .txt{align-self:center;padding-bottom:120px}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:52px}
.three h2{font-size:clamp(26px,2.5vw,36px)}
.three .lead{font-size:17px;margin-top:20px}
.three .col{display:flex;flex-direction:column}
.three .ph{width:380px;max-width:100%;margin:auto auto 0;padding:0}
.three .lead{min-height:7.5em}
.three .phw{margin-top:auto;padding-top:60px;display:flex;justify-content:center}
.price .pcard.free .phead .pp,.price .pcard.pro .phead .pp{font-size:22px}
.once{display:grid;grid-template-columns:auto 1fr auto;gap:40px;align-items:center;background:#E2E8D8;border-radius:28px;padding:28px 40px;margin-top:24px}
.once b{font-size:20px}.once span{font-size:18px;opacity:.85}.once em{font-style:normal;font-weight:700;font-size:26px}
.terms a{color:inherit}
.closing{text-align:center;padding-top:220px}
.closing .badge{margin-top:40px}
.closing .w{padding-bottom:240px}
.ledge{height:64px;background:linear-gradient(#C8B79C 0 18px,#DCD6C6 18px 64px)}
.closing .foot{padding-top:20px}
.xsec{padding-top:40px;padding-bottom:110px}
@media (prefers-reduced-motion:reduce){.js .care i::before{transition:none;transform:none;opacity:.28}}
@media (max-width:820px){
 .hero .w,.s3 .w{grid-template-columns:1fr;gap:40px;min-height:0;padding-top:20px}
 .hero .txt,.s3 .txt{padding-bottom:0}
 .shelf .ph{width:min(72vw,320px);justify-self:center}
 .care{gap:16px}.care i{width:92px;height:92px}.care div{font-size:16px}
 .care2{justify-self:center}
 .three{grid-template-columns:1fr;gap:96px}
 .three .lead{min-height:0}
 .three .phw{margin-top:32px;position:relative;padding-bottom:64px}
 .three .phw::before{content:"";position:absolute;left:-24px;right:-24px;bottom:46px;height:18px;background:#C8B79C;z-index:1}
 .three .phw::after{content:"";position:absolute;left:-24px;right:-24px;bottom:0;height:46px;background:#DCD6C6}
 .three .ph{width:min(72vw,320px);position:relative;z-index:2}
 .s4.shelf::before,.s4.shelf::after{display:none}
 .s4.shelf{padding-bottom:40px}
 .once{grid-template-columns:1fr;gap:6px;padding:24px}
 .r460{grid-template-columns:1fr}
 .phead{flex-direction:column;align-items:flex-start;gap:6px}
}
"""


def build(k, cur):
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    once = '<div class="once"><b>買い切り</b><span>ハエトリグサの品種棚：名前の付いた品種6つ</span><em>¥600</em></div>'
    care = "".join('<div><i style="--c:%s;"></i>%s</div>' % (c, n) for n, c in (("水やり", "#8FB3C4"), ("日なた", "#D9B860"), ("腰水", "#B5704F")))
    cols = [("植物が、<br>日記を書く。", "性格は5つ、口調もそれぞれ。植物がその日のことを書いた日記を読めます。", "s3", "植物の日記の画面"),
            ("冬は、<br>本当に眠る。", "季節は、住んでいる半球の本物の暦どおりに進みます。ハエトリグサとサラセニアは冬に眠り、ムシトリスミレは冬の葉に替わります。", "s4", "冬の窓辺の画面"),
            ("交配して、<br>自分の株を育てる。", "2つの株を交配して、実生を育てます。植物と、訪ねてくる生きものの図鑑を埋めていきます。", "s5", "交配の画面")]
    three = "".join('<div class="col" data-r style="transition-delay:%.2fs"><h2>%s</h2><p class="lead">%s</p><div class="phw">%s</div></div>'
                    % (i * 0.15, h, k.e(p), k.phone(n, alt=a)) for i, (h, p, n, a) in enumerate(cols))
    body = f"""
<header class="l hero shelf">
 {k.nav('bogday')}
 <div class="w">
  <div class="txt" data-r>
   <h1>食虫植物を、<br>窓辺で育てる。</h1>
   <p class="lead">ハエトリグサやサラセニア、ムシトリスミレを窓辺で。世話は1日1回、虫はひとりでにやってきます。</p>
   <ul class="tags"><li>広告なし</li><li>植物は枯れない</li><li>本物の季節</li></ul>
   {k.badge(cur['store'])}
  </div>
  {k.phone('s2', alt='Bogdayの窓辺の画面')}
 </div>
</header>

<section class="sec d">
 <div class="w row r460">
  <div data-r>
   <h2>水やり・日なた・腰水。<br>1日1回だけ。</h2>
   <div class="care" data-in>{care}</div>
  </div>
  <div class="care2">{k.crop('s2', 0, 783, 600, 861)}</div>
 </div>
</section>

<section class="l s3 shelf">
 <div class="w">
  <div class="txt" data-r>
   <h2>虫は、<br>ひとりでにやってくる。</h2>
   <p class="lead">アリ・ハエ・クモ・コバエをつかまえる様子を眺めます。<br>最初は1鉢から。7日ごとに鉢が届きます。</p>
  </div>
  {k.phone('s1', alt='ハエトリグサが虫をつかまえる画面')}
 </div>
</section>

<section class="d s4 shelf" style="padding-top:120px">
 <div class="w three">{three}</div>
</section>

<section class="sec l">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['道具と虫の種類が増える', '交配の枠2', '今週のめずらしい生きもの', '中とロック画面のウィジェット', '日記と株のカードの書き出し'],
           '温室の主', '月額¥800・年額¥5,000',
           ['栽培家のぜんぶ', 'ウツボカズラの温室', '交配の枠3', '毎月、品種の苗を1つ選んで迎える', '窓辺の模様替え（10か所・夏と冬）'],
           free_title='栽培家', free_price='月額¥600・年額¥4,000', extra=once + terms)}
 </div>
</section>

<section class="sec l" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="l xsec">
 <div class="w">
  <h2 class="h3" style="font-size:28px">ほかのアプリ</h2>
  {k.others('bogday', 'chips')}
 </div>
</section>

<section class="d closing">
 <div class="w" data-r>
  <h2>世話は1日1回。<br>窓辺に、ひと鉢。</h2>
  {k.badge(cur['store'])}
 </div>
 <div class="ledge"></div>
 {k.footer(cur)}
</section>
"""
    return k.page("bogday", cur, body, CSS, theme="#EEF1E8")
