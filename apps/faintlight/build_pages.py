#!/usr/bin/env python3
"""Faintlight の公式ページ（英・日）。型は apps/_lp.py（購読のアプリ＝APP["sub"]）。
文言の出どころ＝~/Faintlight/store/listing.json（1.0・2026-12-15）と課金画面。
値段＝ASC（2026-12-15：Faintlight Pro 月$3.99・年$23.99／月¥600・年¥4,000・無料体験なし）。
画面＝~/Faintlight/store/raw（英・日・6.9インチ）を縮めて img/ に。
使い方：python3 apps/faintlight/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Faintlight/Faintlight/Design/Theme.swift（夜 #0E1220・紺 #141A2B・夜の文字 #F2F0F2・霞 #B4C1E3・石板 #2A3450・月 #F0D070）
# アプリは夜の組みが基本＝ライトでもダークでも同じ夜の色
NIGHT = {"bezel": "#0E1220", "bg": "#0E1220", "surface": "#141A2B", "ink": "#F2F0F2", "dim": "#B4C1E3", "track": "#2A3450", "accent": "#F0D070"}
APP = dict(
    slug="faintlight", name="Faintlight", app_id="6847394529", privacy="faintlight", category="LifestyleApplication",
    pro_name="Faintlight Pro", sub={"monthly": "3.99", "yearly": "23.99"},
    usd_label="$3.99/mo · $23.99/yr", jpy_label="月額¥600・年額¥4,000",
    light=NIGHT, dark=NIGHT,
    xapps=["star", "aurora", "nightwick"],
)

T = {
    "en": dict(
        title="Faintlight — a dream journal you speak into (iPhone)",
        desc="Speak your dream the moment you wake. Faintlight writes it down on your iPhone, keeps it in your own iCloud, and never interprets it.",
        h1='<span class="lead">Speak your dream</span> <span class="nb">the moment you wake.</span>',
        sub="Faintlight writes it down on your iPhone and keeps it in your own iCloud. It never interprets your dreams.",
        facts=["No AI reading your dreams", "No account", "No ads"],
        hero_shot="night", hero_alt="Faintlight at night: What did you dream?",
        statement='<span class="lead">Kept,</span> not interpreted.',
        splits=[
            ("dawn", '<span class="lead">Talk,</span> <span class="nb">and it is written down.</span>',
             "Tap the moon and speak. Your voice is turned into words on your iPhone, never sent anywhere. Fix the words later, or write instead."),
            ("widgets", '<span class="lead">Record</span> <span class="nb">from the Lock Screen.</span>',
             "Start recording from the Lock Screen, Control Center or the Action button without opening the app, and stop it from the banner. Widgets show last night's dream and your nights this month."),
            ("detail", '<span class="lead">See who</span> <span class="nb">keeps coming back.</span>',
             "With Faintlight Pro, each person and place you tag shows how many times, and on which nights, it came back."),
        ],
        free_note="No ads. No account.",
        free_items=["Record by voice, written down on your iPhone", "Write a dream instead, and fix the words any time",
                    "Record from the Lock Screen, Control Center and the Action button", "Widgets and a wake-up reminder",
                    "Search, tags, and export everything as a PDF or text", "The Blue Hour sky"],
        pro_note="Monthly or yearly. No free trial.",
        pro_items=["Who and where keep coming back, night by night", "Look back on each month",
                   "Four more skies: Amber Dawn, Mist & Jade, Dusty Mauve, Wisteria",
                   "Reality checks through the day", "Sleep from Apple Health beside each dream"],
        faq=[
            ("Does Faintlight interpret my dreams?", "No. Faintlight only keeps and counts them. Your dreams are never read by AI or by us."),
            ("Where are my dreams kept?", "On your iPhone, and in your own private iCloud if iCloud is on. We can't see them. See the {priv}."),
            ("Which languages can it write down?", "Faintlight uses your iPhone's language, with Apple's speech recognition running on your iPhone. If your language can't be written down on the device, the dream is kept as a recording."),
            ("What if I stop Pro?", "Every dream stays. You can read, record, write and export them all as before."),
            ("I subscribed on another iPhone.", "Open Settings in the app and tap Restore purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">Before it fades,</span> say it out loud.',
    ),
    "ja": dict(
        title="Faintlight — 声で残す夢日記（iPhone）",
        desc="起きてすぐ、声で夢を残す。iPhoneの中で文字にして、あなたのiCloudに残します。夢を解釈することはありません。",
        h1='<span class="lead">起きてすぐ、</span><span class="nb">声で夢を残す。</span>',
        sub="iPhoneの中で文字にして、あなたのiCloudに残します。夢を解釈することはありません。",
        facts=["AIは夢を読まない", "アカウント不要", "広告なし"],
        hero_shot="night", hero_alt="夜のFaintlight：どんな夢を見た？",
        statement='<span class="lead">解釈しない。</span>消えない。',
        splits=[
            ("dawn", '<span class="lead">話すと、</span><span class="nb">文字になる。</span>',
             "月を押して話すだけ。声はiPhoneの中で文字になり、どこにも送りません。あとから文を直したり、文字で書いたりもできます。"),
            ("widgets", '<span class="lead">ロック画面から、</span><span class="nb">録音する。</span>',
             "ロック画面・コントロールセンター・アクションボタンから、アプリを開かずに録音を始めて、帯から止められます。ウィジェットには昨夜の夢と今月の夜の数。"),
            ("detail", '<span class="lead">何度も出てくる</span><span class="nb">人と場所。</span>',
             "Faintlight Proなら、印をつけた人や場所が何回、どの夜に出てきたかが分かります。"),
        ],
        free_note="広告なし・アカウント不要。",
        free_items=["声で録音して、iPhoneの中で文字に", "文字で書くことも、あとから直すことも", "ロック画面・コントロールセンター・アクションボタンから録音",
                    "ウィジェットと起きる時刻の知らせ", "検索・印・PDFやテキストでの書き出し", "「青の時間」の空"],
        pro_note="月額または年額。無料体験はありません。",
        pro_items=["何度も出てくる人と場所を、夜ごとに", "ひと月の振り返り", "4つの空：琥珀の夜明け・霧と翡翠・くすみモーヴ・藤と桜", "昼のあいだの現実確認", "夢の横に、ヘルスケアの睡眠"],
        faq=[
            ("夢を解釈しますか", "しません。Faintlightは夢を残して、数えるだけです。夢をAIや開発者が読むことはありません。"),
            ("夢はどこに残りますか", "iPhoneの中と、iCloudがオンならあなた専用のiCloudに残ります。開発者は見られません。{priv}もご覧ください。"),
            ("どの言葉を文字にできますか", "iPhoneの言語で、iPhoneの中で動くAppleの音声認識を使います。端末の中で文字にできない言語のときは、録音のまま残します。"),
            ("Proをやめたら", "夢はすべて残ります。読む・録音する・書く・書き出すことは、これまでどおりできます。"),
            ("別のiPhoneで購読しました", "アプリの設定を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">消える前に、</span>声にする。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
