"""Northwatch — 今夜、オーロラは自分の空のどこに。Figma 44:365"""
import math

INK = "#DDEFEA"
G = "#7FD8C0"


def compass(size=760, arc=True, labels=True, cls=""):
    """方位の目盛り（5°ごとの目盛り・30°ごとに長い目盛り・北の弧）。"""
    c = size / 2
    r = c - 4
    ticks = []
    for d in range(0, 360, 5):
        long = d % 30 == 0
        ln = 26 if long else 12
        a = math.radians(d)
        x1, y1 = c + r * math.sin(a), c - r * math.cos(a)
        x2, y2 = c + (r - ln) * math.sin(a), c - (r - ln) * math.cos(a)
        ticks.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-opacity="%s"/>' % (x1, y1, x2, y2, ".6" if long else ".3"))
    arcp = ""
    if arc:
        ra = r - 2
        a1, a2 = math.radians(-36), math.radians(36)
        arcp = ('<path class="narc" d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="%s" stroke-width="14" stroke-linecap="round" pathLength="1"/>'
                % (c + ra * math.sin(a1), c - ra * math.cos(a1), ra, ra, c + ra * math.sin(a2), c - ra * math.cos(a2), G))
    lab = ""
    if labels:
        lr = c - 76
        for t, d, col in (("北", 0, G), ("東", 90, INK), ("南", 180, INK), ("西", 270, INK)):
            a = math.radians(d)
            lab += ('<text x="%.1f" y="%.1f" fill="%s"%s>%s</text>'
                    % (c + lr * math.sin(a), c - lr * math.cos(a) + 9, col, "" if d == 0 else ' fill-opacity=".6"', t))
    return ('<svg class="compass %s" viewBox="0 0 %d %d" aria-hidden="true"><g class="rose"><circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-opacity=".25" stroke-width="1.5"/>'
            '<g stroke="%s" stroke-width="1.5">%s</g>%s<g font-size="24" font-weight="700" text-anchor="middle">%s</g></g></svg>'
            % (cls, size, size, c, c, r, INK, INK, "".join(ticks), arcp, lab))


def height_dial():
    """高さの目盛り（地平線から天頂までの4分の1円・線が今の高さ）。"""
    ox, oy, r = 3, 417, 414
    ticks = []
    for d in range(0, 91, 5):
        long = d % 30 == 0
        ln = 24 if long else 10
        a = math.radians(d)
        x1, y1 = ox + r * math.cos(a), oy - r * math.sin(a)
        x2, y2 = ox + (r - ln) * math.cos(a), oy - (r - ln) * math.sin(a)
        ticks.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-opacity="%s"/>' % (x1, y1, x2, y2, ".6" if long else ".3"))
    return ('<svg class="hdial" viewBox="0 0 420 420" aria-hidden="true"><g stroke="%s" stroke-width="1.5">'
            '<path d="M%d %d A%d %d 0 0 0 %d %d" fill="none" stroke-opacity=".25"/>'
            '<line x1="3" y1="417" x2="417" y2="417" stroke-opacity=".4"/>%s</g>'
            '<line class="hline" x1="3" y1="417" x2="376" y2="417" stroke="%s" stroke-width="2.5" stroke-linecap="round"/></svg>'
            % (INK, ox + r, oy, r, r, ox, oy - r, "".join(ticks), G))


