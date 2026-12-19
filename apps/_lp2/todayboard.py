"""Todayboard — ページ全体が1日の時間軸（左端に8:00〜23:00の目盛り・「今」の線）。Figma 44:2544"""

CSS = """
:root{--bg:#F6F7FB;--ink:#1E2340;--b:#3B55B5;--p-free:#fff;--p-pro:#3B55B5;--rule:rgba(30,35,64,.08)}
.white{background:#fff}
.page{position:relative}
.axis{position:absolute;left:0;top:0;bottom:0;width:170px;pointer-events:none;z-index:2}
.axis span{position:absolute;left:40px;width:90px;text-align:right;font-size:14px;color:rgba(30,35,64,.4);transform:translateY(-50%)}
.axis span::after{content:"";position:absolute;left:100px;top:50%;width:20px;height:1px;background:rgba(30,35,64,.25)}
.now{position:absolute;left:0;right:0;height:2px;z-index:1;pointer-events:none}
.now::before{content:"";position:absolute;left:150px;right:0;top:0;height:2px;background:var(--b)}
.now i{position:absolute;left:142px;top:-7px;width:16px;height:16px;border-radius:50%;background:var(--b);animation:pulse 2.4s ease-in-out infinite}
.now b{position:absolute;left:96px;top:-12px;font-size:16px;color:var(--b)}
@keyframes pulse{50%{box-shadow:0 0 0 8px rgba(59,85,181,.15)}}
@media (prefers-reduced-motion:reduce){.now i{animation:none}}
.page .w{max-width:1440px;margin:0;padding:0 120px 0 180px}
.page .nav{padding-left:48px}
.hero{background:var(--bg)}
.hero .row{margin-top:60px}
.hero h1{font-size:clamp(32px,4.6vw,68px)}
.hero{padding-bottom:90px}
.ev{list-style:none;padding:0;margin:40px 0 0;max-width:560px}
.ev li{display:grid;grid-template-columns:12px 1fr;gap:14px;align-items:baseline;padding:16px 0;border-bottom:1px solid var(--rule)}
.ev i{width:12px;height:12px;border-radius:50%;background:#3B82D6;transform:translateY(-3px)}
.ev b{font-size:24px;display:block;line-height:1.4}
.ev span{font-size:16px;opacity:.55}
.ev li.on b::after{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:var(--b);margin-left:10px;transform:translateY(-4px)}
.cropbox{border-radius:40px;overflow:hidden;box-shadow:0 24px 60px -20px rgba(0,0,0,.25);width:100%;max-width:440px;align-self:start}
.cropbox .crop{border-radius:0}
.r2{grid-template-columns:1fr minmax(260px,440px);gap:60px;align-items:start}
.cals{margin-top:40px;max-width:420px;display:grid;gap:12px}
.cals div{display:flex;align-items:center;gap:16px;background:#fff;border-radius:16px;height:60px;padding:0 24px;font-size:18px}
.cals i{width:12px;height:12px;border-radius:50%}
.cals b{margin-left:auto;color:var(--b);font-size:20px}
.cnote{font-size:15px;opacity:.55;margin-top:18px}
.week{display:grid;grid-template-columns:repeat(7,1fr);gap:16px;margin-top:56px;max-width:1104px}
.week>div{background:var(--bg);border-radius:20px;height:340px;padding:20px;text-align:center}
.week>div.today{background:#EEF1FA}
.week small{display:block;font-size:15px;font-weight:700;opacity:.55}
.week b{display:block;font-size:34px;line-height:1.3;margin-bottom:20px}
.week .today b{color:var(--b)}
.week i{display:block;height:40px;border-radius:10px;margin-top:16px;transition:transform .6s cubic-bezier(.3,1.2,.5,1),opacity .4s}
.js .week:not(.in) i{transform:scaleX(.2);opacity:0}
.close{background:var(--b);color:#fff;text-align:center;padding:170px 0 24px}
.close .w{padding-left:24px}
.close .badge{margin:56px auto 0}
.close .foot{margin-top:150px}
@media (max-width:980px){
 .axis,.now{display:none}
 .page .w{padding:0 24px}
 .r2{grid-template-columns:1fr}
 .cropbox{justify-self:center;max-width:340px}
 .week{grid-template-columns:repeat(7,minmax(84px,1fr));overflow-x:auto;gap:8px;scrollbar-width:none}
 .week>div{height:240px;padding:14px 8px}.week b{font-size:24px}
 .ev b{font-size:19px}
}
"""

