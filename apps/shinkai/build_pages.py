#!/usr/bin/env python3
"""Stilldeep の公式ページ（英・日）。フォルダ名は作業名の shinkai のまま（ASC のサポートURLがここ）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-12-15）：観測員 月$2.99・年$19.99（¥500・¥3,000）／船長 月$4.99・年$26.99（¥800・¥4,500）／エリア買い切り $3.99（¥600）。
★旧サポートページの「No subscription」は購読を足す前の記述＝このページで直した。
画面＝~/Shinkai/screenshots/raw_v3（英＝en/・日＝sim_st_*）。
使い方：python3 apps/shinkai/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Shinkai/Shinkai/Theme.swift（地 #0B222F・カード #0D2938・文字 #D9CFC4・灯り #DC8376・まだ会っていない #414249）
# アプリは暗い海だけ＝ライトでも同じ色。dim と track は文字色を地に混ぜた中間色（新しい色相は作らない）
DARK = {"bezel": "#414249", "bg": "#0B222F", "surface": "#0D2938", "ink": "#D9CFC4", "dim": "#878A88", "track": "#2A3C45", "accent": "#DC8376"}
APP = dict(
    slug="shinkai", name="Stilldeep", app_id="6840244345", privacy="shinkai", category="GameApplication",
    sub={"monthly": "2.99", "yearly": "19.99"},
    offers=[("Stilldeep Observer (monthly)", "2.99", "Auto-renewing monthly subscription."),
            ("Stilldeep Observer (yearly)", "19.99", "Auto-renewing yearly subscription with a 1-week free trial."),
            ("Stilldeep Captain (monthly)", "4.99", "Auto-renewing monthly subscription."),
            ("Stilldeep Captain (yearly)", "26.99", "Auto-renewing yearly subscription with a 1-week free trial."),
            ("A sea", "3.99", "One-time in-app purchase.")],
    usd_label="", jpy_label="",
    light=DARK, dark=DARK,
    xapps=["dinosaur", "bogday", "aurora", "star", "ukiyobook"],
)

T = {
    "en": dict(
        title="Stilldeep — keep real deep-sea animals in real deep-sea places (iPhone)",
        desc="Whale bones, hot vents, a shipwreck. Watch animals that really live in eight real deep-sea places, and shine a light to see behaviors that have really been observed. Nothing dies.",
        h1='<span class="lead">Keep real</span> <span class="nb">deep-sea animals.</span>',
        sub="Whale bones, hot vents, a shipwreck. Watch animals that really live in eight real deep-sea places, and come back each day.",
        facts=["No ads", "No gacha", "Nothing dies"],
        hero_shot="home", hero_alt="A whale fall in Monterey Canyon, about 2,900 m down",
        statement='<span class="lead">Nobody starves while you\'re away.</span> No ads, no timers rushing you, no gacha.',
        splits=[
            ("vent", '<span class="lead">Three seas</span> <span class="nb">to begin.</span>',
             "A whale skeleton in Monterey Canyon, a hydrothermal vent on the East Pacific Rise, or a cold seep in the Gulf of Mexico. Choose one animal as your companion and give it a name. As the days pass, new residents arrive in the order they really do."),
            ("dumbo", '<span class="lead">Shine the light.</span>',
             "Drag the light over a resident to see what it does. Every behavior comes from real observations. Your companion grows closer each day you visit."),
            ("journal", '<span class="lead">Keep</span> <span class="nb">a journal.</span>',
             "Everything you find is kept in the journal, with a short true fact. Save the moment as an observation card."),
            ("seas", '<span class="lead">Finish the survey,</span> <span class="nb">choose the next sea.</span>',
             "Record every resident, behavior and visitor in a sea and the survey is complete. Then choose one more sea for free (except the Mariana Trench and Davidson Seamount)."),
        ],
        free_note="No ads. No gacha.",
        free_items=["One starter sea of three, with its animals, behaviors and visitors",
                    "One more sea for free when you finish a survey", "The journal and observation cards",
                    "One red light and one baited camera to start"],
        plans=[
            ("Observer", "$2.99/mo · $19.99/yr", "Yearly starts with a 1-week free trial.",
             ["The away log: photos of who came by while the app was closed", "Medium, large and Lock Screen widgets",
              "A red light and a baited camera every month"]),
            ("Captain", "$4.99/mo · $26.99/yr", "Yearly starts with a 1-week free trial.",
             ["Dive into all 8 seas any time", "The Record Book", "3 red lights and 2 baited cameras every month",
              "Everything in Observer"]),
        ],
        extra=("Or buy a sea outright", ["Each other sea is a one-time purchase ($3.99), or all seven as a set",
                                         "Adding any sea also opens the Home Screen widget",
                                         "Red lights and baited cameras are also sold in the shop"]),
        faq=[
            ("Do the animals go hungry if I don't open the app?", "No. Nothing dies, and nothing is lost while you are away."),
            ("Are the animals and behaviors real?", "Yes. Every resident really lives in that place, and every behavior comes from real observations. The journal keeps a short true fact for each."),
            ("Where is my sea stored?", "Only on your iPhone. There is no account. See the {priv}."),
            ("I can't hear the sea.", "The sound follows your iPhone's silent switch. Turn silent mode off, or check Sound in Settings (gear)."),
            ("I bought a sea or subscribed on another iPhone.", "Open Settings (gear), then Purchases, and tap Restore Purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions. Cancel during the free trial and you won't be charged."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">Come back each day.</span> Someone new may have arrived.',
    ),
    "ja": dict(
        title="Stilldeep — 本当にある深海で、生き物を飼う（iPhone）",
        desc="鯨の骨、熱水の噴き出し口、沈没船。実在する8つの深海で、本当に暮らしている生き物を見守ります。灯りで照らすと、実際に観察された行動が見られます。何も死にません。",
        h1='<span class="lead">本当にある深海で、</span><span class="nb">生き物を飼う。</span>',
        sub="鯨の骨、熱水の噴き出し口、沈没船。実在する8つの深海で、本当に暮らしている生き物を見守ります。",
        facts=["広告なし", "ガチャなし", "何も死なない"],
        hero_shot="home", hero_alt="モントレー海底谷の水深約2,900mに沈んだ鯨の骨",
        statement='<span class="lead">留守にしても、おなかをすかせない。</span>広告も、急かすタイマーも、ガチャもありません。',
        splits=[
            ("vent", '<span class="lead">はじめのエリアは、</span><span class="nb">3つから1つ。</span>',
             "モントレー海底谷の鯨の骨、東太平洋海膨の熱水の噴き出し口、メキシコ湾の冷たい湧き水。1匹を担当に選んで名前を付けます。日がたつと、実際の順番どおりに新しい住人がやって来ます。"),
            ("dumbo", '<span class="lead">灯りで、</span><span class="nb">照らす。</span>',
             "指でなぞって住人を照らすと、ふだんのしぐさが見られます。しぐさはすべて実際に観察されたものです。毎日会いに来ると、担当の子と仲よくなります。"),
            ("journal", '<span class="lead">日誌に</span><span class="nb">残す。</span>',
             "見つけたものは、実際の観察にもとづく短い解説といっしょに日誌に残ります。いまの海は観察カードにして残せます。"),
            ("seas", '<span class="lead">調査を終えると、</span><span class="nb">次のエリアへ。</span>',
             "住人、担当の子のしぐさ、訪問者。エリアの生き物をすべて日誌に残すと調査完了です。次のエリアを1つ、無料で選べます（マリアナ海溝とデビッドソン海山は除きます）。"),
        ],
        free_note="広告なし・ガチャなし。",
        free_items=["はじめのエリア1つ（3つから選ぶ）と、その生き物・しぐさ・訪問者",
                    "調査を終えると、次のエリアを1つ無料で", "日誌と観察カード", "はじめに赤い灯りとベイトカメラが1回分ずつ"],
        plans=[
            ("観測員", "月額¥500・年額¥3,000", "年額は1週間無料で試せます。",
             ["留守のあいだの記録（閉じているあいだに来た生き物を写真に）", "中・大・ロック画面のウィジェット",
              "毎月、赤い灯りとベイトカメラが1回分ずつ"]),
            ("船長", "月額¥800・年額¥4,500", "年額は1週間無料で試せます。",
             ["8つのエリアにいつでも潜れる", "観測の記録帳", "毎月、赤い灯り3回分とベイトカメラ2回分",
              "観測員でできることもすべて"]),
        ],
        extra=("エリアを買い切りで足す", ["ほかのエリアはそれぞれ買い切り（¥600）。7つをまとめたセットもあります",
                                       "エリアを1つ追加すると、ホーム画面のウィジェットも使えます",
                                       "赤い灯りとベイトカメラは売店でも買えます"]),
        faq=[
            ("アプリを開かないと、生き物はおなかをすかせますか", "すかせません。何も死なず、留守のあいだに失われるものもありません。"),
            ("生き物やしぐさは本物ですか", "本物です。住人はどれもその場所に本当に暮らしていて、しぐさはすべて実際に観察されたものです。日誌にはそれぞれ短い解説が残ります。"),
            ("海はどこに保存されますか", "iPhoneの中だけです。アカウントはありません。{priv}もご覧ください。"),
            ("海の音が聞こえません", "音はiPhoneの消音スイッチに従います。消音モードを切るか、設定（歯車）のサウンドを確かめてください。"),
            ("別のiPhoneでエリアを買った・購読しました", "設定（歯車）の「購入」を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。無料体験のあいだに解約すれば、料金はかかりません。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">毎日、会いに来るだけ。</span>新しい住人が来ているかもしれません。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
