#!/usr/bin/env python3
"""Bogday の公式ページ（英・日）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-12-15）：栽培家 月$3.99・年$24.99（¥600・¥4,000）／温室の主 月$4.99・年$29.99（¥800・¥5,000）／ハエトリグサの品種棚 $3.99（¥600）。
★店頭の説明文は12/13の値段の変更前のまま（栽培家 年$29.99・温室の主 月$7.99 年$59.99）＝このページは ASC の今の値段。
画面＝シミュレーターで撮った素の画面（店頭スクショ store/en_1〜5 と同じ画面・2026-12-15）。img/s<番号>_<言語>.jpg
使い方：python3 apps/bogday/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Bogday/Bogday/Design/Theme.swift（12/6 彩度を下げた版：赤 #C0675A・淡い緑 #EEF1E8・線 #DDE3D3・墨 #2A3A30・薄墨 #5F6B63・クリーム #F8F6EF）
# アプリはライトのみ＝ダークモードでも同じ色
LIGHT = {"bezel": "#2A3A30", "bg": "#EEF1E8", "surface": "#F8F6EF", "ink": "#2A3A30", "dim": "#5F6B63", "track": "#DDE3D3", "accent": "#C0675A"}
APP = dict(
    slug="bogday", name="Bogday", app_id="6843998904", privacy="bogday", category="GameApplication",
    sub={"monthly": "3.99", "yearly": "24.99"},
    offers=[("Bogday Grower (monthly)", "3.99", "Auto-renewing monthly subscription."),
            ("Bogday Grower (yearly)", "24.99", "Auto-renewing yearly subscription."),
            ("Bogday Greenhouse Keeper (monthly)", "4.99", "Auto-renewing monthly subscription."),
            ("Bogday Greenhouse Keeper (yearly)", "29.99", "Auto-renewing yearly subscription."),
            ("Flytrap cultivar shelf", "3.99", "One-time in-app purchase.")],
    usd_label="", jpy_label="",
    light=LIGHT, dark=LIGHT,
    xapps=["shinkai", "dinosaur", "leafday", "whichbloom", "petalbook"],
)

T = {
    "en": dict(
        title="Bogday — grow a Venus flytrap, pitcher plants and butterworts on your windowsill (iPhone)",
        desc="A quiet carnivorous plant garden on your windowsill. Care for your plants once a day, watch the bugs they catch, and read what they write in their diary.",
        h1='<span class="lead">Grow flytraps</span> <span class="nb">by your window.</span>',
        sub="A Venus flytrap, pitcher plants and butterworts on a windowsill. Care for them once a day, and the bugs come on their own.",
        facts=["No ads", "Plants never die", "Real seasons"],
        hero_shot="s2", hero_alt="A windowsill of carnivorous plants in Bogday, summer",
        statement='<span class="lead">Water, sun and the tray.</span> Once a day.',
        splits=[
            ("s1", '<span class="lead">The bugs come</span> <span class="nb">on their own.</span>',
             "Watch each plant catch ants, flies, spiders and gnats. Start with one pot; a new one arrives every 7 days."),
            ("s3", '<span class="lead">Your plants</span> <span class="nb">keep a diary.</span>',
             "Five personalities, each with its own voice. Read what each plant writes about its day."),
            ("s4", '<span class="lead">In winter,</span> <span class="nb">they really sleep.</span>',
             "The plants follow the real seasons of your hemisphere. Flytraps and Sarracenia sleep through winter, and butterworts switch to winter leaves."),
            ("s5", '<span class="lead">Cross them.</span> <span class="nb">Raise your own.</span>',
             "Cross two plants and raise the seedlings. Fill a field guide of plants and the creatures that visit them."),
        ],
        free_note="No ads.",
        free_items=["One pot to start, and a new one every 7 days", "Care once a day: water, sun and the tray",
                    "Bugs to watch, and a diary for every plant", "Cross two plants and raise the seedlings",
                    "A field guide of plants and visiting creatures"],
        plans=[
            ("Grower", "$3.99/mo · $24.99/yr", "Monthly or yearly.",
             ["More tools and more kinds of bugs", "2 cross slots", "A rare visitor every week",
              "Medium and Lock Screen widgets", "Export the diary and plant cards"]),
            ("Greenhouse Keeper", "$4.99/mo · $29.99/yr", "Monthly or yearly.",
             ["Everything in Grower", "A Nepenthes greenhouse", "3 cross slots",
              "Pick one cultivar seedling every month", "Redecorate the windowsill: 10 windows, summer and winter"]),
        ],
        extra=("One-time purchase", ["Flytrap cultivar shelf: 6 named cultivars ($3.99)"]),
        faq=[
            ("Can my plant die if I forget?", "No. Plants in Bogday never die. If you skip care, they are a little less lively for a few days."),
            ("Why is my plant asleep?", "Flytraps and Sarracenia go dormant in winter, as they do in the wild. They wake up in spring."),
            ("Why can't I cross two plants?", "Only plants of the same kind can be crossed. Each cross uses a slot until you pick a seedling."),
            ("Is any of my data sent anywhere?", "No. Your garden stays on your iPhone. See the {priv}."),
            ("I subscribed on another iPhone.", "Open the Shop in the app and tap Restore purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">A quiet garden</span> on your windowsill.',
    ),
    "ja": dict(
        title="Bogday — 食虫植物を窓辺で育てる：ハエトリグサの育成ゲーム（iPhone）",
        desc="ハエトリグサやサラセニア、ムシトリスミレを窓辺で育てる。世話は1日1回。虫をつかまえる様子を眺めて、植物が書く日記を読む。",
        h1='<span class="lead">食虫植物を、</span><span class="nb">窓辺で育てる。</span>',
        sub="ハエトリグサやサラセニア、ムシトリスミレを窓辺で。世話は1日1回、虫はひとりでにやってきます。",
        facts=["広告なし", "植物は枯れない", "本物の季節"],
        hero_shot="s2", hero_alt="Bogdayの夏の窓辺と食虫植物の鉢",
        statement='<span class="lead">水やり・日なた・腰水。</span>1日1回だけ。',
        splits=[
            ("s1", '<span class="lead">虫は、</span><span class="nb">ひとりでにやってくる。</span>',
             "アリ・ハエ・クモ・コバエをつかまえる様子を眺めます。最初は1鉢から。7日ごとに鉢が届きます。"),
            ("s3", '<span class="lead">植物が、</span><span class="nb">日記を書く。</span>',
             "性格は5つ、口調もそれぞれ。植物がその日のことを書いた日記を読めます。"),
            ("s4", '<span class="lead">冬は、</span><span class="nb">本当に眠る。</span>',
             "季節は、住んでいる半球の本物の暦どおりに進みます。ハエトリグサとサラセニアは冬に眠り、ムシトリスミレは冬の葉に替わります。"),
            ("s5", '<span class="lead">交配して、</span><span class="nb">自分の株を育てる。</span>',
             "2つの株を交配して、実生を育てます。植物と、訪ねてくる生きものの図鑑を埋めていきます。"),
        ],
        free_note="広告なし。",
        free_items=["最初は1鉢から。7日ごとに鉢が届く", "世話は1日1回（水やり・日なた・腰水）",
                    "虫を眺める・植物の日記を読む", "2つの株を交配して実生を育てる", "植物と、訪ねてくる生きものの図鑑"],
        plans=[
            ("栽培家", "月額¥600・年額¥4,000", "月額または年額。",
             ["道具と虫の種類が増える", "交配の枠2", "今週のめずらしい生きもの", "中とロック画面のウィジェット",
              "日記と株のカードの書き出し"]),
            ("温室の主", "月額¥800・年額¥5,000", "月額または年額。",
             ["栽培家のぜんぶ", "ウツボカズラの温室", "交配の枠3", "毎月、品種の苗を1つ選んで迎える",
              "窓辺の模様替え（10か所・夏と冬）"]),
        ],
        extra=("買い切り", ["ハエトリグサの品種棚：名前の付いた品種6つ（¥600）"]),
        faq=[
            ("世話を忘れると枯れますか", "枯れません。Bogdayの植物は枯れることがありません。世話を休むと、数日だけ少し元気がなくなります。"),
            ("植物が眠っています", "ハエトリグサとサラセニアは、自然と同じように冬に休眠します。春になると目を覚まします。"),
            ("2つの株を交配できません", "交配できるのは同じ仲間の株どうしです。交配は、実生を選ぶまで枠を1つ使います。"),
            ("データはどこかに送られますか", "送られません。窓辺はiPhoneの中に残ります。{priv}もご覧ください。"),
            ("別のiPhoneで購読しました", "アプリの「ショップ」を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">窓辺の、</span>しずかな食虫植物の庭。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