JS = ""


def build(k, cur):
    axis = "".join('<span class="sf" style="top:%dpx">%d:00</span>' % (180 + (h - 8) * 230, h) for h in range(8, 24))
    week = [("木", 15, ["#3B82D6", "#3B82D6", "#3B82D6"]), ("金", 16, ["#3B82D6", "#B44FCB"]), ("土", 17, ["#B44FCB"]),
            ("日", 18, ["#3B82D6"]), ("月", 19, ["#3B82D6", "#3B82D6"]), ("火", 20, ["#3B82D6", "#B44FCB", "#3B82D6"]), ("水", 21, ["#3B82D6"])]
    wk = "".join('<div%s><small>%s</small><b class="sf">%d</b>%s</div>'
                 % (' class="today"' if i == 0 else "", d, n, "".join('<i style="background:%s29;transition-delay:%.2fs"></i>' % (c, i * .08 + j * .05) for j, c in enumerate(cs)))
                 for i, (d, n, cs) in enumerate(week))
    cals = [("#3B82D6", "カレンダー"), ("#8A8F99", "誕生日"), ("#B44FCB", "US Holidays")]
    cl = "".join('<div><i style="background:%s"></i><span>%s</span><b class="sf">✓</b></div>' % (c, n) for c, n in cals)
    body = f"""
<div class="page">
<div class="axis" aria-hidden="true">{axis}</div>
<div class="now" style="top:1060px" aria-hidden="true"><b>今</b><i></i></div>

<header class="hero">
 {k.nav('todayboard')}
 <div class="w row">
  <div data-r>
   <h1>今日の予定を、<br>ホーム画面に。</h1>
   <p class="lead">iPhoneにすでにあるカレンダー（iCloud・Google・Outlook）を読んで、<br>次の予定をいつも見ている場所に出します。読み取りだけ。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('home', alt='Todayboardのウィジェットがあるホーム画面')}
 </div>
</header>

<section class="sec white">
 <div class="w row r2">
  <div>
   <h2 data-r>次の予定を、<br>いつも見ている場所に。</h2>
   <p class="lead" data-r>今日の次の予定をSmallウィジェットに。<br>時間が進むと更新され、今の予定に印。ずっと無料です。</p>
   <ul class="ev">
    <li><i></i><div><b>デザインレビュー</b><span class="sf">10:00 – 11:00</span></div></li>
    <li><i></i><div><b>ミアとランチ</b><span class="sf">12:00 – 13:30</span></div></li>
    <li><i></i><div><b>ジム</b><span class="sf">18:00 – 19:00</span></div></li>
   </ul>
  </div>
  <div class="cropbox">{k.crop('home', 0, 26, 600, 341)}</div>
 </div>
</section>

<section class="sec" style="background:var(--bg)">
 <div class="w row rev">
  <div>
   <h2 data-r>どのカレンダーを<br>出すか、選べる。</h2>
   <p class="lead" data-r>iPhoneに設定済みのすべてのカレンダーで動きます。<br>予定を書き換えることはありません。</p>
   <div class="cals">{cl}</div>
   <p class="cnote">カレンダーの選択はPro</p>
  </div>
  {k.phone('main', alt='Todayboardのカレンダーの一覧')}
 </div>
</section>

<section class="sec white">
 <div class="w">
  <h2 data-r>今日と明日。<br>7日間。</h2>
  <p class="lead" data-r>ProのMediumは今日と明日、Largeは7日間を。</p>
  <div class="week" data-in>{wk}</div>
 </div>
</section>

<section class="sec" style="background:var(--bg)">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['今日の次の予定のSmallウィジェット', '時間が進むと更新、今の予定に印', 'iPhoneに設定済みのすべてのカレンダーで動く', '読み取りだけ・広告なし・アカウント不要'],
           'Todayboard Pro', '¥1,300', ['Medium：今日と明日', 'Large：7日間', '表示するカレンダーを選ぶ'],
           '買い切り。サブスクではありません。')}
 </div>
</section>

<section class="sec" style="background:var(--bg);padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec white">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  {k.others('todayboard', 'list')}
 </div>
</section>
</div>

<section class="close">
 <div class="w">
  <h2>次の予定が、<br>いつも見える場所に。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("todayboard", cur, body, CSS, JS, theme="#F6F7FB")
