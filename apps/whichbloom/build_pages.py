#!/usr/bin/env python3
"""Whichbloom の公式ページ（英・日）。型は apps/_lp.py（購読のアプリ＝APP["sub"]）。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-12-15：月$3.99・年$23.99／月¥600・年¥4,000・はじめての人は7日間無料）。
★店頭の説明文は年額 $29.99・¥5,000 のまま（12/13 の値下げ前）＝このページは ASC の今の値段。
画面＝シミュレーターで撮った素の画面（店頭スクショ figma_v2 の1〜4と同じ画面・2026-12-15）。img/s<番号>_<言語>.jpg
使い方：python3 apps/whichbloom/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Whichbloom/Shared/Theme.swift の Palette（植物画×春の空気の9色だけ）
# 地＝chip #EEF0E8・面＝cream #FBF8F1・墨 #2B2F2A・薄墨 #6E736A・線 #E6E2D8・セージ #7D8F6A。アプリはライトのみ
LIGHT = {"bezel": "#2B2F2A", "bg": "#EEF0E8", "surface": "#FBF8F1", "ink": "#2B2F2A", "dim": "#6E736A", "track": "#E2DFD5", "accent": "#7D8F6A"}
APP = dict(
    slug="whichbloom", name="Whichbloom", app_id="6844322941", privacy="whichbloom", category="WeatherApplication", guide="which-pollen",
    pro_name="Whichbloom subscription", sub={"monthly": "3.99", "yearly": "23.99"},
    usd_label="$3.99/mo · $23.99/yr", jpy_label="月額¥600・年額¥4,000",
    light=LIGHT, dark=LIGHT,
    xapps=["aurora", "bogday", "star", "datto", "leafday"],
)

T = {
    "en": dict(
        title="Whichbloom — pollen forecast plant by plant: see which plants affect you (iPhone)",
        desc="Today's pollen plant by plant, oak, birch, grasses, ragweed, not one number. Log how you feel in two taps and see which plants line up with your bad days.",
        h1='<span class="lead">Pollen,</span> <span class="nb">plant by plant.</span>',
        sub="Today's pollen for where you are, oak, birch, grasses, ragweed and more, not one number. You don't need a pollen station nearby.",
        facts=["No ads", "Notes stay on your iPhone", "7-day free trial"],
        hero_shot="s1", hero_alt="Whichbloom today: oak is high, birch moderate, grasses low",
        statement='<span class="lead">Not one number.</span> The plants, by name.',
        splits=[
            ("s2", '<span class="lead">Log how you feel</span> <span class="nb">in two taps.</span>',
             "Sneezing, itchy eyes, stuffy nose, runny nose, medicine. Your worst stretch shows up on the pollen calendar."),
            ("s3", '<span class="lead">See which plants</span> <span class="nb">affect you.</span>',
             "After about a week, Whichbloom lines your bad days up against the pollen and shows which plants seem to affect you. They are possibilities, not a diagnosis."),
            ("s4", '<span class="lead">A heads-up</span> <span class="nb">the night before.</span>',
             "When tomorrow is heavy in the plants that affect you, you hear about it the night before. Widgets for the Home Screen and Lock Screen name the plant."),
        ],
        free_note="No ads.",
        free_items=["Today's pollen for your city, plant by plant",
                    "Log how you feel: sneezing, itchy eyes, stuffy nose, runny nose, medicine",
                    "Your worst stretch on the pollen calendar"],
        pro_note="Monthly or yearly. 7-day free trial for new subscribers.",
        pro_items=["See which plants affect you", "A heads-up the night before a day heavy in those plants",
                   "Home Screen and Lock Screen widgets that name the plant",
                   "Pollen for your neighborhood (about 1 km) instead of your city (about 10 km)"],
        faq=[
            ("Is this a diagnosis?", "No. The plants Whichbloom shows are possibilities. To know for sure, ask a doctor about an allergy test."),
            ("Why does it say \"A low-pollen day\"?", "Out of season, most plants release little or no pollen. That is the real forecast, not an error."),
            ("When will I see which plants affect me?", "After about a week of logging, including at least three bad days. {guide}"),
            ("Is my location sent anywhere?", "Only rounded coordinates (about 1 km, or about 10 km if you don't subscribe) are sent to get the pollen forecast. Your notes stay on your iPhone. See the {priv}."),
            ("I don't get the night-before heads-up.", "It is part of the subscription and comes only when a plant that affects you is high tomorrow. Check that it is on in Settings, and that notifications for Whichbloom are allowed in the iPhone Settings app."),
            ("I subscribed on another iPhone.", "Open Settings in the app and tap Restore purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com. Includes pollen data from Google."),
        ],
        closing='<span class="lead">Find the plant</span> behind your bad days.',
    ),
    "ja": dict(
        title="Whichbloom — スギ・ヒノキ花粉予報：自分に効く花粉が記録でわかる（iPhone）",
        desc="今日の花粉を、スギ・ヒノキ・イネ科と植物ごとに。つらさを2タップで残すと、どの植物が自分に効いていそうかが分かります。",
        h1='<span class="lead">今日の花粉を、</span><span class="nb">植物ごとに。</span>',
        sub="スギ・ヒノキ・イネ科と植物ごとに出す花粉予報です。近くに観測所がなくても、いる場所の値が出ます。",
        facts=["広告なし", "記録はiPhoneの中だけ", "7日間無料で試せる"],
        hero_shot="s1", hero_alt="Whichbloomの今日の花粉（植物ごと）",
        statement='<span class="lead">ひとつの数字ではなく、</span>植物の名前で。',
        splits=[
            ("s2", '<span class="lead">つらさは、</span><span class="nb">2タップで残す。</span>',
             "くしゃみ・目のかゆみ・鼻づまり・鼻水・薬を飲んだ。つらかった時期は花粉カレンダーで振り返れます。"),
            ("s3", '<span class="lead">自分に効く植物が</span><span class="nb">分かる。</span>',
             "1週間ほどで、つらかった日と花粉を重ねて、どの植物が自分に効いていそうかが分かります。出す植物は候補で、診断ではありません。"),
            ("s4", '<span class="lead">前の晩に、</span><span class="nb">知らせる。</span>',
             "効く植物が多い日は、前の晩に知らせます。ホーム画面とロック画面のウィジェットにも、植物の名前で出ます。"),
        ],
        free_note="広告なし。",
        free_items=["住んでいる街の今日の花粉を、植物ごとに",
                    "つらさと症状の記録（くしゃみ・目のかゆみ・鼻づまり・鼻水・薬を飲んだ）",
                    "花粉カレンダーで、つらかった時期を振り返る"],
        pro_note="月額または年額。はじめての方は7日間無料。",
        pro_items=["自分に効く植物が分かる", "効く植物が多い日の前の晩に知らせる",
                   "ホーム画面とロック画面のウィジェット（植物の名前で出ます）", "街の単位（約10km）ではなく、約1km単位の花粉"],
        faq=[
            ("診断ですか", "診断ではありません。Whichbloomが出す植物は候補です。確かめるには、医師にアレルギーの検査を相談してください。"),
            ("「花粉の少ない日」と出ます", "季節の外では、ほとんどの植物が花粉をほぼ出しません。不具合ではなく、実際の予報です。"),
            ("自分に効く植物はいつ分かりますか", "記録を始めて1週間ほど、つらかった日が3日以上たまると分かります。{guide}"),
            ("位置はどこかに送られますか", "花粉の予報を取るために、丸めた位置（約1km。購読していなければ約10km）だけを送ります。記録はiPhoneの中に残ります。{priv}もご覧ください。"),
            ("前の晩のお知らせが届きません", "購読の機能で、自分に効く植物が翌日に多いときだけ届きます。アプリの設定で「前の晩に知らせる」がオンか、iPhoneの設定アプリでWhichbloomの通知が許可されているかを確かめてください。"),
            ("別のiPhoneで購読しました", "アプリの設定を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。花粉のデータはGoogleのものを含みます。"),
        ],
        closing='<span class="lead">つらい日の花粉を、</span>名前で知る。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