CSS = """
:root{--bg:#0B1A18;--ink:#DDEFEA;--p-free:#16302C;--p-pro:#24463F;--p-pro-ink:#DDEFEA;--rule:rgba(221,239,234,.12)}
.a{background:#0B1A18}.b{background:#102421}
.hero{min-height:1100px;overflow:hidden}
.hero .w{display:grid;grid-template-columns:640px 1fr;align-items:center;min-height:940px}
.hero .lead{opacity:.75;max-width:27em}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{border:1px solid rgba(221,239,234,.35);border-radius:19px;padding:5px 16px;font-size:15px;opacity:.85}
.hero .badge{margin-top:42px}
.cvis{position:relative;width:760px;aspect-ratio:1;justify-self:start;margin-left:-80px}
.cvis .compass{position:absolute;inset:0;width:100%;height:100%}
.cvis .ph{position:absolute;left:50%;top:50%;width:33%;transform:translate(-50%,-50%)}
.compass .narc{stroke-dasharray:1;stroke-dashoffset:0}
.js .compass .rose{transform-origin:50% 50%;transform:rotate(-38deg);transition:transform 2.2s cubic-bezier(.2,.7,.2,1)}
.js .in .compass .rose,.js .compass.in .rose{transform:none}
.js .compass .narc{stroke-dashoffset:1;transition:stroke-dashoffset 1.6s .8s ease}
.js .in .compass .narc,.js .compass.in .narc{stroke-dashoffset:0}
.steps .kicker{font-size:22px;opacity:.7;margin:0 0 6px}
.bars{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:110px;position:relative}
.bars>div{position:relative}
.bars .now{position:absolute;top:-34px;left:0;font-size:15px;color:#7FD8C0;font-style:normal}
.bars i{display:block;height:20px;background:rgba(221,239,234,.12)}
.bars span{display:block;margin-top:28px;font-size:22px;font-weight:700;opacity:.6}
.bars .on span{opacity:1;color:#7FD8C0}
.js .bars i b{display:block;height:100%;transform:scaleX(0);transform-origin:left;transition:transform .7s ease}
.bars i b{display:block;height:100%}
.js .bars.in i b{transform:none}
.hdial{width:420px;max-width:100%;margin-top:48px;overflow:visible}
.hline{transform-origin:3px 417px;transform:rotate(-25deg)}
.js .hline{transform:rotate(0deg);transition:transform 1.8s .3s cubic-bezier(.2,.7,.2,1)}
.js .hdial.in .hline{transform:rotate(-25deg)}
.terms a{color:inherit}
.xl{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:0 48px}
.xl a{display:flex;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid rgba(221,239,234,.1);text-decoration:none;font-size:17px;font-weight:600}
.xl img{width:40px;height:40px;border-radius:9px}
.xsec{border-top:1px solid rgba(221,239,234,.15)}
.closing{text-align:center;padding:60px 0 40px}
.closing .cwrap{position:relative;width:560px;max-width:92vw;aspect-ratio:1;margin:0 auto}
.closing .compass{position:absolute;inset:0;width:100%;height:100%}
.closing .cwrap>div{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-top:30px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin-top:32px}
.closing .foot{margin-top:120px}
@media (prefers-reduced-motion:reduce){.js .compass .rose,.js .compass .narc,.js .hline,.js .bars i b{transition:none;transform:none;stroke-dashoffset:0}.js .hline{transform:rotate(-25deg)}}
@media (max-width:820px){
 .hero{min-height:0}
 .hero .w{grid-template-columns:1fr;min-height:0;padding-top:30px;padding-bottom:60px}
 .cvis{width:min(108vw,520px);justify-self:start;margin:48px 0 0 calc((100% - min(108vw,520px))/2)}
 .cvis .compass text{font-size:30px}
 .bars{grid-template-columns:repeat(2,1fr);row-gap:64px;margin-top:80px}
 .phead{flex-direction:column;align-items:flex-start;gap:6px}
 .bars span{font-size:17px;margin-top:16px}
 .xl{grid-template-columns:1fr 1fr;gap:0 20px}
 .xl a{font-size:14px;gap:10px}
 .xl img{width:32px;height:32px}
 .closing .compass text{font-size:34px}
}
"""


