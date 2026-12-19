"""Feelboard — 1年の気分を、1枚の絵に。Figma 45:233"""

MOOD = ["#E3A35F", "#D9C08A", "#E8E4DB", "#8E9DBB", "#5E6D9C"]
NAMES = ["最高", "いい", "ふつう", "いまいち", "つらい"]


def seq(seed):
    import math
    s = [seed]

    def rnd():
        s[0] = (s[0] * 9301 + 49297) % 233280
        return s[0] / 233280
    out, cur, left = [], 2, 0
    for d in range(365):
        if left <= 0:
            t = math.cos((d / 365) * math.pi * 2 - 0.5) * 0.5 + 0.5
            target = (1 - t) * 2.6 + 0.2
            cur = max(0, min(4, round(target + (rnd() - 0.5) * 2.2)))
            left = 2 + int(rnd() * 5)
        out.append(cur)
        left -= 1
    return out


def band(seed, days=365, cls=""):
    """1年の帯（1日＝細い1本）。SVG なので拡大しても崩れない。"""
    s = seq(seed)
    rects = "".join('<rect x="%d" width="1.6" height="1" fill="%s"/>' % (i, MOOD[m]) for i, m in enumerate(s[:days]))
    rest = '<rect x="%d" width="%d" height="1" fill="#fff" fill-opacity=".12"/>' % (days, 365 - days) if days < 365 else ""
    return ('<svg class="band %s" viewBox="0 0 365 1" preserveAspectRatio="none" role="img" aria-label="1年の気分の帯">%s%s</svg>'
            % (cls, rects, rest))


CSS = """
:root{--bg:#3E4A6E;--ink:#232838;--cream:#F5F3EE;--p-free:#F5F3EE;--p-pro:#3E4A6E;--chip:#fff}
.dark{background:#3E4A6E;color:#fff}
.hero{padding-bottom:140px}
.hero h1{text-align:center;margin-top:70px}
.hero .lead{text-align:center;margin:28px auto 0;opacity:.85}
.hero .badge{display:table;margin:36px auto 0}
.bandwrap{margin-top:110px}
.band{display:block;width:100%;height:170px;border-radius:16px}
.js .band{clip-path:inset(0 100% 0 0 round 16px);transition:clip-path 2.4s cubic-bezier(.4,.1,.2,1)}
.js .in .band,.js .band.in{clip-path:inset(0 0 0 0 round 16px)}
.months{display:grid;grid-template-columns:repeat(12,1fr);font-size:13px;opacity:.55;margin-top:14px}
.cream{background:var(--cream)}
.white{background:#fff}
.moods{margin-top:44px;max-width:620px;border-radius:37px;overflow:hidden;box-shadow:0 12px 40px -18px rgba(35,40,56,.35)}
.moods .crop{width:100%}
.cal{display:grid;grid-template-columns:repeat(7,44px);gap:8px;margin-top:44px}
.cal i{width:44px;height:44px;border-radius:9px;background:#EEECE6}
.js .cal i.m{transform:scale(.4);opacity:0;transition:transform .5s cubic-bezier(.3,1.4,.5,1),opacity .4s}
.js .cal.in i.m{transform:none;opacity:1}
.grad{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:56px}
.grad div{height:120px;border-radius:2px}
.grad div:first-child{border-radius:16px 2px 2px 16px}
.grad div:last-child{border-radius:2px 16px 16px 2px}
.grad span{display:block;text-align:center;font-weight:700;font-size:18px;opacity:.8;margin-top:18px}
.xsec{background:#2E3753;color:#fff}
.xsec .xa-grid img{box-shadow:none}
.closing{padding:140px 0 40px;text-align:center}
.closing .band{height:90px;max-width:700px;margin:0 auto;border-radius:15px}
.closing h2{margin-top:80px}
.closing .badge{margin:40px auto 0}
.closing .foot{margin-top:120px;color:#fff}
.faqsec{background:#fff}
@media (max-width:820px){
 .band{height:110px}
 .months{font-size:10px}
 .grad div{height:72px}
 .grad span{font-size:13px}
 .cal{grid-template-columns:repeat(7,36px);gap:6px}.cal i{width:36px;height:36px}
 .closing .band{height:60px}
}
"""


