#!/usr/bin/env python3
"""Noodlepass の公式ページ（英・日）。型は apps/_lp.py（購読のアプリ＝APP["sub"]）。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-12-15：Noodlepass Plus 月$3.99・年$23.99／月¥600・年¥4,000）。
画面＝~/Noodlepass/store/raw（英・日）。旧サポートページの文言はよくある質問に移した。
使い方：python3 apps/noodlepass/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Noodlepass/Noodlepass/Design/Theme.swift（地 #F2F1EE・墨 #2B2829・薄墨 #8E8A88・朱 #C2573F）
# アプリはライトのみ＝ダークモードでも同じ色。surface は白に近い紙・track は地を少し沈めた色
LIGHT = {"bezel": "#2B2829", "bg": "#F2F1EE", "surface": "#FBFAF8", "ink": "#2B2829", "dim": "#8E8A88", "track": "#E4E2DD", "accent": "#C2573F"}
APP = dict(
    slug="noodlepass", name="Noodlepass", app_id="6844438283", privacy="noodlepass", category="LifestyleApplication",
    pro_name="Noodlepass Plus", sub={"monthly": "3.99", "yearly": "23.99"},
    usd_label="$3.99/mo · $23.99/yr", jpy_label="月額¥600・年額¥4,000",
    light=LIGHT, dark=LIGHT,
    xapps=["backlabel", "ukiyobook", "bookspine", "mantel", "driftfall"],
)

T = {
    "en": dict(
        title="Noodlepass — a passport for the instant noodles you eat (iPhone)",
        desc="Log every instant noodle pack with your own photo, a score and a note, and watch each country fill up. The new packs of the week arrive every Monday.",
        h1='<span class="lead">A passport</span> <span class="nb">for the instant noodles</span> <span class="nb">you eat.</span>',
        sub="Log each pack with your own photo, watch each country fill up, and see the new packs every Monday.",
        facts=["No ads", "No account", "Photos stay on your iPhone"],
        hero_shot="passport", hero_alt="The Noodlepass passport: 12 countries, 48 packs",
        statement='<span class="lead">A page for each country,</span> stamped with the date of your latest pack.',
        splits=[
            ("scan", '<span class="lead">Scan the barcode,</span> <span class="nb">or type it in.</span>',
             "Find the pack by its barcode, then log it with your own photo, a score out of five and a short note. Fix the name, country, date, photo, score or note any time later."),
            ("week", '<span class="lead">New packs,</span> <span class="nb">every Monday.</span>',
             "The new packs of the week, with release date, country and flavour. Limited and regional packs are marked."),
            ("pack", '<span class="lead">Hear about</span> <span class="nb">the ones you want.</span>',
             "With Noodlepass Plus, watch a pack and get alerts for limited and regional packs, or for new packs from the makers you choose."),
        ],
        free_note="No ads. No account.",
        free_items=["Log packs with your photo, a score and a note", "Your passport: a page and a stamp for each country",
                    "Scan the barcode to find the pack", "The first packs of this week's new releases",
                    "Share your top 10 as an image, export as CSV"],
        pro_note="Monthly or yearly.",
        pro_items=["All of this week's new releases, every Monday", "Alerts for limited and regional packs",
                   "Alerts for new packs from the makers you choose", "Every pack, country by country, with sort and filter"],
        faq=[
            ("Where does the list of packs come from?", "Noodlepass keeps its own list of packs (name, release date, country and flavour) and updates it every Monday. When a barcode is not in the list, only that number is looked up in Open Food Facts, an open food database (Open Database License)."),
            ("A pack I scanned isn't found.", "Many packs sold outside their home country have different barcodes. Tap Type it in and log it by name. You can fix the name, country, date, photo, score and note later."),
            ("Are my photos uploaded?", "No. Your log and photos stay on your iPhone. See the {priv}."),
            ("I don't get alerts.", "Check that notifications for Noodlepass are allowed in the iPhone Settings app, and that the switches are on for the packs or makers you want to hear about."),
            ("I subscribed on another iPhone.", "Open the subscription screen in the app and tap Restore purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">Eat it,</span> photograph it, stamp it.',
    ),
    "ja": dict(
        title="Noodlepass — 食べた即席麺のパスポート（iPhone）",
        desc="食べた袋麺を自分の写真・点数・ひとことで記録して、国ごとのページを埋めていく。毎週月曜には新作が届きます。",
        h1='<span class="lead">食べた即席麺の、</span><span class="nb">パスポート。</span>',
        sub="袋ごとに自分の写真で記録して、国ごとのページを埋めていく。毎週月曜には新作が届きます。",
        facts=["広告なし", "アカウント不要", "写真はiPhoneの中だけ"],
        hero_shot="passport", hero_alt="Noodlepassのパスポート（12か国・48袋）",
        statement='<span class="lead">国ごとのページに、</span>最後に食べた日のスタンプ。',
        splits=[
            ("scan", '<span class="lead">バーコードを読むか、</span><span class="nb">手で入れる。</span>',
             "バーコードで袋を探して、自分の写真・5段階の点数・ひとことで記録します。名前・国・食べた日・写真・点数・ひとことは、あとから直せます。"),
            ("week", '<span class="lead">毎週月曜に、</span><span class="nb">新作が届く。</span>',
             "その週の新作を、発売日・国・味つきで。限定品・地域限定品には印がつきます。"),
            ("pack", '<span class="lead">気になる袋だけ、</span><span class="nb">知らせる。</span>',
             "Noodlepass Plusなら、袋を見張って限定品・地域限定品のお知らせを受け取れます。選んだメーカーの新作も知らせます。"),
        ],
        free_note="広告なし・アカウント不要。",
        free_items=["写真・点数・ひとことで袋を記録", "パスポート：国ごとのページとスタンプ", "バーコードの読み取り",
                    "今週の新作のはじめの数袋", "トップ10の画像シェア・CSVの書き出し"],
        pro_note="月額または年額。",
        pro_items=["毎週月曜の新作をすべて", "限定品・地域限定品のお知らせ", "選んだメーカーの新作のお知らせ",
                   "国ごとのすべての袋（並び替え・絞り込みつき）"],
        faq=[
            ("袋の一覧はどこから来ていますか", "Noodlepassは袋の一覧（名前・発売日・国・味）を自分で持っていて、毎週月曜に更新します。一覧に無いバーコードは、その数字だけをOpen Food Facts（Open Database License）で調べます。"),
            ("読み取った袋が見つかりません", "母国の外で売られている袋は、バーコードが違うことがよくあります。「手で入れる」を押して名前で記録してください。名前・国・食べた日・写真・点数・ひとことは、あとから直せます。"),
            ("写真は外へ送られますか", "送られません。記録と写真はiPhoneの中に残ります。{priv}もご覧ください。"),
            ("お知らせが届きません", "iPhoneの設定アプリでNoodlepassの通知が許可されているか、知らせてほしい袋やメーカーのスイッチが入っているかを確かめてください。"),
            ("別のiPhoneで購読しました", "アプリの購読の画面を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">食べて、撮って、</span>スタンプを押す。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
