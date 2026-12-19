"""Giftline — どのお店の物も、一つのリストに。Figma 45:3225（黄色い付箋・ピンクの値札・お店の行・「これを贈る」）"""

CSS = """
html{background:linear-gradient(#ECEBE8 50%,#F2D64B 50%)}
:root{--bg:#ECEBE8;--ink:#151515}
.g{background:#ECEBE8}.wh{background:#fff}.y{background:#F2D64B}
.hero .w{display:grid;grid-template-columns:1fr 390px;gap:80px;align-items:center;min-height:980px;padding-bottom:60px}
.hero h1{font-size:clamp(34px,4.4vw,64px)}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0;padding:0;list-style:none}
.tags li{background:#fff;border-radius:19px;padding:5px 16px;font-size:15px}
.vis{position:relative;container-type:inline-size;width:390px}
.vis .ph{width:100%}
.note{position:absolute;background:#F2D64B;box-shadow:0 14px 30px -14px rgba(0,0,0,.35);padding:6cqw 6cqw;color:#151515}
.note b{display:block;font-size:4.1cqw}
.note .n{display:block;font-size:22cqw;line-height:1.1;font-weight:700}
.note span{font-size:3.85cqw;opacity:.8}
.n91{left:71.8%;top:31.8%;width:56.4%;height:59cqw;transform:rotate(-4deg)}
.tag{position:absolute;background:#F4BFDD;border-radius:2.6cqw;width:32.6%;height:10.3cqw;display:grid;place-items:center;font-size:4.9cqw;font-weight:600}
.t1{left:-20.5%;top:17.7%;transform:rotate(6deg)}
.t2{left:92.3%;top:8.3%;transform:rotate(-5deg)}
.js .note,.js .tag{opacity:0;transition:opacity .4s,transform .6s cubic-bezier(.3,1.4,.5,1)}
.js .n91{transform:rotate(-14deg) scale(1.2)}
.js .t1{transform:rotate(20deg) translateY(-20px)}.js .t2{transform:rotate(-18deg) translateY(-20px)}
.js .in .note,.js .in .tag{opacity:1}
.js .in .n91{transform:rotate(-4deg)}.js .in .t1{transform:rotate(6deg);transition-delay:.3s}.js .in .t2{transform:rotate(-5deg);transition-delay:.45s}
.shops{margin-top:44px;max-width:560px;display:grid;gap:12px}
.shops div{display:flex;justify-content:space-between;align-items:center;background:#ECEBE8;border-radius:18px;height:72px;padding:0 28px;font-size:18px}
.shops b{font-size:20px}
.shops .add{background:none;border:1px solid rgba(21,21,21,.25);font-size:17px;opacity:.6;font-weight:500}
.link{background:#fff;border-radius:36px;height:72px;display:flex;align-items:center;padding:0 32px;font-size:20px;max-width:560px;margin-top:44px}
.give{display:inline-grid;place-items:center;background:#151515;color:#fff;border-radius:32px;width:240px;height:64px;font-size:20px;font-weight:700;margin-top:28px}
.js .give{transition:transform .25s}
.js .give.in{animation:press 2.6s 1s ease-in-out 2}
@keyframes press{0%,40%,100%{transform:none}48%{transform:scale(.94)}56%{transform:none}}
.n12{position:relative;display:inline-block;background:#F2D64B;box-shadow:0 14px 30px -14px rgba(0,0,0,.35);width:198px;height:207px;padding:30px 22px;margin-top:44px;transform:rotate(4deg)}
.n12 .n{font-size:77px;line-height:1.1;font-weight:700;display:block}
.n12 span{font-size:13.5px;opacity:.8}
.js .n12{opacity:0;transform:rotate(14deg) scale(1.2);transition:opacity .4s,transform .6s cubic-bezier(.3,1.4,.5,1)}
.js .n12.in{opacity:1;transform:rotate(4deg)}
.sub{background:#F2D64B;border-radius:28px;padding:40px 48px;margin-top:48px}
.sub .phead{font-size:22px}.sub ul{list-style:none;padding:0;margin:22px 0 0;font-size:17px;line-height:1.9;opacity:.9}
.terms a{color:inherit}
.closing{text-align:center;padding:180px 0 30px}
.closing h2{font-size:clamp(28px,3.4vw,48px)}
.closing .badge{margin-top:40px}
.closing .foot{margin-top:180px}
@media (prefers-reduced-motion:reduce){.js .note,.js .tag,.js .n12{opacity:1;transition:none}.js .n91{transform:rotate(-4deg)}.js .t1{transform:rotate(6deg)}.js .t2{transform:rotate(-5deg)}.js .n12{transform:rotate(4deg)}.js .give.in{animation:none}}
@media (max-width:820px){
 .hero .w{grid-template-columns:1fr;gap:56px;min-height:0;padding-top:20px}
 .vis{width:min(64vw,300px);justify-self:start;margin-left:8vw}
 .shops div{padding:0 18px;font-size:15px;height:64px}.shops b{font-size:17px}
 .link{font-size:16px;padding:0 22px;height:60px}
 .sub{padding:28px 24px}
 .sub .phead{flex-direction:column;align-items:flex-start;gap:6px}
}
"""


