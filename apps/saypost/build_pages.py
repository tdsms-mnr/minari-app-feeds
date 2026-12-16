#!/usr/bin/env python3
"""Saypost の公式ページ（英・日）。型は apps/_lp.py（購読のアプリ＝APP["sub"]）。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）。無料とProの範囲＝1.1 の説明文（2026-12-16）と saypost.pages.dev/support。
値段＝ASC（2026-12-15：Saypost Pro 月$2.99・年$23.99／月¥500・年¥4,000）。
画面＝~/Saypost/screenshots/v3（英・日）、home と back は v4（1.1 の新しいホーム・2026-12-16）。はがきの受け取りページ・サポート・プライバシーは自前の saypost.pages.dev のまま。
使い方：python3 apps/saypost/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Saypost/Saypost/Design/Theme.swift（地 #EEEAE3・墨 #1B1A18・薄墨 #7A746B・紙 #FBF9F4・罫 #D9D2C6・朱 #E2583E）
# アプリはライトのみ＝ダークモードでも同じ色
LIGHT = {"bezel": "#1B1A18", "bg": "#EEEAE3", "surface": "#FBF9F4", "ink": "#1B1A18", "dim": "#7A746B", "track": "#D9D2C6", "accent": "#E2583E"}
APP = dict(
    slug="saypost", name="Saypost", app_id="6846631944", privacy="saypost", category="LifestyleApplication", guide="voice-new-year-card",
    privacy_url={"en": "https://saypost.pages.dev/privacy", "ja": "https://saypost.pages.dev/privacy?lang=ja"},
    pro_name="Saypost Pro", sub={"monthly": "2.99", "yearly": "23.99"},
    usd_label="$2.99/mo · $23.99/yr", jpy_label="月額¥500・年額¥4,000",
    light=LIGHT, dark=LIGHT,
    xapps=["giftline", "datto", "mantel", "petalbook", "kotoba"],
)

T = {
    "en": dict(
        title="Saypost — voice postcards: one photo, your voice, sent as a link (iPhone)",
        desc="A postcard they can hear. Pick a photo, say a few words, and send it as a link. They open it in a browser, no app needed. Seal it until New Year's morning or a birthday.",
        h1='<span class="lead">A postcard</span> <span class="nb">they can hear.</span>',
        sub="Pick a photo, say a few words, and send it as a link. Seal it until New Year's morning or a birthday.",
        facts=["Free to use", "No ads", "They don't need the app"],
        hero_shot="home", hero_alt="A New Year postcard in Saypost, with the voice recorder below",
        statement='<span class="lead">The photo is the front.</span> Your voice is the back.',
        splits=[
            ("back", '<span class="lead">Say a</span> <span class="nb">few words.</span>',
             "Up to a minute. Saypost writes your words on the back for you, and you can edit the text. Choose a stamp for the season: New Year, Holidays, Lunar New Year, Valentine's, spring, Mother's Day, summer, autumn, birthdays and thank-yous."),
            ("web", '<span class="lead">They flip it over</span> <span class="nb">and hear you.</span>',
             "Send the link in any messenger. They open it in a browser, with no app and no account. Your words appear on the card like handwriting, and they can reply right from the card, by voice or in a few words."),
            ("seal", '<span class="lead">Seal it</span> <span class="nb">until the day.</span>',
             "Write your New Year card today and seal it. The link opens on New Year's morning, or on the birthday you choose."),
            ("post", '<span class="lead">Every card,</span> <span class="nb">in your Post.</span>',
             "Every card you send and receive stays in your Post. See at a glance which cards were opened and which got a reply. Four looks for every card: Vertical, Quiet, Photo and Postcard."),
        ],
        free_note="No ads. As many thank-you and seasonal cards as you like.",
        free_items=["Thank-you, Thanksgiving, Halloween, spring, summer, autumn and winter cards, as many as you like",
                    "Your first three Pro cards: New Year, Holidays, birthdays, Valentine's, Easter, Mother's Day, Father's Day, graduation and Lunar New Year", "Your words written on the back, editable",
                    "Send it as a link: no app or account for them", "Replies by voice or text, in your Post"],
        pro_note="Monthly or yearly.",
        pro_items=["As many Pro cards as you like", "Sealing a card until the day it opens",
                   "Your choice of fonts for the greeting, your words and the names", "Reminders before birthdays and seasons"],
        faq=[
            ("Does the person I send it to need the app?", "No. They open the link in a browser. No app and no account."),
            ("How do I send a New Year card?", "Choose the New Year card, pick a photo, say a few words and send the link. {guide}"),
            ("Why is a postcard sealed?", "The sender picked an opening date. Until then the page shows only a sealed postcard and a countdown; the photo, voice and message can't be seen by anyone."),
            ("How do I delete a postcard?", "Open it in Saypost on the iPhone you sent it from and choose Delete. The page, photo, voice and all replies are removed, and the link stops working."),
            ("I got a postcard I didn't want.", "Use Report this card at the bottom of the page, or email minariapps@gmail.com with the link. Reports are reviewed within 24 hours."),
            ("What happens to my photo and voice?", "They are kept so the person with the link can open the card, until you delete it. See the {priv}."),
            ("I subscribed on another iPhone.", "Open Saypost Pro in the app and tap Restore purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">One photo.</span> Your voice. Sent.',
    ),
    "ja": dict(
        title="Saypost — 写真と声で送る、はがき・デジタル年賀状（iPhone）",
        desc="声が聞こえる、はがき。写真を1枚選んで、ひとこと話すだけ。リンクで送れて、受け取る人はブラウザで開くだけ。元日の朝や誕生日まで封をしておけます。",
        h1='<span class="lead">声が聞こえる、</span><span class="nb">はがき。</span>',
        sub="写真を1枚選んで、ひとこと話すだけ。リンクで送れて、元日の朝や誕生日まで封をしておけます。",
        facts=["無料で使える", "広告なし", "受け取る人はアプリ不要"],
        hero_shot="home", hero_alt="Saypostで作った縦書きの年賀状と、その下の録音機",
        statement='<span class="lead">表は写真。</span>裏は、あなたの声。',
        splits=[
            ("back", '<span class="lead">ひとこと、</span><span class="nb">話すだけ。</span>',
             "1分まで。話した言葉は自動で文字になり、あとから直せます。季節の切手は、年賀・クリスマス・寒中見舞い・旧正月・バレンタイン・春・母の日・暑中見舞い・秋・誕生日・お礼から選べます。"),
            ("web", '<span class="lead">裏返すと、</span><span class="nb">声が流れる。</span>',
             "リンクをいつものメッセージアプリで送るだけ。受け取る人はブラウザで開き、アプリも登録もいりません。話した言葉が手書きのように裏に浮かび、はがきからそのまま声や文字で返事を送れます。"),
            ("seal", '<span class="lead">その日まで、</span><span class="nb">封をする。</span>',
             "年賀状を今日書いて、封をしておけます。リンクは元日の朝に開きます。誕生日など、好きな日にも。"),
            ("post", '<span class="lead">送ったはがきも、</span><span class="nb">届いたはがきも。</span>',
             "送ったはがきも届いたはがきも、ポストに残っていきます。開かれたか、返事が来たかもひと目で分かります。見た目は縦書き・余白・フォト・絵はがきの4種。縦書きは日付が和暦で入ります。"),
        ],
        free_note="広告なし・お礼や季節のはがきは何通でも。",
        free_items=["お礼・春・暑中見舞い・秋・寒中見舞い・ハロウィン・感謝祭のはがきを何通でも",
                    "年賀・クリスマス・誕生日・バレンタイン・母の日・父の日・卒業・イースター・旧正月のProカードを、合わせて3枚まで", "話した言葉は自動で文字に（あとから直せる）",
                    "リンクで送る：受け取る人はアプリも登録も不要", "返事は声でも文字でも、ポストに届く"],
        pro_note="月額または年額。",
        pro_items=["Proカードを何枚でも", "封をして、その日に開く",
                   "挨拶・本文・名前の書体を選べる（明朝・筆・丸ゴシックなど）", "誕生日と季節の前にお知らせ"],
        faq=[
            ("受け取る人もアプリが要りますか", "要りません。リンクをブラウザで開くだけで、アプリも登録もいりません。"),
            ("年賀状を送るには", "年賀のはがきを選んで写真を入れ、ひとこと話して、リンクで送ります。{guide}"),
            ("はがきに封がされているのはなぜですか", "送った人が開く日を選んでいます。その日までは封をしたはがきとカウントダウンだけが表示され、写真・声・言葉は誰にも見えません。"),
            ("はがきを削除するには", "送ったiPhoneのSaypostではがきを開き、削除を選んでください。ページ・写真・声・返事がすべて消え、リンクも開けなくなります。"),
            ("望まないはがきが届きました", "ページの下の「このはがきを通報」を使うか、リンクを添えてminariapps@gmail.comにメールしてください。通報は24時間以内に確認します。"),
            ("写真と声はどう扱われますか", "リンクを受け取った人がはがきを開けるように、削除するまで保管します。{priv}もご覧ください。"),
            ("別のiPhoneで購読しました", "アプリのSaypost Proの画面を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">写真を1枚。</span>声で、ひとこと。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