def build(k, cur):
    xl = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy" width="40" height="40"><span class="sf">%s</span></a></li>'
                 % (h, i, n) for _, n, _, h, i in k.others_items("aurora"))
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    bars = "".join('<div class="%s">%s<i><b style="background:%s;transition-delay:%.2fs"></b></i><span>%s</span></div>'
                   % ("on" if n == "目で見える" else "", '<em class="now">今夜</em>' if n == "目で見える" else "", c, i * 0.25, n)
                   for i, (n, c) in enumerate([("見えない", "rgba(127,216,192,.35)"), ("カメラなら写る", "rgba(127,216,192,.65)"),
                                               ("目で見える", "rgba(127,216,192,.95)"), ("頭上まで", "rgba(221,239,234,0)")]))
    body = f"""
<header class="a hero">
 {k.nav('aurora')}
 <div class="w">
  <div data-r>
   <h1 style="font-size:clamp(34px,4.2vw,60px)">今夜、オーロラは<br>自分の空のどこに。</h1>
   <p class="lead">今夜のオーロラは自分の空まで届くか。どの方角のどのくらいの高さかを示し、暗くて晴れている夜だけお知らせします。</p>
   <ul class="tags"><li>広告なし</li><li>アカウント不要</li><li>位置は開発者に送らない</li></ul>
   {k.badge(cur['store'])}
  </div>
  <div class="cvis" data-in>{compass()}{k.phone('s1', alt='Northwatchの今夜の見込み')}</div>
 </div>
</header>

<section class="sec b steps">
 <div class="w">
  <p class="kicker" data-r>見えない・カメラなら写る・目で見える・頭上まで。</p>
  <h2 data-r>自分の場所の見込みを4段で。</h2>
  <div class="bars" data-in>{bars}</div>
 </div>
</section>

<section class="sec a">
 <div class="w row">
  <div data-r>
   <h2>出ているなら、<br>どの方角のどの高さ。</h2>
   <p class="lead" style="opacity:.75">方角と、地平線からの高さを目盛りで。<br>暗くなる時刻・雲・いちばん強い時間も分かります。</p>
   {height_dial().replace('class="hdial"', 'class="hdial" data-in')}
  </div>
  {k.phone('s2', alt='方角と高さの画面')}
 </div>
</section>

<section class="sec b">
 <div class="w row rev">
  <div data-r>
   <h2>iPhoneをかざして、<br>そちらを向く。</h2>
   <p class="lead" style="opacity:.75">iPhoneをかざすと、どちらへ向けばいいかが分かります。</p>
  </div>
  {k.phone('s3', alt='iPhoneをかざして方角を合わせる画面')}
 </div>
</section>

<section class="sec a">
 <div class="w row">
  <div data-r>
   <h2>この先の夜と、<br>次の見込み。</h2>
   <p class="lead" style="opacity:.75">この先の夜の見込みと、4週間先までの次の見込み。</p>
  </div>
  {k.phone('s4', alt='この先の夜の画面')}
 </div>
</section>

<section class="sec b">
 <div class="w row rev">
  <div data-r>
   <h2>晴れて暗い夜だけ、<br>知らせる。</h2>
   <p class="lead" style="opacity:.75">無料でも、自分の空まで届く大きな嵐（Kp7以上）は知らせます。Northwatch Proなら、晴れて暗い夜だけ前もって知らせ、強まったらもう一度。知らせる強さは自分で決められます。</p>
  </div>
  {k.phone('s5', alt='お知らせの設定画面')}
 </div>
</section>

<section class="sec a">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['自分の空まで届く大きな嵐（Kp7以上）のお知らせ', '広告なし・アカウント不要', '位置は開発者に送らない'],
           'Northwatch Pro', '月額¥600・年額¥4,000',
           ['晴れて暗い夜だけ知らせる', '前もって知らせる', '強まったらもう一度', '知らせる強さを選ぶ', '今夜の見込みを出すロック画面のウィジェット'],
           extra=terms)}
 </div>
</section>

<section class="sec a" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec a xsec">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  <ul class="xl">{xl}</ul>
 </div>
</section>

<section class="a closing">
 <div class="w">
  <div class="cwrap" data-in>{compass(560, labels=False)}
   <div><span style="color:#7FD8C0;font-weight:700;font-size:24px;position:absolute;top:13%">北</span>
   <h2>今夜の空の、<br>どこに出るか。</h2>{k.badge(cur['store'])}</div>
  </div>
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("aurora", cur, body, CSS, theme="#0B1A18")
