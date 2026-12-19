"""Noodlepass — 食べた即席麺の、パスポート。Figma 44:3761（赤い表紙・査証ページのスタンプ）"""

RED, PAPER, INK, CREAM = "#C2573F", "#F4F1EC", "#2B2724", "#F6E9DF"
INKS = ["#C2573F", "#5A6F8C", "#6B7F5E", "#7A6A86", "#9A7B4F"]

CSS = """
html{background:#C2573F}
:root{--bg:#F4F1EC;--ink:#2B2724;--p-pro:#C2573F;--p-pro-ink:#F6E9DF}
.cover{background:#C2573F;color:#F6E9DF;position:relative}
.cover .frame{position:absolute;left:56px;right:56px;top:110px;bottom:50px;border:1px solid rgba(246,233,223,.35);border-radius:28px;pointer-events:none}
.cover .w{display:grid;grid-template-columns:1fr 380px;gap:80px;align-items:center;min-height:950px;padding-bottom:50px}
.cover h1{font-size:clamp(34px,4.6vw,66px)}
.cover .lead{opacity:.9}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{border:1px solid rgba(246,233,223,.5);border-radius:19px;padding:5px 16px;font-size:15px}
.visa{background:#F4F1EC;position:relative}
.visa+.visa .w::before,.visa.ruled .w::before{content:"";position:absolute;left:24px;right:24px;top:0;height:1px;background:rgba(43,39,36,.12)}
.visa .w{position:relative}
.pg{position:absolute;right:24px;bottom:-60px;font-size:15px;opacity:.4}
.stamps{display:grid;grid-template-columns:repeat(3,220px);gap:30px 30px;margin-top:80px}
.stamp{border:2px solid var(--c);color:var(--c);background:color-mix(in srgb,var(--c) 8%,transparent);border-radius:18px;
 height:104px;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(var(--r))}
.stamp b{font-size:24px;line-height:1.3}.stamp span{font-size:15px;font-weight:500}
.stamps .stamp:nth-child(3n+2){margin-top:30px}
.js .stamp{opacity:0;transform:rotate(var(--r)) scale(1.35);transition:opacity .25s ease,transform .35s cubic-bezier(.3,1.5,.5,1)}
.js .stamps.in .stamp{opacity:1;transform:rotate(var(--r))}
.s1 .w{display:grid;grid-template-columns:1fr 360px;gap:60px;align-items:center}
.plus{background:#C2573F;color:#F6E9DF;border-radius:28px;padding:40px 48px;margin-top:48px}
.plus .phead{font-size:22px}.plus ul{list-style:none;padding:0;margin:22px 0 0;font-size:17px;line-height:1.9;opacity:.92}
.terms a{color:inherit}
.xs{list-style:none;margin:48px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(184px,1fr));gap:28px 24px}
.xs a{display:flex;align-items:center;gap:10px;height:84px;padding:0 14px;border:2px solid var(--c);border-radius:16px;color:var(--c);
 background:color-mix(in srgb,var(--c) 6%,transparent);text-decoration:none;font-size:15px;font-weight:600;transform:rotate(var(--r))}
.xs img{width:44px;height:44px;border-radius:10px}
.js .xs a{opacity:0;transform:rotate(var(--r)) scale(1.25);transition:opacity .2s,transform .3s cubic-bezier(.3,1.5,.5,1)}
.js .xs.in a{opacity:1;transform:rotate(var(--r))}
.back{background:#C2573F;color:#F6E9DF;text-align:center;padding:180px 0 30px}
.back h2{font-size:clamp(28px,3.4vw,48px)}
.back .badge{margin-top:40px}
.back .foot{margin-top:180px}
@media (prefers-reduced-motion:reduce){.js .stamp,.js .xs a{transition:none;opacity:1;transform:rotate(var(--r))}}
@media (max-width:820px){
 .cover .frame{left:12px;right:12px;top:84px;bottom:20px}
 .cover .w{grid-template-columns:1fr;gap:48px;min-height:0;padding:24px 32px 70px}
 .cover .ph{width:min(68vw,300px);justify-self:center}
 .stamps{grid-template-columns:repeat(2,1fr);gap:24px 18px;margin-top:56px}
 .stamps .stamp:nth-child(3n+2){margin-top:0}
 .stamps .stamp:nth-child(2n){margin-top:18px}
 .stamp{height:92px}.stamp b{font-size:20px}.stamp span{font-size:13px}
 .s1 .w{grid-template-columns:1fr}
 .s1 .ph{width:min(72vw,320px);justify-self:center}
 .pg{bottom:-40px}
 .plus{padding:28px 24px}
 .plus .phead{flex-direction:column;align-items:flex-start;gap:6px}
 .xs{grid-template-columns:repeat(2,1fr);gap:18px 14px}
 .xs a{height:64px;font-size:13px;padding:0 10px;gap:8px}.xs img{width:34px;height:34px}
}
"""


