"""ClassicalLog — シーズンの発売日は、逃すと次が1年後です。Figma 44:1985
生成りの紙の「本日のプログラム」。第1部〜第3部とアンコールが並ぶ。"""

CSS = """
:root{--bg:#23565C;--ink:#EFE8DA;--paper:#F3EEE4;--pink:#22302F;--accent:#23565C;--p-free:#E8E1D3;--p-free-ink:#22302F;--p-pro:#23565C;--p-pro-ink:#EFE8DA;--rule:rgba(35,86,92,.2)}
.hero{padding-bottom:110px}
.hero h1{font-size:clamp(34px,4.7vw,68px);margin-top:110px}
.hero .lead{max-width:none}
.hero .badge img{outline:1px solid #4E7F84;border-radius:9px}
.paper{background:var(--paper);color:var(--pink);border-radius:6px;box-shadow:0 30px 80px -30px rgba(0,0,0,.45);padding:90px 100px 100px;max-width:1200px;margin:0 auto}
.paper .title{text-align:center;font-size:30px;font-weight:700;letter-spacing:.2em}
.paper .rule{width:360px;max-width:60%;height:1px;background:rgba(35,86,92,.5);margin:28px auto 0}
.part{display:grid;grid-template-columns:1fr 340px;gap:60px;align-items:start;padding:80px 0;border-bottom:1px solid var(--rule)}
.part:first-of-type{padding-top:80px}
.part .no{color:var(--accent);font-size:18px;font-weight:700;letter-spacing:.1em}
.part h2{font-size:clamp(28px,3vw,44px);margin-top:8px}
.part .lead{font-size:19px;margin-top:28px;max-width:26em}
.part .ph{width:340px}
.part.enc{display:block;padding:40px 0;border-bottom:1px solid var(--rule)}
.part.enc .lead{margin-top:20px}
.paper .h3{font-size:36px;margin-top:40px}
.paper .price{gap:24px;margin-top:40px}
.paper .pcard{border-radius:12px;padding:36px 40px}
.paper .terms a{color:var(--accent)}
.paper .faq{max-width:none;margin-top:60px}
.paper .faq h2{font-size:30px;text-align:left}
.xhead{margin-top:60px;padding-top:40px;border-top:1px solid var(--rule)}
.xhead h2{font-size:30px}
.prog{list-style:none;margin:34px 0 0;padding:0;display:grid;grid-auto-flow:column;grid-template-rows:repeat(10,auto);grid-template-columns:repeat(3,1fr);column-gap:32px}
.prog a{display:flex;align-items:center;gap:16px;padding:8px 0;border-bottom:1px solid rgba(35,86,92,.15);text-decoration:none;font-size:17px;font-weight:600}
.prog img{width:40px;height:40px;border-radius:9px}
.closing{text-align:center;padding:140px 0 40px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin:40px auto 0}
.closing .badge img{outline:1px solid #4E7F84;border-radius:9px}
.closing .foot{margin-top:110px}
@media (max-width:820px){
 .hero{padding-bottom:64px}
 .hero h1{margin-top:56px}
 .paper{padding:56px 22px 48px;border-radius:4px}
 .paper .title{font-size:22px}
 .part{grid-template-columns:1fr;gap:36px;padding:56px 0}
 .part .ph{width:min(70vw,300px);justify-self:center}
 .paper .h3{font-size:28px}
 .prog{grid-auto-flow:row;grid-template-rows:none;grid-template-columns:1fr 1fr;column-gap:16px}
 .prog a{font-size:14px;gap:10px}
 .prog img{width:32px;height:32px;border-radius:7px}
}
"""


def build(k, cur):
    parts = [
        ("第1部", "発売日を知らせる", "気になる団体を選んでおくと、チケットの発売日が決まったときにお知らせします。", "upcoming"),
        ("第2部", "席は、\n自分の記録から選ぶ", "座った席と感想をホールのブロック単位で残せます。次に同じホールで買うとき、他人の評価ではなく自分の記録を見て決められます。まだ座っていないブロックも分かります。", "hall"),
        ("第3部", "曲を数える", "同じ交響曲を何度聴いたか、ある作曲家の全曲まであと何曲か。曲目を構造化して持っているので、演奏会の一覧では出てこない見え方ができます。", "cycles"),
    ]
    ps = "".join(f"""
  <div class="part">
   <div data-r><div class="no">{no}</div><h2>{k.br(h)}</h2><p class="lead">{k.e(p)}</p></div>
   {k.phone(img)}
  </div>""" for no, h, p, img in parts)
    prog = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy" width="40" height="40"><span class="sf">%s</span></a></li>'
                   % (h, i, n) for _, n, _, h, i in k.others_items("classicallog"))
    priv = cur["priv"] or "../../../privacy/"
    terms = ('<p class="terms"><a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a>・'
             '<a href="%s">プライバシーポリシー</a></p>' % priv)
    body = f"""
<header class="hero">
 {k.nav('classicallog')}
 <div class="w" style="padding:0 40px">
  <h1>シーズンの発売日は、<br>逃すと次が1年後です。</h1>
  <p class="lead">ClassicalLogは、聴いた演奏会を貯めながら、次に買うべき日を知らせるアプリです。<br>チケットの発売日は公演の3〜5か月前に決まります。決まった時点で分かれば、十分に間に合います。</p>
  {k.badge(cur['store'])}
 </div>
</header>

<div class="w">
 <article class="paper" data-r>
  <div class="title">本日のプログラム</div>
  <div class="rule"></div>
  {ps}
  <div class="part enc">
   <div class="no">アンコール</div><h2>書き出せる</h2><p class="lead">いつでもJSONとCSVで持ち出せます。</p>
  </div>
  <h2 class="h3">料金のこと</h2>
  {k.price(['演奏会の記録・台帳・座席の記録・書き出し（件数の制限なし）', '通知は1団体まで（発売日を月に1回まとめてお知らせ）', '広告なし・アカウント不要'],
           'ClassicalLog Pro', 'Lifetime ¥4,000',
           ['通知を受け取る団体が無制限', '発売日の前日にお知らせ', '月額・年額の購読か、更新のない買い切りから選べます'],
           'サブスクリプションは期間終了の24時間以上前に解約しない限り自動更新されます。解約と管理はAppleアカウントの設定から行えます。',
           extra=terms)}
  {k.faq_block(cur)}
  <div class="xhead"><h2>ほかのアプリ</h2><ul class="prog">{prog}</ul></div>
 </article>
</div>

<section class="closing">
 <div class="w">
  <h2>次の発売日を、逃さない。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("classicallog", cur, body, CSS, theme="#23565C")