def build(k, cur):
    e = k.e
    months = "".join("<span>%d月</span>" % m for m in range(1, 13))
    # 今月のカレンダー（12月・1日は火曜はじまり＝空き2つ）。色のついた日＝記録した日
    marks = [None, None] + [1, 3, 0, 1, 2, 2, 3, 1, 0, 0, 1, 2, 4, 3, 2, 1, 1, None, None, None, None, None, None, None, None, None, None, None, None, None, None]
    cells = "".join('<i class="m" style="background:%s;transition-delay:%.2fs"></i>' % (MOOD[m], i * 0.04) if m is not None
                    else "<i></i>" for i, m in enumerate(marks[:33]))
    grad = "".join('<div data-r style="transition-delay:%.1fs"><div style="background:%s;height:120px;border-radius:inherit"></div><span>%s</span></div>'
                   % (i * 0.12, c, n) for i, (c, n) in enumerate(zip(MOOD, NAMES)))
    body = f"""
<header class="dark hero">
 {k.nav('feelboard')}
 <div class="w">
  <h1>1年の気分を、<br>1枚の絵に。</h1>
  <p class="lead">5つの気分を、ウィジェットの上でそのままタップ。1日が1マスの色になります。</p>
  {k.badge(cur['store'])}
  <div class="bandwrap" data-in>{band(11)}<div class="months">{months}</div></div>
 </div>
</header>

<section class="sec cream">
 <div class="w row">
  <div data-r>
   <h2>ウィジェットで、<br>気分をタップ。</h2>
   <p class="lead">無料のSmallウィジェットで、気分をそのままタップ。何度でも記録できます。</p>
   <div class="moods">{k.crop('main', 30, 345, 540, 165, r='37px')}</div>
  </div>
  {k.phone('home', alt='ホーム画面のFeelboardのウィジェット')}
 </div>
</section>

<section class="sec white">
 <div class="w row rev">
  <div data-r>
   <h2>ひとことメモと、<br>今月のカレンダー。</h2>
   <p class="lead">その日の気分に、ひとこと添えて。<br>今月は、色のカレンダーで見られます。</p>
   <div class="cal" data-in>{cells}</div>
  </div>
  {k.phone('main', alt='Feelboardの今日の画面と今月のカレンダー')}
 </div>
</section>

<section class="sec cream">
 <div class="w">
  <h2 data-r>暖かい色から、<br>冷たい色まで。</h2>
  <p class="lead" data-r>色は1本の階調。1年がひと目で読めます。</p>
  <div class="grad">{grad}</div>
 </div>
</section>

<section class="sec white">
 <div class="w">
  <h2 class="h3">料金について</h2>
  {k.price(['Smallウィジェットで気分をタップ（何度でも）', 'ひとことメモと、今月のカレンダー', '暖から寒への1本の階調', '広告なし・アカウント不要'],
           'Feelboard Pro', '¥1,300',
           ['今週のMediumウィジェット', '今月のカレンダーと1年の帯のLarge', 'アプリ内の1年の画面', 'タグと振り返り（何が気分を上げるか）',
            '曜日別・月別の傾向', 'Face IDでロック', '自分だけの気分（全部で10個まで）', '夜のお知らせ'],
           '買い切り。サブスクではありません。')}
 </div>
</section>

<section class="sec faqsec" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec xsec">
 <div class="w">
  <h2 class="h3" style="font-size:24px">ほかのアプリ</h2>
  {k.others('feelboard', 'grid')}
 </div>
</section>

<section class="dark closing">
 <div class="w">
  <div data-in>{band(99, 350)}</div>
  <h2>1日が、1マスの色に。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("feelboard", cur, body, CSS, theme="#3E4A6E")
