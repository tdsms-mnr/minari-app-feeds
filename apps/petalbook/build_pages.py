#!/usr/bin/env python3
"""Petalbook の公式ページ（英・日）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-11-30 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-11-30：$5.99／¥1,000）。画面＝~/Oshibana/store/shots/raw の iPhone 版（アプリの画面は英語のみ＝日本語ページも同じ画面）。
使い方：python3 apps/petalbook/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Oshibana/Oshibana/Theme.swift（右のページ #F2EFE8・ラベル #FBFAF7・墨 #36332E・薄紙まわり #E7E3DA・葉の緑 #7A8C62）
# アプリは紙の地だけ＝ダークモードでも同じ色（色を作らない）。dim は墨を薄めた中間色
LIGHT = {"bezel": "#36332E", "bg": "#F2EFE8", "surface": "#FBFAF7", "ink": "#36332E", "dim": "#7A756C", "track": "#E7E3DA", "accent": "#7A8C62"}
APP = dict(
    slug="petalbook", name="Petalbook", app_id="6838188915", privacy="oshibana", category="LifestyleApplication",
    usd="5.99", usd_label="$5.99", jpy_label="¥1,000",
    light=LIGHT, dark=LIGHT,
    xapps=["awayglass", "ukiyobook", "mantel", "driftfall", "museday"],
)

T = {
    "en": dict(
        title="Petalbook — press a flower you were given, on iPhone (made for iPhone Duo)",
        desc="Photograph a flower someone gave you and fold your phone shut: it is pressed between the pages. Open it days later to find it mounted as a specimen. Pro is a one-time purchase.",
        h1='<span class="lead">Fold a flower</span> <span class="nb">into the book.</span>',
        sub="Photograph a flower someone gave you and fold your phone shut: it is pressed between the pages. Open it days later to find it mounted as a specimen.",
        facts=["No subscription", "No ads", "No account"],
        hero_shot="press", hero_alt="A cosmos pressing in Petalbook, 5 days to go",
        statement='<span class="lead">Made for iPhone Duo.</span> Your phone becomes the book. On other iPhones, tap Press instead of folding.',
        splits=[
            ("box", '<span class="lead">Pressing takes days.</span> <span class="nb">3, 7 or 14.</span>',
             "Counted on the calendar, so you can keep using your phone. When the days are up, the flower is on its mounting sheet with softened colors, paper tape and a label. Every specimen goes into this year's box."),
            ("detail", '<span class="lead">A label,</span> <span class="nb">in your own words.</span>',
             "Write the name yourself, and who gave it to you. The place comes from the photo's location, if it has one. The label keeps the day you picked it and the days it was pressed. Save the specimen as an image."),
        ],
        free_note="No ads. No account.",
        free_items=["Up to 3 flowers. The Example specimen doesn't count", "Labels with the name, who gave it and the place", "Save a specimen as an image"],
        pro_note="One-time purchase, no subscription.",
        pro_items=["As many flowers as you like"],
        faq=[
            ("Where are my photos stored?", "Only on your iPhone. There is no account, and your photos are never uploaded. See the {priv}."),
            ("I bought Pro on another iPhone.", "Open Settings (gear), tap Petalbook Pro, then Restore Purchase."),
            ("Does the Example specimen count toward the 3 flowers?", "No. Only your own flowers count. Delete one and you can press another."),
            ("Does it work on iPhones that don't fold?", "Yes. Tap Press instead of folding the phone."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">Photograph it,</span> close your phone, and wait.',
    ),
    "ja": dict(
        title="Petalbook — もらった花を押し花の標本に（iPhone Duoのために・買い切り）",
        desc="もらった花を撮って閉じると、本のページにはさまります。何日かして開くと、台紙に貼られた標本になっています。Proは買い切り。",
        h1='<span class="lead">閉じると、</span><span class="nb">花が本にはさまる。</span>',
        sub="もらった花を撮って閉じると、本のページにはさまります。何日かして開くと、台紙に貼られた標本になっています。",
        facts=["サブスクなし", "広告なし", "アカウント不要"],
        hero_shot="press", hero_alt="Petalbookで押している途中のコスモス（あと5日）",
        statement='<span class="lead">iPhone Duoのために作りました。</span>スマホがそのまま本になります。ほかのiPhoneでは、閉じる代わりにPressをタップします。',
        splits=[
            ("box", '<span class="lead">押すのに数日。</span><span class="nb">3日・7日・14日。</span>',
             "暦で数えるので、その間もスマホはふつうに使えます。日数がたつと、色が落ち着き、和紙テープで留められ、ラベルのついた標本が台紙にできています。標本は今年の標本箱に入ります。"),
            ("detail", '<span class="lead">ラベルは、</span><span class="nb">自分で書く。</span>',
             "名前と、くれた人を自分で書きます。場所は写真の位置情報から入ります（入っていれば）。摘んだ日と押した期間も残ります。標本は画像で保存できます。"),
        ],
        free_note="広告なし・アカウント不要。",
        free_items=["花は3輪まで。Exampleの標本は数えません", "名前・くれた人・場所のラベル", "標本を画像で保存"],
        pro_note="買い切り・サブスクなし。",
        pro_items=["花の数の上限なし"],
        faq=[
            ("写真はどこに保存されますか", "iPhoneの中だけです。アカウントはなく、写真が外へ送られることはありません。{priv}もご覧ください。"),
            ("別のiPhoneでProを買いました", "設定（歯車）の「Petalbook Pro」を開き、「Restore Purchase」を押してください。"),
            ("Exampleの標本も3輪に数えますか", "数えません。数えるのは自分の花だけです。1輪消せば、また押せます。"),
            ("折りたためないiPhoneでも使えますか", "使えます。閉じる代わりに「Press」をタップします。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">撮って、閉じて、</span>待つだけ。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
