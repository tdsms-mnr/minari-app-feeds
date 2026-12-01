#!/usr/bin/env python3
"""Ukiyobook の公式ページ（英・日）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-11-30 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-11-30：$7.99／¥1,300）。画面＝~/Ukiyobook/screenshots/src（アプリの画面は英語のみ＝日本語ページも同じ画面）。
使い方：python3 apps/ukiyobook/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Ukiyobook/Shared/Palette.swift（紙 #F2EEE6・墨 #2D2B29・罫 #D8D0C2・帙の藍 #45597A）
APP = dict(
    slug="ukiyobook", name="Ukiyobook", app_id="6840262337", privacy="ukiyobook", category="LifestyleApplication",
    usd="7.99", usd_label="$7.99", jpy_label="¥1,300",
    ios={"en": "iOS 26 or later", "ja": "iOS 26以降"},
    light={"bezel": "#2D2B29", "bg": "#F2EEE6", "surface": "#FBF9F5", "ink": "#2D2B29", "dim": "#77716A", "track": "#D8D0C2", "accent": "#45597A"},
    dark=None,  # アプリは紙の地だけ＝ダークモードでも同じ色（色を作らない）
    xapps=["museday", "petalbook", "mantel", "bookspine", "nightwick"],
)
APP["dark"] = APP["light"]

T = {
    "en": dict(
        title="Ukiyobook — ukiyo-e wallpapers for iPhone: Hokusai and Hiroshige, pasted into your own album",
        desc="447 Japanese woodblock prints, from the Great Wave to Hiroshige's rain. Set one as your wallpaper and it is pasted into your own album, one print at a time. Pro is a one-time purchase.",
        h1='<span class="lead">Ukiyo-e on your wallpaper,</span> <span class="nb">pasted into your album.</span>',
        sub="447 Japanese woodblock prints, from the Great Wave to Hiroshige's rain. Set one as your wallpaper and it is pasted into your own album, one print at a time.",
        facts=["No subscription", "No ads", "No account"],
        hero_shot="decorate", hero_alt="The Great Wave as a Lock Screen wallpaper in Ukiyobook",
        statement='<span class="lead">In the Edo period,</span> people pasted the prints they bought into albums of their own. Ukiyobook works the same way.',
        splits=[
            ("albums", '<span class="lead">Fill the empty slots.</span> <span class="nb">Paste the last one, get the red seal.</span>',
             "Each print you save to your Lock Screen or Home Screen fills an empty slot in its series. Thirty-six Views of Mount Fuji, One Hundred Famous Views of Edo, the Fifty-three Stations of the Tōkaidō and A Tour of the Waterfalls of the Provinces, every print. Paste the last one, and the spread is stamped with a red seal."),
            ("work", '<span class="lead">Know what you are</span> <span class="nb">looking at.</span>',
             "Every print comes with its title in English and Japanese, the artist, the year, and a short note on what it shows."),
            ("explore", '<span class="lead">Browse by motif.</span>',
             "Waves, yōkai, cats, Mount Fuji, rain, snow, flowers and birds."),
        ],
        free_note="No ads. No account.",
        free_items=["Browse and read all 447 prints", "Save as many wallpapers as you like", "The Thirty-six Views of Mount Fuji album"],
        pro_note="One-time purchase, no subscription.",
        pro_items=["Every series album", "Full-height wallpapers and margin colors", "Your own album of the prints you choose",
                   "Albums on your Home Screen (Medium and Large widgets)"],
        faq=[
            ("How do I set a print as my wallpaper?", "Open a print and tap Save as wallpaper. The wallpaper goes to your photo library. Then, on your Lock Screen, touch and hold, tap +, and choose Photos."),
            ("“Full height” takes a moment the first time.", "Full-height images are larger, so they are downloaded from Apple the first time you use a series. After that they work offline."),
            ("How do I add the widget?", "Touch and hold your Home Screen, tap Edit, then Add Widget, and choose Ukiyobook. The Small widget is free; Medium and Large come with Pro."),
            ("I bought Pro on another iPhone.", "Open the Albums tab, tap any locked album, then Restore purchase."),
            ("Where are my albums stored?", "Only on your iPhone. There is no account. See the {priv}."),
            ("Where do the images come from?", "All prints are in the public domain. Images from the Art Institute of Chicago, The Metropolitan Museum of Art, the Brooklyn Museum and the National Diet Library of Japan."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">No account,</span> no ads, no subscription.',
    ),
    "ja": dict(
        title="Ukiyobook — 浮世絵の壁紙と画帖（北斎・広重の名作を自分の画帖に・買い切り）",
        desc="神奈川沖浪裏から広重の雨まで、浮世絵447点。壁紙に飾った絵が、一枚ずつ自分の画帖に貼られていきます。Proは買い切り。",
        h1='<span class="lead">浮世絵を壁紙に。</span><span class="nb">飾った絵は、</span><span class="nb">自分の画帖へ。</span>',
        sub="神奈川沖浪裏から広重の雨まで、浮世絵447点。壁紙に飾った絵が、一枚ずつ自分の画帖に貼られていきます。",
        facts=["サブスクなし", "広告なし", "アカウント不要"],
        hero_shot="decorate", hero_alt="Ukiyobookで神奈川沖浪裏をロック画面の壁紙に",
        statement='<span class="lead">江戸の人は、</span>買った錦絵を帖に貼り込んで残していました。Ukiyobookも同じです。',
        splits=[
            ("albums", '<span class="lead">空き枠を埋めていく。</span><span class="nb">最後の一枚で、</span><span class="nb">朱の印。</span>',
             "ロック画面やホーム画面に飾った絵が、シリーズの空き枠を一枚ずつ埋めていきます。富嶽三十六景・名所江戸百景・東海道五拾三次・諸国瀧廻りを全図。最後の一枚を貼ると、見開きに朱の印が押されます。"),
            ("work", '<span class="lead">何が描かれているかが</span><span class="nb">分かる。</span>',
             "どの絵にも、題（日本語と英語）・絵師・年・描かれているものの短い解説が付いています。"),
            ("explore", '<span class="lead">モチーフで探す。</span>',
             "波・妖怪・猫・富士・雨・雪・花・鳥。"),
        ],
        free_note="広告なし・アカウント不要。",
        free_items=["447点すべてを見る・解説を読む", "壁紙の保存は何枚でも", "富嶽三十六景の画帖"],
        pro_note="買い切り・サブスクなし。",
        pro_items=["すべてのシリーズの画帖", "縦いっぱいの壁紙と余白の色", "好きな絵だけを集める自分の画帖",
                   "ホーム画面に画帖を（MediumとLargeのウィジェット）"],
        faq=[
            ("壁紙にするには", "作品を開いて「Save as wallpaper」から保存すると、写真アプリに入ります。ロック画面を長押しして＋から「写真」を選んでください。"),
            ("「縦いっぱい」が初回だけ少し待つ", "縦いっぱい用の絵は大きいので、シリーズごとに初めて使うときにAppleから届きます。そのあとは通信なしで使えます。"),
            ("ウィジェットの置き方", "ホーム画面を長押しして「編集」→「ウィジェットを追加」からUkiyobookを選びます。Smallは無料、MediumとLargeはProで使えます。"),
            ("別のiPhoneでProを買いました", "「Albums」タブで鍵のかかった画帖を開き、「Restore purchase」を押してください。"),
            ("画帖はどこに保存されますか", "iPhoneの中だけです。アカウントはありません。{priv}もご覧ください。"),
            ("絵の出どころは", "絵はすべてパブリックドメインです。画像はシカゴ美術館・メトロポリタン美術館・ブルックリン美術館・国立国会図書館のものを使っています。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">アカウントなし、</span>広告なし、サブスクなし。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