def build(k, cur):
    e = k.e
    stamps = [("日本", "2026年12月6日", 0, -7), ("韓国", "2026年8月23日", 1, 5), ("タイ", "2026年6月19日", 2, -3),
              ("インドネシア", "2026年5月25日", 3, 8), ("台湾", "2026年6月4日", 4, -9), ("中国本土", "2026年5月10日", 0, 4)]
    st = "".join('<div class="stamp" style="--c:%s;--r:%ddeg;transition-delay:%.2fs"><b>%s</b><span>%s</span></div>'
                 % (INKS[c], -r, i * 0.18, n, d) for i, (n, d, c, r) in enumerate(stamps))
    rots = [-4, 3, -2, 5, -5, 2, -3, 4, -1, 3]
    xs = "".join('<li><a href="%s" style="--c:%s;--r:%ddeg;transition-delay:%.2fs"><img src="%s" alt="" loading="lazy" width="44" height="44"><span class="sf">%s</span></a></li>'
                 % (h, INKS[j % 5], -rots[j % len(rots)], j * 0.04, i, n) for j, (_, n, _, h, i) in enumerate(k.others_items("noodlepass")))
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    plus = ('<div class="plus"><div class="phead"><b>Noodlepass Plus</b><b class="pp">月額¥600・年額¥4,000</b></div><ul>%s</ul></div>'
            % "".join("<li>%s</li>" % x for x in ["毎週月曜の新作をすべて", "限定品・地域限定品のお知らせ", "選んだメーカーの新作のお知らせ",
                                                   "国ごとのすべての袋（並び替え・絞り込みつき）"]))
    body = f"""
<header class="cover">
 {k.nav('noodlepass')}
 <i class="frame"></i>
 <div class="w">
  <div data-r>
   <h1>食べた即席麺の、<br>パスポート。</h1>
   <p class="lead">袋ごとに自分の写真で記録して、国ごとのページを埋めていく。毎週月曜には新作が届きます。</p>
   <ul class="tags"><li>広告なし</li><li>アカウント不要</li><li>写真はiPhoneの中だけ</li></ul>
   {k.badge(cur['store'])}
  </div>
  {k.phone('passport', alt='Noodlepassのパスポートの画面')}
 </div>
</header>

<section class="sec visa s1">
 <div class="w">
  <div>
   <h2 data-r>国ごとのページに、<br>最後に食べた日のスタンプ。</h2>
   <div class="stamps" data-in>{st}</div>
  </div>
  {k.phone('country', alt='国ごとのページの画面')}
  <span class="pg sf">2</span>
 </div>
</section>

<section class="sec visa">
 <div class="w row rev">
  <div data-r>
   <h2>バーコードを読むか、<br>手で入れる。</h2>
   <p class="lead">バーコードで袋を探して、自分の写真・5段階の点数・ひとことで記録します。名前・国・食べた日・写真・点数・ひとことは、あとから直せます。</p>
  </div>
  {k.phone('scan', alt='バーコードを読む画面')}
  <span class="pg sf">3</span>
 </div>
</section>

<section class="sec visa">
 <div class="w row">
  <div data-r>
   <h2>毎週月曜に、<br>新作が届く。</h2>
   <p class="lead">その週の新作を、発売日・国・味つきで。限定品・地域限定品には印がつきます。</p>
  </div>
  {k.phone('week', alt='今週の新作の画面')}
  <span class="pg sf">4</span>
 </div>
</section>

<section class="sec visa">
 <div class="w row rev">
  <div data-r>
   <h2>気になる袋だけ、<br>知らせる。</h2>
   <p class="lead">Noodlepass Plusなら、袋を見張って限定品・地域限定品のお知らせを受け取れます。選んだメーカーの新作も知らせます。</p>
  </div>
  {k.phone('pack', alt='袋の詳しい画面')}
  <span class="pg sf">5</span>
 </div>
</section>

<section class="sec visa">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {plus}
  {terms}
 </div>
</section>

<section class="sec visa ruled" style="padding-top:100px">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec visa ruled" style="padding-top:100px">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  <ul class="xs" data-in>{xs}</ul>
 </div>
</section>

<section class="back">
 <div class="w" data-r>
  <h2>次の1袋は、<br>どの国の味に。</h2>
  {k.badge(cur['store'])}
 </div>
 {k.footer(cur)}
</section>
"""
    return k.page("noodlepass", cur, body, CSS, theme="#C2573F")
