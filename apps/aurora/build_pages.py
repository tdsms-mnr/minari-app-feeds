#!/usr/bin/env python3
"""Northwatch の公式ページ（英・日）。フォルダ名は作業名の aurora のまま（ASC のサポートURLがここ）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-12-15：Northwatch Pro 月$3.99・年$24.99／月¥600・年¥4,000）。
画面＝シミュレーターで撮った素の画面（店頭スクショ figma_v2 の1〜5と同じ画面・2026-12-15）。img/s<番号>_<言語>.jpg
使い方：python3 apps/aurora/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Aurora/Aurora/Views/Theme.swift（色はこの6つだけ：地 #050B0A・盤 #0B1A18・光 #48A89A・芯 #CBEFEB・深 #00524D・北 #E5484D）
# dim＝芯62%・track＝芯12%（アプリの sub・line と同じ割合を地に混ぜた値）。北の赤は向きの印だけ＝ページでは使わない
DARK = {"bezel": "#00524D", "bg": "#050B0A", "surface": "#0B1A18", "ink": "#CBEFEB", "dim": "#809896", "track": "#1D2625", "accent": "#48A89A"}
APP = dict(
    slug="aurora", name="Northwatch", app_id="6844412383", privacy="aurora", category="WeatherApplication",
    pro_name="Northwatch Pro", sub={"monthly": "3.99", "yearly": "24.99"},
    usd_label="$3.99/mo · $24.99/yr", jpy_label="月額¥600・年額¥4,000",
    light=DARK, dark=DARK,
    xapps=["star", "whichbloom", "shinkai", "datto", "driftfall"],
)

T = {
    "en": dict(
        title="Northwatch — aurora alerts for your own sky: which way to look, and how high (iPhone)",
        desc="Will tonight's aurora reach your sky? Northwatch shows which way to look and how high, and lets you know only on nights that are dark and clear.",
        h1='<span class="lead">Where in your sky</span> <span class="nb">the aurora will be tonight.</span>',
        sub="Will tonight's aurora reach your sky? Northwatch shows which way to look and how high, and lets you know only on nights that are dark and clear.",
        facts=["No ads", "No account", "Location never sent to the developer"],
        hero_shot="s1", hero_alt="Tonight's outlook in Northwatch: a phone camera can catch it",
        statement='<span class="lead">None, Camera, Eye, Overhead.</span> A four-step outlook for your own place.',
        splits=[
            ("s2", '<span class="lead">When it\'s out,</span> <span class="nb">which way and how high.</span>',
             "The direction and the height above the horizon, on a dial. When it gets dark, the clouds, and the strongest time of the night."),
            ("s3", '<span class="lead">Hold up your iPhone</span> <span class="nb">and turn to face it.</span>',
             "Hold up your iPhone and it shows which way to turn."),
            ("s4", '<span class="lead">The next nights,</span> <span class="nb">and the next chance.</span>',
             "The coming nights, and the next chance up to four weeks ahead."),
            ("s5", '<span class="lead">Alerts only on</span> <span class="nb">dark, clear nights.</span>',
             "Free: an alert for big storms (Kp 7 or more) that should reach your sky. With Northwatch Pro, alerts come only when it's dark and clear, ahead of time and again if it strengthens. You choose how strong it has to be."),
        ],
        free_note="No ads. No account.",
        free_items=["Tonight's four-step outlook for your place", "Direction and height on a dial",
                    "Dark, clouds and the strongest time", "The next nights, up to four weeks ahead",
                    "An alert for big storms (Kp 7 or more) that should reach your sky"],
        pro_note="Monthly or yearly.",
        pro_items=["Alerts only when it's dark and clear", "Alerts ahead of time", "Again if it strengthens",
                   "Choose the strength", "Lock Screen widget with tonight's outlook"],
        faq=[
            ("What do the four steps mean?", "None: not expected. Camera: a phone camera in Night mode can catch it. Eye: visible to the naked eye. Overhead: it spreads overhead."),
            ("Why does it say \"Not expected tonight\" when the forecast elsewhere looks strong?", "Northwatch looks at your own sky: how far south the aurora is expected to reach, when it gets dark where you are, and the clouds. A strong night for the far north may still be below your horizon."),
            ("How far ahead can it see?", "Tonight and the next couple of nights are from the 3-day forecast. Further ahead is a rough guide from the 27-day outlook."),
            ("Is my location sent anywhere?", "Your location is used on your iPhone. It is passed only to Apple, to look up clouds and the place name, and never to the developer. See the {priv}."),
            ("I don't get alerts.", "Check that alerts are on in the app (the bell), and that notifications for Northwatch are allowed in the iPhone Settings app. Alerts come only on nights expected to reach the strength you chose."),
            ("I subscribed on another iPhone.", "Open the subscription screen in the app and tap Restore."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com. Space weather: NOAA Space Weather Prediction Center. Weather: Apple Weather."),
        ],
        closing='<span class="lead">Only go out</span> when it\'s worth it.',
    ),
    "ja": dict(
        title="Northwatch — オーロラ予報と通知：今夜、自分の空のどこに見えるか（iPhone）",
        desc="今夜のオーロラは自分の空まで届くか。どの方角のどのくらいの高さかを示し、暗くて晴れている夜だけお知らせします。",
        h1='<span class="lead">今夜、オーロラは</span><span class="nb">自分の空のどこに。</span>',
        sub="今夜のオーロラは自分の空まで届くか。どの方角のどのくらいの高さかを示し、暗くて晴れている夜だけお知らせします。",
        facts=["広告なし", "アカウント不要", "位置は開発者に送らない"],
        hero_shot="s1", hero_alt="Northwatchの今夜の見込み（カメラなら写る）",
        statement='<span class="lead">見えない・カメラなら写る・目で見える・頭上まで。</span>自分の場所の見込みを4段で。',
        splits=[
            ("s2", '<span class="lead">出ているなら、</span><span class="nb">どの方角のどの高さ。</span>',
             "方角と、地平線からの高さを目盛りで。暗くなる時刻・雲・いちばん強い時間も分かります。"),
            ("s3", '<span class="lead">iPhoneをかざして、</span><span class="nb">そちらを向く。</span>',
             "iPhoneをかざすと、どちらへ向けばいいかが分かります。"),
            ("s4", '<span class="lead">この先の夜と、</span><span class="nb">次の見込み。</span>',
             "この先の夜の見込みと、4週間先までの次の見込み。"),
            ("s5", '<span class="lead">晴れて暗い夜だけ、</span><span class="nb">知らせる。</span>',
             "無料でも、自分の空まで届く大きな嵐（Kp7以上）は知らせます。Northwatch Proなら、晴れて暗い夜だけ前もって知らせ、強まったらもう一度。知らせる強さは自分で決められます。"),
        ],
        free_note="広告なし・アカウント不要。",
        free_items=["自分の場所の今夜の見込み（4段）", "方角と高さの目盛り", "暗くなる時刻・雲・いちばん強い時間",
                    "4週間先までの見込み", "自分の空まで届く大きな嵐（Kp7以上）の知らせ"],
        pro_note="月額または年額。",
        pro_items=["晴れて暗い夜だけ知らせる", "前もって知らせる", "強まったらもう一度", "知らせる強さを選ぶ",
                   "今夜の見込みを出すロック画面のウィジェット"],
        faq=[
            ("4段の見込みはそれぞれ何ですか", "見えない：見込みなし。カメラなら写る：iPhoneのナイトモードで写る。目で見える：肉眼で見える。頭上まで：頭の上まで広がる。"),
            ("ほかの予報では強いのに「今夜は見えない見込み」と出ます", "Northwatchは自分の空を見ています。オーロラがどこまで南に届く見込みか、自分の場所で何時に暗くなるか、雲はどうか。北の果てで強い夜でも、自分の地平線の下にあることがあります。"),
            ("どのくらい先まで分かりますか", "今夜と次の2晩ほどは3日予報から。その先は27日予報からの大まかな目安です。"),
            ("位置はどこかに送られますか", "位置はiPhoneの中で使い、雲と地名を調べるときだけAppleに渡します。開発者には送りません。{priv}もご覧ください。"),
            ("お知らせが届きません", "アプリの中でお知らせ（ベル）がオンか、iPhoneの設定アプリでNorthwatchの通知が許可されているかを確かめてください。お知らせは、選んだ強さに届く見込みの夜だけ来ます。"),
            ("別のiPhoneで購読しました", "アプリの購読の画面を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。宇宙天気：NOAA宇宙天気予報センター。天気：Appleの天気。"),
        ],
        closing='<span class="lead">出かける価値がある夜だけ、</span>空を見に行く。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
