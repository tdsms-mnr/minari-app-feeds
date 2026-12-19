"""Saypost — 声が聞こえる、はがき。Figma 45:4387（はがきの表＝写真・裏＝縦書きのあいさつと赤い声の波形）"""

RED = "#E0553D"
# 声の波（Figma の高さのまま）
W_CARD = [18, 30, 45, 25, 38, 50, 28, 15, 35, 48, 30, 20, 43, 25, 33, 50, 23, 15, 30, 40, 25, 45, 35, 18, 28, 38, 20, 30]
W_TALK = [32, 54, 81, 45, 68, 90, 50, 27, 63, 86, 54, 36, 77, 45, 59, 90, 41, 27, 54, 72, 45, 81, 63, 32, 50, 68, 36, 54]
W_END = [21, 36, 54, 30, 45, 60, 33, 18, 42, 57, 36, 24, 51, 30, 39, 60, 27, 18, 36, 48, 30, 54, 42, 21, 33, 45, 24, 36]


def wave(hs, cls, unit="px"):
    return '<div class="wv %s" aria-hidden="true">%s</div>' % (cls, "".join(
        '<i style="height:%s%s;animation-delay:%.2fs"></i>' % (h if unit == "px" else round(h / 4, 2), unit, (i % 7) * 0.13)
        for i, h in enumerate(hs)))


def card(cls=""):
    """はがきの裏（幅400・高さ592 の比率。中は cqw で組む）。"""
    return f"""<div class="pc {cls}"><i class="stampf"></i>
 <p class="v g">あけましておめでとう</p><p class="v b1">今年初めての日の出を見たよ</p><p class="v b2">また会おうね</p><p class="v nm">みあ</p>
 {wave(W_CARD, 'cw', 'cqw')}</div>"""


