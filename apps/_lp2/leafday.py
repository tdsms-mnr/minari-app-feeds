"""Leafday — 節＝鉢の行。しずくはアプリの実画面のボタン（切り抜き）。Figma 44:3992"""

DROP = {"empty": 468, "leaf": 564, "filled": 755}   # leafday__main の中のしずくボタン（x=490・60px角）

CSS = """
:root{--bg:#EEF4EF;--ink:#1F3326;--g:#2F5A43;--p-free:#fff;--p-pro:#2F5A43}
.white{background:#fff}
.hero .row{margin-top:60px}
.kick{color:var(--g);font-size:20px;margin:0 0 18px}
.hero h1{font-size:clamp(32px,4.6vw,68px)}
.pot{display:flex;align-items:center;gap:24px;background:var(--bg);border-radius:32px;padding:26px 32px;margin-bottom:60px}
.white .pot{background:var(--bg)}.mint .pot{background:#fff}
.mint{background:var(--bg)}
.pot .c{width:88px;height:88px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:37px}
.pot b{display:block;font-size:30px;line-height:1.4}
.pot span{font-size:17px}
.pot .tx{flex:1}
.drop{position:relative;width:88px;height:88px;flex:none;cursor:pointer;border:0;padding:0;background:none}
.drop .crop{position:absolute;inset:0;border-radius:50%;transition:opacity .5s}
.drop .crop.f{opacity:0}
.drop.done .crop.f{opacity:1}
.drop.done .crop.e{opacity:0}
.close{background:var(--g);color:#fff;text-align:center;padding:130px 0 24px}
.drops{display:flex;justify-content:center;gap:22px}
.drops .crop{width:64px;height:64px;border-radius:50%}
.close h2{margin-top:56px;font-size:clamp(28px,3.6vw,52px)}
.close .badge{margin:44px auto 0}
.close .foot{margin-top:120px}
@media (max-width:820px){
 .pot{padding:18px;gap:14px;border-radius:24px}
 .pot .c{width:56px;height:56px;font-size:24px}
 .pot b{font-size:19px}.pot span{font-size:13px}
 .drop{width:60px;height:60px}
 .drops{gap:12px}.drops .crop{width:52px;height:52px}
}
"""

JS = """
addEventListener('DOMContentLoaded',()=>{
 document.querySelectorAll('.drop').forEach(d=>d.addEventListener('click',()=>{d.classList.toggle('done');d.closest('.pot').classList.toggle('tapped');}));
 if(!document.documentElement.classList.contains('js')||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 const io=new IntersectionObserver(es=>{for(const x of es){if(x.isIntersecting){io.unobserve(x.target);setTimeout(()=>{x.target.querySelector('.drop').classList.add('done');x.target.classList.add('tapped');},1100);}}},{threshold:.8});
 document.querySelectorAll('.pot[data-auto]').forEach(p=>io.observe(p));
});
"""


def drop(k, state):
    return k.crop("main", 490, DROP[state], 60, 60, cls=state[0] if state != "empty" else "e")


def build(k, cur):
    pots = [
        ("ボストンファーン", "ボ", "#A9B98C", "2日遅れ・4日おき・リビング", "#B5604F", "white", "しずくをタップで、\n水やり済み。",
         "ウィジェットの「水やり」か、一覧のしずくをタップ。\n間違えたら、一覧のしずくをもう一度タップで取り消せます。"),
        ("モンステラ", "モ", "#9DB79A", "今日・7日おき・リビング", "#2F5A43", "mint", "鉢は何個でも。\n写真も付けられる。",
         "名前と水やりの間隔を決めるだけ。写真と部屋は後からでも。\nよくある観葉植物の間隔の目安もあります（あくまで目安。まず土を触って）。"),
        ("サンスベリア", "サ", "#C9A27E", "あと3日・14日おき・寝室", "#2F5A43", "white", "天気で、\n水やりを調整。",
         "外の鉢は、雨の後は1日待ち、暑い日は1日早まります。\n旅行モードなら、留守の間は予定が止まり、帰ったら後ろにずれます。（Pro）"),
    ]
    secs = ""
    for i, (name, ch, col, meta, mcol, bg, h, p) in enumerate(pots):
        auto = ' data-auto="1"' if i < 2 else ""
        secs += f"""
<section class="sec {bg}">
 <div class="w">
  <div class="pot"{auto}><div class="c" style="background:{col}">{ch}</div>
   <div class="tx"><b>{name}</b><span style="color:{mcol}">{meta}</span></div>
   <button class="drop" aria-label="水やり済みにする">{drop(k, 'empty')}{k.crop('main', 490, DROP['filled'], 60, 60, cls='f')}</button></div>
  <h2 data-r>{k.br(h)}</h2>
  <p class="lead" data-r>{k.br(p)}</p>
 </div>
</section>"""
    body = f"""
<header class="hero" style="background:var(--bg)">
 {k.nav('leafday')}
 <div class="w row">
  <div data-r>
   <p class="kick">今日の水やり 3鉢</p>
   <h1>今日水をやる鉢を、<br>ホーム画面に。</h1>
   <p class="lead">ウィジェットのしずくをタップすれば水やり済み。<br>あなたの鉢と、それぞれがあと何日で乾くかだけ。</p>
   {k.badge(cur['store'])}
  </div>
  {k.phone('main', alt='Leafdayの今日の鉢の一覧')}
 </div>
 <div style="height:100px"></div>
</header>
{secs}
<section class="sec mint">
 <div class="w">
  <h2 class="h3">料金について</h2>
  {k.price(['Smallウィジェット：今日の鉢と水やりボタン', '鉢は何個でも・写真も付けられる', 'よくある観葉植物の間隔の目安', '広告なし・アカウント不要'],
           'Leafday Pro', '¥1,300',
           ['Medium・Large・ロック画面のウィジェット', '肥料・葉水・植え替えの予定', '部屋ごとの管理と、部屋を選べるウィジェット', '旅行モード',
            '朝のリマインダー', '天気で水やりを調整', 'iCloud同期', '手入れの振り返り'],
           '買い切り。サブスクではありません。')}
 </div>
</section>

<section class="sec mint" style="padding-top:0">
 <div class="w">{k.faq_block(cur)}</div>
</section>

<section class="sec white">
 <div class="w">
  <h2 class="h3" style="font-size:24px">ほかのアプリ</h2>
  {k.others('leafday', 'grid')}
 </div>
</section>

<section class="close">
 <div class="w">
  <div class="drops" data-r>{drop(k, 'empty')}{k.crop('main', 490, DROP['leaf'], 60, 60)}{drop(k, 'empty')}{k.crop('main', 490, DROP['filled'], 60, 60)}</div>
  <h2>あなたの鉢と、<br>あと何日で乾くかだけ。</h2>
  {k.badge(cur['store'])}
  {k.footer(cur)}
 </div>
</section>
"""
    return k.page("leafday", cur, body, CSS, JS, theme="#EEF4EF")
