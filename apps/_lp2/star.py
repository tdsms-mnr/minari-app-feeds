"""Star — 今夜の本物の空を、部屋で。Figma 45:3670
夜空の地に小さな星をまばらに散らし、節ごとに星座の細い線を添える（スクロールで線が引かれ、星がまたたく）。"""

import random

CSS = """
:root{--bg:#212530;--ink:#F3EEE4;--gold:#D8C49A;--p-free:#2B3040;--p-free-ink:#F3EEE4;--p-pro:#D8C49A;--p-pro-ink:#212530;--rule:rgba(243,238,228,.16)}
.sky{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
.sky circle.tw{animation:tw 4s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.9}50%{opacity:.25}}
.page{position:relative;overflow:hidden}
.page>*{position:relative;z-index:1}
.page>.sky{position:absolute;z-index:0}
.con{display:block;overflow:visible}
.con polyline{fill:none;stroke:rgba(216,196,154,.45);stroke-width:1.4;stroke-dasharray:var(--len);stroke-dashoffset:0}
.con circle{fill:#fff}
.js .con polyline{stroke-dashoffset:var(--len);transition:stroke-dashoffset 2.2s ease .2s}
.js .con.in polyline{stroke-dashoffset:0}
.hero .row{min-height:900px}
.hero h1{font-size:clamp(34px,4.8vw,70px);margin-top:24px}
.facts{font-weight:700;color:var(--gold);font-size:16px;margin:28px 0 0}
.facts+.badge{margin-top:24px}
.hero .badge img{outline:1px solid #4A5063;border-radius:9px}
.ph{box-shadow:0 0 0 1px #3A4050,0 24px 60px -20px rgba(0,0,0,.5)}
.minute{text-align:center;padding:110px 24px}
.minute h2{font-size:clamp(24px,2.5vw,36px)}
.sec .row{min-height:782px}
.sec h2{margin-top:36px}
.price-sec .terms{opacity:.7}
.price-sec .terms a{color:inherit}
.closing{text-align:center;padding:80px 0 40px}
.closing .con{margin:0 auto}
.closing h2{margin-top:70px}
.closing .badge{margin:44px auto 0}
.closing .badge img{outline:1px solid #4A5063;border-radius:9px}
.closing .foot{margin-top:120px}
@media (prefers-reduced-motion:reduce){.sky circle.tw{animation:none}}
@media (max-width:820px){
 .hero .row,.sec .row{min-height:0}
 .minute{padding:72px 20px}
}
"""


def con(pts, cls=""):
    """星座の線（点を順につなぐ）。"""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    w, h = max(xs) + 6, max(ys) + 6
    import math
    ln = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    p = " ".join("%d,%d" % (x + 3, y + 3) for x, y in pts)
    dots = "".join('<circle cx="%d" cy="%d" r="3"/>' % (x + 3, y + 3) for x, y in pts)
    return ('<svg class="con %s" data-in width="%d" height="%d" viewBox="0 0 %d %d" style="--len:%d" aria-hidden="true">'
            '<polyline points="%s"/>%s</svg>' % (cls, w, h, w, h, ln + 2, p, dots))


def sky(h, n, seed):
    """まばらな星（密集させない）。"""
    r = random.Random(seed)
    cs = []
    for i in range(n):
        x, y = r.uniform(0, 1440), r.uniform(0, h)
        rad = r.choice([0.8, 0.8, 1, 1, 1.3, 1.6])
        op = r.uniform(.35, .9)
        tw = ' class="tw" style="animation-delay:%.1fs"' % r.uniform(0, 4) if i % 6 == 0 else ""
        cs.append('<circle cx="%.0f" cy="%.0f" r="%.1f" fill="#fff" opacity="%.2f"%s/>' % (x, y, rad, op, tw))
    return ('<svg class="sky" viewBox="0 0 1440 %d" preserveAspectRatio="xMidYMin slice" aria-hidden="true">%s</svg>' % (h, "".join(cs)))


def build(k, cur):
    feats = [
        ("s2", [(0, 0), (72, 27), (135, 18)], "見ごろの夜だけ、\n知らせる。", "流星群の極大や新月の夜を、これからの日付で並べます。Star Proなら、晴れて月明かりが少ない夜だけ、始まる1時間前にお知らせします。", True),
        ("s3", [(0, 54), (63, 18), (117, 45), (180, 0)], "離れた人と、\n同じ空を。", "FaceTimeやメッセージで招くと、離れた人と同じ空を見られます。相手が見ている向きは光の輪で分かり、二人の画面に同じ瞬間に流れ星が流れます。招かれた人は無料で参加できます。", False),
        ("s4", [(0, 18), (54, 54), (108, 27)], "古い星図で、\n眺める。", "版画の星座の絵で眺める着せ替え。その場で試せます。夜の音楽や波の音を流しながら眺められます。", True),
        ("s5", [(0, 27), (45, 0), (99, 36), (153, 9)], "あの日の\n夜空を描く。", "生まれた日や記念日の夜空を描きます。空は画像にして写真に保存でき、ホーム画面・ロック画面・スタンバイのウィジェットにも置けます。", False),
    ]
    fs = "".join(f"""
<section class="sec">
 <div class="w row{' rev' if rev else ''}">
  <div data-r>{con(pts)}<h2>{k.br(h)}</h2><p class="lead">{k.e(p)}</p></div>
  {k.phone(img)}
 </div>
</section>""" for img, pts, h, p, rev in feats)
    priv = cur["priv"] or "../../../privacy/star/ja/"
    terms = ('<p class="terms"><a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ '
             '<a href="%s">プライバシーポリシー</a></p>' % priv)
    body = f"""
<div class="page">
{sky(7482, 260, 7)}
<header class="hero">
 {k.nav('star')}
 <div class="w row">
  <div data-r>
   {con([(0, 40), (60, 0), (140, 30), (200, 10), (260, 70), (230, 140)])}
   <h1>今夜の本物の空を、<br>部屋で。</h1>
   <p class="lead">今いる場所の上にある、いまの本物の空を描きます。窓の外と同じ空です。</p>
   <p class="facts">広告なし ・ 位置は開発者に送らない ・ iPhoneの中で計算</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('s1', alt='Starの今夜の空の画面')}
 </div>
</header>

<section class="minute" data-r><h2>星の位置は1分ごとに、<br>iPhoneの中で計算し直します。</h2></section>
{fs}

<section class="sec price-sec" style="padding-top:60px">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['今夜の本物の空。星や月を触ると名前と沈む時刻', '星座の線と名前', '流星群の極大と新月の夜を日付で', 'あの日の夜空', '小さいウィジェット', '広告なし'],
           'Star Pro', '月額¥800',
           ['見ごろの夜のお知らせ', '招いて一緒に見る', '透かしなしの書き出し', 'スタンバイ表示', '大きいウィジェットとロック画面', 'すべての音'],
           '年額¥6,000もあります。購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。管理と解約は、設定アプリのサブスクリプションからいつでもできます。',
           extra=terms)}
 </div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec" style="padding-top:0">
 <div class="w">
  <h2 class="h3" style="font-size:24px">ほかのアプリ</h2>
  {k.others('star', 'grid')}
 </div>
</section>

<section class="closing">
 <div class="w">
  {con([(0, 72), (108, 12), (192, 84), (240, 36)])}
  <h2>窓の外と同じ空を、<br>部屋で。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
</div>
"""
    return k.page("star", cur, body, CSS, theme="#212530")