CSS = """
:root{--bg:#EEEAE3;--ink:#1B1A18;--p-free:#F8F5EE;--p-pro:#1B1A18;--p-pro-ink:#fff}
.a{background:#EEEAE3}.b{background:#E6E1D8}
.hero .w{display:grid;grid-template-columns:1fr 560px;gap:40px;align-items:center;min-height:1000px;padding-bottom:40px}
.hero h1{font-size:clamp(34px,4.6vw,66px)}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{background:#E2DDD3;border-radius:19px;padding:5px 16px;font-size:15px}
.pc{position:relative;container-type:inline-size;width:400px;aspect-ratio:400/592;background:#F8F5EE;border-radius:6px;box-shadow:0 30px 60px -30px rgba(27,26,24,.35)}
.pc .stampf{position:absolute;left:76%;top:4.05%;width:18%;height:14.9%;border:1px solid rgba(27,26,24,.3)}
.pc .v{position:absolute;margin:0;writing-mode:vertical-rl;font-weight:700;line-height:1;letter-spacing:0}
.pc .g{left:80%;top:23.6%;font-size:6cqw}
.pc .b1{left:68%;top:23.6%;font-size:4.5cqw;opacity:.8}
.pc .b2{left:59%;top:23.6%;font-size:4.5cqw;opacity:.8}
.pc .nm{left:10%;top:66.2%;font-size:4cqw;opacity:.7}
.wv{display:flex;align-items:center}
.wv i{display:block;background:#E0553D;border-radius:4px;flex:none}
.cw{position:absolute;left:10%;top:84.8%;height:8.5%;gap:1.6cqw}
.cw i{width:1.25cqw}
.js .wv i{animation:talk 1.6s ease-in-out infinite;transform-origin:center}
@keyframes talk{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.55)}}
.hvis{position:relative;height:880px}
.hvis .pc{position:absolute;left:0;top:70px;transform:rotate(4deg)}
.hvis .ph{position:absolute;left:280px;top:190px;width:330px}
.two{display:flex;justify-content:center;gap:60px;margin-top:80px;align-items:flex-start}
.two .crop{width:400px;border-radius:6px;transform:rotate(-3deg);box-shadow:0 30px 60px -30px rgba(27,26,24,.35)}
.two .pc{transform:rotate(2deg)}
.js .two>*{opacity:0;transition:opacity .8s,transform 1s cubic-bezier(.2,.7,.2,1)}
.js .two .crop{transform:rotate(-10deg) translateX(40px)}
.js .two .pc{transform:rotate(10deg) translateX(-40px)}
.js .two.in>*{opacity:1}
.js .two.in .crop{transform:rotate(-3deg)}
.js .two.in .pc{transform:rotate(2deg)}
.tw{gap:11px;height:90px;margin-top:44px}
.tw i{width:9px}
.time{width:560px;text-align:center;font-size:18px;opacity:.6;margin:14px 0 0}
.rec{width:560px;display:flex;justify-content:center;margin-top:20px}
.rec i{width:96px;height:96px;border-radius:50%;background:#E0553D;display:grid;place-items:center}
.rec i::after{content:"";width:28px;height:28px;border-radius:14px;background:#fff}
.stamps-k{font-size:18px;font-weight:700;opacity:.7;margin:44px 0 0}
.stamps{display:flex;flex-wrap:wrap;gap:12px 10px;max-width:620px;margin-top:16px}
.stamps span{background:#F8F5EE;border:1px solid rgba(27,26,24,.25);border-radius:6px;padding:9px 18px;font-size:16px}
.seal{display:inline-block;background:#1B1A18;color:#fff;border-radius:26px;padding:13px 32px;font-size:18px;font-weight:700;margin-top:36px}
.js .seal{transform:scale(.8);opacity:0;transition:transform .5s cubic-bezier(.3,1.5,.5,1),opacity .4s}
.js .seal.in{transform:none;opacity:1}
.st{display:flex;gap:14px;margin-top:36px;flex-wrap:wrap}
.st span{border-radius:22px;padding:9px 24px;font-size:16px}
.st .r{background:#E0553D;color:#fff;font-weight:700}
.st .o{background:#F8F5EE;opacity:.85}
.terms a{color:inherit}
.xl{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:0 48px}
.xl a{display:flex;align-items:center;gap:16px;padding:12px 0;border-bottom:1px solid rgba(27,26,24,.1);text-decoration:none;font-size:17px;font-weight:600}
.xl img{width:40px;height:40px;border-radius:9px}
.closing{text-align:center;padding:200px 0 30px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.ew{justify-content:center;gap:8.4px;height:60px;margin-top:70px}
.ew i{width:6px}
.closing .badge{margin-top:40px}
.closing .foot{margin-top:160px}
@media (prefers-reduced-motion:reduce){.js .wv i{animation:none}.js .two>*,.js .seal{opacity:1;transition:none}.js .two .crop{transform:rotate(-3deg)}.js .two .pc{transform:rotate(2deg)}.js .seal{transform:none}}
@media (max-width:820px){
 .hero .w{grid-template-columns:1fr;min-height:0;padding-top:20px}
 .hvis{height:auto;aspect-ratio:620/930;width:100%;container-type:inline-size}
 .hvis .pc{width:64.5cqw;top:8cqw}
 .hvis .ph{left:45cqw;top:21.6cqw;width:53cqw}
 .two{flex-direction:column;align-items:center;gap:40px;margin-top:48px}
 .two .crop,.two .pc{width:min(78vw,340px)}
 .tw{gap:5px;height:70px}.tw i{width:5px}
 .time,.rec{width:auto;max-width:330px}
 .stamps span{font-size:14px;padding:7px 14px}
 .phead{flex-direction:column;align-items:flex-start;gap:6px}
 .xl{grid-template-columns:1fr 1fr;gap:0 20px}
 .xl a{font-size:14px;gap:10px}.xl img{width:32px;height:32px}
 .ew{gap:4px}.ew i{width:4px}
}
"""


