#!/usr/bin/env python3
"""Giftline の公式ページ（英・日）。型は apps/_lp.py（購読のアプリ＝APP["sub"]）。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）と giftline.pages.dev/support。
値段＝ASC（2026-12-15：Giftline Pro 月$3.99・年$23.99／月¥600・年¥4,000）。
画面＝~/Giftline/screenshots/raw2（英・日）。プライバシー・サポートは自前の giftline.pages.dev のまま。
使い方：python3 apps/giftline/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Giftline/Giftline/Design/Theme.swift（地 #ECECEA・墨 #151515・薄墨 #6B6B68・紙 #F3F3F1・線 #CFCFCB）
# 差し色（レモン・ピンク）は地の上で文字にすると読めない＝見出しの強調も墨。アプリはライトのみ
LIGHT = {"bezel": "#151515", "bg": "#ECECEA", "surface": "#F7F7F5", "ink": "#151515", "dim": "#6B6B68", "track": "#DCDCD8", "accent": "#151515"}
APP = dict(
    slug="giftline", name="Giftline", app_id="6845410453", privacy="giftline", category="LifestyleApplication",
    privacy_url={"en": "https://giftline.pages.dev/privacy", "ja": "https://giftline.pages.dev/privacy"},
    pro_name="Giftline Pro", sub={"monthly": "3.99", "yearly": "23.99"},
    usd_label="$3.99/mo · $23.99/yr", jpy_label="月額¥600・年額¥4,000",
    light=LIGHT, dark=LIGHT,
    xapps=["saypost", "datto", "savebar", "mantel", "noodlepass"],
)

T = {
    "en": dict(
        title="Giftline — one wishlist for every shop, shared with one link (iPhone)",
        desc="Put what you want from any shop on one list and send one link. Friends pick a gift without signing up, and who gave what stays a secret until the day.",
        h1='<span class="lead">One wishlist</span> <span class="nb">for every shop.</span>',
        sub="Put what you want from any shop on one list and send one link. Friends pick a gift without signing up.",
        facts=["No ads", "No email or password", "Givers don't need the app"],
        hero_shot="home", hero_alt="A Giftline wishlist with a birthday sticky note: 91 days",
        statement='<span class="lead">Who gave what</span> stays a secret until the day.',
        splits=[
            ("detail", 'Share it from <span class="nb">any shop.</span>',
             "Share a product page from Safari or a shopping app to Giftline. The name, price and photo fill in. Add more shops for the same thing, so givers can buy wherever they like."),
            ("person", 'Send <span class="nb">one link.</span>',
             "Your list becomes a simple web page. Givers don't need the app or an account. They tap \"I'll give this\", so nobody buys the same thing twice."),
            ("arrival", 'A card that opens <span class="nb">on the day.</span>',
             "You only hear that a gift is on its way. Givers can add a card with a message, and it opens on the day."),
            ("birthdays", 'See whose birthday <span class="nb">is coming.</span>',
             "Follow friends' lists and see whose birthday is next. Birthdays from your contacts stay on your iPhone. Keep a record of what you received, and whether you said thanks."),
        ],
        free_note="No ads. No email or password.",
        free_items=["A wishlist from any shop, shared with one link", "Givers pick without signing up, and nothing is bought twice",
                    "Cards that open on the day", "Friends' lists and upcoming birthdays", "A record of gifts received and thanks"],
        pro_note="Monthly or yearly.",
        pro_items=["Unlimited lists", "Edit a list together", "Turn your own photo into a card",
                   "Friends' lists arrive before birthdays, as many days before as you pick", "See what friends add",
                   "Gift ideas for each person", "Totals and budget", "Pick your sticky note color"],
        faq=[
            ("Do the people I send my list to need the app?", "No. Your list opens as a simple web page. Givers don't need the app or an account."),
            ("Will I find out what I'm getting?", "No. You only hear that a gift is on its way. Who and what stay a secret until the day."),
            ("What happens to my contacts' birthdays?", "They are used only on your iPhone. See the {priv}."),
            ("Someone posted something objectionable.", "You can report or block anyone in the app, or write to minariapps@gmail.com. Reports are reviewed within 24 hours."),
            ("Can I delete my account?", "Yes, in the app's settings."),
            ("I subscribed on another iPhone.", "Open Settings in the app and tap Restore purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">Make the list.</span> Send one link.',
    ),
    "ja": dict(
        title="Giftline — どのお店の物も一つの欲しいものリストに（iPhone）",
        desc="どのお店の物も一つのリストにまとめて、リンクを一つ送るだけ。友達は登録なしで贈る物を選べて、誰から何が届くかは当日まで内緒です。",
        h1='<span class="lead">どのお店の物も、</span><span class="nb">一つのリストに。</span>',
        sub="どのお店の物も一つのリストにまとめて、リンクを一つ送るだけ。友達は登録なしで贈る物を選べます。",
        facts=["広告なし", "メールもパスワードも不要", "贈る人はアプリ不要"],
        hero_shot="home", hero_alt="誕生日まで91日の付箋がついたGiftlineの欲しいものリスト",
        statement='<span class="lead">誰から何が届くかは、</span>当日まで内緒。',
        splits=[
            ("detail", 'どのお店からでも、<span class="nb">共有するだけ。</span>',
             "Safariや通販アプリの商品ページを共有すると、名前・値段・写真が入ります。同じ物を売っている別のお店も足せるので、贈る人は好きなお店で買えます。"),
            ("person", 'リンクを、<span class="nb">一つ送るだけ。</span>',
             "リストはシンプルなWebページになります。贈る人にアプリもアカウントもいりません。「これを贈る」を押すので、同じ物が重なりません。"),
            ("arrival", 'カードは、<span class="nb">当日に開く。</span>',
             "届くのは「贈り物が届く予定です」という知らせだけ。贈る人はメッセージつきのカードを添えられて、カードは当日に開きます。"),
            ("birthdays", '誰の誕生日が<span class="nb">近いか分かる。</span>',
             "友達のリストをフォローして、誰の誕生日が近いかを見られます。連絡先の誕生日はiPhoneの中だけで使います。もらった物と、お礼をしたかも記録できます。"),
        ],
        free_note="広告なし・メールアドレスもパスワードも不要。",
        free_items=["どのお店の物も一つのリストに・リンクで共有", "贈る人は登録なしで選べて、同じ物が重ならない",
                    "当日に開くカード", "友達のリストと近い誕生日", "もらった物とお礼の記録"],
        pro_note="月額または年額。",
        pro_items=["リストをいくつでも", "一緒にリストを書く", "自分の写真をカードにできる",
                   "誕生日の前に友達のリストが届く（何日前かを選べる）", "友達が足した物が流れてくる",
                   "人ごとの贈り物メモ", "贈る物の合計と予算", "付箋の色を選べる"],
        faq=[
            ("リストを送る相手もアプリが要りますか", "要りません。リストはシンプルなWebページで開きます。贈る人にアプリもアカウントもいりません。"),
            ("何が届くか分かってしまいますか", "分かりません。届くのは「贈り物が届く予定です」という知らせだけで、誰から何が届くかは当日まで内緒です。"),
            ("連絡先の誕生日はどう使われますか", "iPhoneの中だけで使います。{priv}もご覧ください。"),
            ("不快な投稿を見つけました", "アプリの中で誰でも通報・ブロックできます。minariapps@gmail.comへのメールでも受け付けます。通報は24時間以内に確認します。"),
            ("アカウントは削除できますか", "できます。アプリの設定から削除してください。"),
            ("別のiPhoneで購読しました", "アプリの設定を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">リストを作って、</span>リンクを一つ。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