def build(k, cur):
    terms = ('<p class="terms">購読は、期間が終わる24時間前までに解約しない限り自動で更新されます。お支払いはApple Accountに請求されます。'
             '管理と解約は、設定アプリのサブスクリプションからいつでもできます。<br>'
             '<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">利用規約</a> ・ <a href="%s">プライバシーポリシー</a></p>'
             % cur["priv"])
    sub = ('<div class="sub"><div class="phead"><b>月額または年額</b><b class="pp">月額¥600・年額¥4,000</b></div><ul>%s</ul></div>'
           % "".join("<li>%s</li>" % x for x in ["リストをいくつでも", "一緒にリストを書く", "自分の写真をカードにできる",
                                                 "誕生日の前に友達のリストが届く（何日前かを選べる）", "友達が足した物が流れてくる",
                                                 "人ごとの贈り物メモ", "贈る物の合計と予算", "付箋の色を選べる"]))
    body = f"""
<header class="g hero">
 {k.nav('giftline')}
 <div class="w">
  <div data-r>
   <h1>どのお店の物も、<br>一つのリストに。</h1>
   <p class="lead">どのお店の物も一つのリストにまとめて、リンクを一つ送るだけ。友達は登録なしで贈る物を選べます。</p>
   <ul class="tags"><li>広告なし</li><li>メールもパスワードも不要</li><li>贈る人はアプリ不要</li></ul>
   {k.badge(cur['store'])}
  </div>
  <div class="vis" data-in>
   {k.phone('home', alt='Giftlineの欲しい物リストの画面')}
   <div class="tag t1 sf">¥52,800</div><div class="tag t2 sf">¥63,000</div>
   <div class="note n91"><b>誕生日</b><span class="n sf">91</span><span>日・3月14日</span></div>
  </div>
 </div>
</header>

<section class="sec wh">
 <div class="w row rev">
  <div data-r>
   <h2>どのお店からでも、<br>共有するだけ。</h2>
   <p class="lead">Safariや通販アプリの商品ページを共有すると、名前・値段・写真が入ります。同じ物を売っている別のお店も足せるので、贈る人は好きなお店で買えます。</p>
   <div class="shops">
    <div><span class="sf">hollow-audio.shop</span><b class="sf">¥52,800  ↗</b></div>
    <div><span class="sf">marlowsound.com</span><b class="sf">¥52,980  ↗</b></div>
    <div class="add">＋ ほかのお店を足す</div>
   </div>
  </div>
  {k.phone('detail', alt='欲しい物の詳しい画面')}
 </div>
</section>

<section class="sec y">
 <div class="w row">
  <div data-r>
   <h2>リンクを、<br>一つ送るだけ。</h2>
   <p class="lead" style="opacity:.85">リストはシンプルなWebページになります。贈る人にアプリもアカウントもいりません。「これを贈る」を押すので、同じ物が重なりません。</p>
   <div class="link sf">giftline.pages.dev</div>
   <span class="give" data-in>これを贈る</span>
  </div>
  {k.phone('person', alt='友達のリストの画面')}
 </div>
</section>

<section class="sec g">
 <div class="w row rev">
  <div data-r>
   <h2>誰から何が届くかは、<br>当日まで内緒。</h2>
   <p class="lead">届くのは「贈り物が届く予定です」という知らせだけ。贈る人はメッセージつきのカードを添えられて、カードは当日に開きます。</p>
   <div class="n12" data-in><span class="n sf">12</span><span>日</span></div>
  </div>
  {k.phone('arrival', alt='贈り物が届く予定の画面')}
 </div>
</section>

<section class="sec wh">
 <div class="w row">
  <div data-r>
   <h2>誰の誕生日が<br>近いか分かる。</h2>
   <p class="lead">友達のリストをフォローして、誰の誕生日が近いかを見られます。連絡先の誕生日はiPhoneの中だけで使います。もらった物と、お礼をしたかも記録できます。</p>
  </div>
  {k.phone('birthdays', alt='誕生日が近い友達の画面')}
 </div>
</section>

<section class="sec g">
 <div class="w">
  <h2 class="h3">料金のこと</h2>
  {sub}
  {terms}
  <div style="margin-top:100px">{k.faq_block(cur)}</div>
 </div>
</section>

<section class="sec wh">
 <div class="w">
  <h2 class="h3" style="font-size:32px">ほかのアプリ</h2>
  {k.others('giftline', 'grid')}
 </div>
</section>

<section class="y closing">
 <div class="w" data-r>
  <h2>欲しい物は、<br>一つのリストに。</h2>
  {k.badge(cur['store'])}
 </div>
 {k.footer(cur)}
</section>
"""
    return k.page("giftline", cur, body, CSS, theme="#ECEBE8")