def build(k, cur):
    xl = "".join('<li><a href="%s"><img src="%s" alt="" loading="lazy" width="40" height="40"><span class="sf">%s</span></a></li>'
                 % (h, i, n) for _, n, _, h, i in k.others_items("saypost"))
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    stamps = "".join("<span>%s</span>" % s for s in ["年賀", "クリスマス", "寒中見舞い", "旧正月", "バレンタイン", "春", "母の日", "暑中見舞い", "秋", "誕生日", "お礼"])
    body = f"""
<header class="a hero">
 {k.nav('saypost')}
 <div class="w">
  <div data-r>
   <h1>声が聞こえる、<br>はがき。</h1>
   <p class="lead">写真を1枚選んで、ひとこと話すだけ。リンクで送れて、元日の朝や誕生日まで封をしておけます。</p>
   <ul class="tags"><li>無料で使える</li><li>広告なし</li><li>受け取る人はアプリ不要</li></ul>
   {k.badge(cur['store'])}
  </div>
  <div class="hvis">{card()}{k.phone('home', alt='Saypostのはがきを作る画面')}</div>
 </div>
</header>

<section class="sec b">
 <div class="w center">
  <h2 data-r>表は写真。<br>裏は、あなたの声。</h2>
  <div class="two" data-in>{k.crop('web', 65.5, 280.7, 467.8, 664.3, r='6px')}{card()}</div>
 </div>
</section>

<section class="sec a">
 <div class="w row">
  <div data-r>
   <h2>ひとこと、<br>話すだけ。</h2>
   <p class="lead">1分まで。話した言葉は自動で文字になり、あとから直せます。</p>
   {wave(W_TALK, 'tw')}
   <p class="time sf">0:24 / 1:00</p>
   <div class="rec"><i></i></div>
   <p class="stamps-k">季節の切手</p>
   <div class="stamps">{stamps}</div>
  </div>
  {k.phone('back', alt='声を録る画面')}
 </div>
</section>

<section class="sec b">
 <div class="w row rev">
  <div data-r>
   <h2>裏返すと、<br>声が流れる。</h2>
   <p class="lead">リンクをいつものメッセージアプリで送るだけ。受け取る人はブラウザで開き、アプリも登録もいりません。話した言葉が手書きのように裏に浮かび、はがきからそのまま声や文字で返事を送れます。</p>
  </div>
  {k.phone('web', alt='ブラウザで開いたはがき')}
 </div>
</section>

<section class="sec a">
 <div class="w row">
  <div data-r>
   <h2>その日まで、<br>封をする。</h2>
   <p class="lead">年賀状を今日書いて、封をしておけます。リンクは元日の朝に開きます。誕生日など、好きな日にも。</p>
   <span class="seal" data-in>封・1月1日に開く</span>
  </div>
  {k.phone('seal', alt='封をする画面')}
 </div>
</section>

<section class="sec b">
 <div class="w row rev">
  <div data-r>
   <h2>送ったはがきも、<br>届いたはがきも。</h2>
   <p class="lead">送ったはがきも届いたはがきも、ポストに残っていきます。開かれたか、返事が来たかもひと目で分かります。見た目は縦書き・余白・フォト・絵はがきの4種。縦書きは日付が和暦で入ります。</p>
   <div class="st"><span class="r">返事が1通</span><span class="o">✓ 開かれました</span></div>
  </div>
  {k.phone('post', alt='ポストの画面')}
 </div>
</section>

<section class="sec a">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {k.price(['無料のカードは何通でも', 'Proカードは合計3枚まで', '受け取る人はアプリ不要', '広告なし'],
           'Pro', '月額¥500・年額¥4,000',
           ['Proカードを何枚でも', '封をして、その日に開く', '挨拶・本文・名前の書体を選べる（明朝・筆・丸ゴシックなど）', '誕生日と季節の前にお知らせ'],
           extra=terms)}
  <div style="margin-top:100px">{k.faq_block(cur)}</div>
 </div>
</section>

<section class="sec a" style="padding-top:20px">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  <ul class="xl">{xl}</ul>
 </div>
</section>

<section class="b closing">
 <div class="w" data-r>
  <h2>声が聞こえる、<br>はがき。</h2>
  {wave(W_END, 'ew')}
  {k.badge(cur['store'])}
 </div>
 {k.footer(cur)}
</section>
"""
    return k.page("saypost", cur, body, CSS, theme="#EEEAE3")
