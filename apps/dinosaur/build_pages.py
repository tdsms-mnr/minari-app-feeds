#!/usr/bin/env python3
"""Bonewalk の公式ページ（英・日）。フォルダ名は作業名の dinosaur のまま（ASC のサポートURLがここ）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-12-15 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-12-15）：調査隊 月$2.99・年$19.99（¥500・¥3,000）／探検隊 月$4.99・年$26.99（¥800・¥4,500）／
発掘地 買い切り $3.99（モリソン層 $4.99）・5つのセット $14.99（¥2,500）。
画面＝シミュレーターで撮った素の画面（店頭スクショ figma_v2 の1〜4と同じ画面・2026-12-15）。img/s<番号>_<言語>.jpg
使い方：python3 apps/dinosaur/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Dinosaur/Shared/Theme.swift（紙 #F3EDE2・方眼 #E3D9C9・墨 #2B2522・テラコッタ #C98B6B・深 #5B4B47・カード #FFFDF8）
# dim は「深」。アプリはライトのみ＝ダークモードでも同じ色
LIGHT = {"bezel": "#2B2522", "bg": "#F3EDE2", "surface": "#FFFDF8", "ink": "#2B2522", "dim": "#5B4B47", "track": "#E3D9C9", "accent": "#C98B6B"}
APP = dict(
    slug="dinosaur", name="Bonewalk", app_id="6840854225", privacy="dinosaur", category="HealthApplication",
    sub={"monthly": "2.99", "yearly": "19.99"},
    offers=[("Bonewalk Surveyor (monthly)", "2.99", "Auto-renewing monthly subscription."),
            ("Bonewalk Surveyor (yearly)", "19.99", "Auto-renewing yearly subscription."),
            ("Bonewalk Explorer (monthly)", "4.99", "Auto-renewing monthly subscription."),
            ("Bonewalk Explorer (yearly)", "26.99", "Auto-renewing yearly subscription."),
            ("Five Dig Sites", "14.99", "One-time in-app purchase.")],
    usd_label="", jpy_label="",
    light=LIGHT, dark=LIGHT,
    xapps=["shinkai", "bogday", "farwalk", "aurora", "star"],
)

T = {
    "en": dict(
        title="Bonewalk — dig up dinosaur fossils at real sites with your steps (iPhone)",
        desc="Your steps dig at real fossil sites. Find all six bones and a dinosaur skeleton comes together, ready for your own museum. Steps never leave your iPhone.",
        h1='<span class="lead">Walk,</span> <span class="nb">and fossils turn up.</span>',
        sub="Your steps dig at real fossil sites. Find all six bones and a dinosaur skeleton comes together, ready for your own museum.",
        facts=["No ads", "Steps never leave your iPhone", "No account"],
        hero_shot="s1", hero_alt="Digging at the Hell Creek Formation in Bonewalk: 8,432 steps today",
        statement='<span class="lead">Skull, neck, body, forelimbs, hind limbs, tail.</span> Six bones make one skeleton.',
        splits=[
            ("s2", '<span class="lead">Dig at real</span> <span class="nb">fossil sites.</span>',
             "The Hell Creek Formation (USA) and the Gobi Desert (Mongolia) are free. Each site turns up dinosaurs that were really found there. Small dinosaurs take two or three days; big ones, one to two weeks."),
            ("s3", '<span class="lead">Six bones make</span> <span class="nb">one skeleton.</span>',
             "When all six bones are out, the skeleton comes together. A brush halves the steps to the next bone; a pickaxe brings up the next bone on the spot."),
            ("s4", '<span class="lead">Your finds fill</span> <span class="nb">your museum.</span>',
             "See each one's age, length and when it was found, a short guide with highlights, its size next to a person, and the days and steps it took to dig. Every fact is checked against a source."),
        ],
        free_note="No ads.",
        free_items=["Two real dig sites: Hell Creek Formation and the Gobi Desert",
                    "Steps from Apple Health dig the bones", "Your museum, with a guide for every dinosaur",
                    "The small widget"],
        plans=[
            ("Surveyor", "$2.99/mo · $19.99/yr", "Monthly or yearly.",
             ["Dig two sites at once (your steps count at both)",
              "This week's special specimen: juveniles, eggs and more (one per 20,000 steps a week)",
              "Medium and Lock Screen widgets", "Two tools every month", "Walking calendar"]),
            ("Explorer", "$4.99/mo · $26.99/yr", "Monthly or yearly.",
             ["Dig three sites at once", "Five tools every month", "Open one dig site every month",
              "Redecorate the museum", "Everything in Surveyor"]),
        ],
        extra=("Or add a dig site outright", ["Morrison Formation (USA), Tetori Group (Japan), Jehol Group (China), Kem Kem Group (Morocco) and Dinosaur Park Formation (Canada): each a one-time purchase, or all five as a set ($14.99)",
                                              "Brushes and pickaxes are also sold in the Shop"]),
        faq=[
            ("Where are my steps stored?", "Bonewalk only reads your step count from Apple Health. Nothing leaves your iPhone, and there is no account. See the {priv}."),
            ("My steps don't show up.", "In the Health app, tap your picture at the top right, then Apps (under Privacy) › Bonewalk, and turn on Steps."),
            ("Are the dinosaurs and sites real?", "Yes. Each site turns up dinosaurs that were really found there, and every fact in the museum is checked against a source."),
            ("I bought something on another iPhone.", "Open the Shop tab and tap Restore purchases."),
            ("How do I cancel a subscription?", "In the Settings app, tap your name, then Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">Go for a walk.</span> A bone may be waiting.',
    ),
    "ja": dict(
        title="Bonewalk — 歩いて恐竜の化石を掘る：本当にある発掘地で骨格を組み上げる（iPhone）",
        desc="歩いた歩数で、本当にある発掘地を掘ります。骨が6つそろうと恐竜の骨格が組み上がり、あなたの博物館に並びます。歩数は端末の外に送りません。",
        h1='<span class="lead">歩くと、</span><span class="nb">化石が出てくる。</span>',
        sub="歩いた歩数で、本当にある発掘地を掘ります。骨が6つそろうと恐竜の骨格が組み上がり、あなたの博物館に並びます。",
        facts=["広告なし", "歩数は端末の外に送らない", "アカウント不要"],
        hero_shot="s1", hero_alt="Bonewalkでヘルクリーク層を掘っているところ（今日8,432歩）",
        statement='<span class="lead">頭・首・胴・前あし・後ろあし・尾。</span>6つの骨で、ひとつの骨格。',
        splits=[
            ("s2", '<span class="lead">本当にある</span><span class="nb">発掘地を掘る。</span>',
             "ヘルクリーク層（アメリカ）とゴビ砂漠（モンゴル）は無料です。発掘地ごとに、そこで実際に見つかった恐竜が出てきます。小さな恐竜は2〜3日、大きな恐竜は1〜2週間ほど。"),
            ("s3", '<span class="lead">骨が6つそろうと、</span><span class="nb">骨格になる。</span>',
             "6つの骨が出そろうと、骨格が組み上がります。刷毛は次の骨までの歩数を半分に。つるはしは次の骨をその場で1本出します。"),
            ("s4", '<span class="lead">掘ったものは、</span><span class="nb">博物館に並ぶ。</span>',
             "時代・全長・見つかった年、解説と見どころ、人とくらべた大きさ、掘った日数と歩数が見られます。解説はすべて出典で確かめたものです。"),
        ],
        free_note="広告なし。",
        free_items=["本当にある発掘地2つ：ヘルクリーク層とゴビ砂漠", "ヘルスケアの歩数で骨を掘る",
                    "恐竜ごとの解説つきの博物館", "小さいウィジェット"],
        plans=[
            ("調査隊", "月額¥500・年額¥3,000", "月額または年額。",
             ["同時に2か所を掘る（歩数が2か所に入ります）", "今週の特別な標本（幼体・卵など。週2万歩で1つ）",
              "中とロック画面のウィジェット", "毎月 道具2つ", "歩いた日のカレンダー"]),
            ("探検隊", "月額¥800・年額¥4,500", "月額または年額。",
             ["同時に3か所を掘る", "毎月 道具5つ", "毎月 発掘地を1つ開ける", "博物館の模様替え", "調査隊のすべて"]),
        ],
        extra=("発掘地を買い切りで足す", ["モリソン層（アメリカ）・手取層群（福井）・熱河層群（中国）・ケムケム層群（モロッコ）・ダイナソーパーク層（カナダ）はそれぞれ買い切り。5つまとめたセット（¥2,500）もあります",
                                       "刷毛とつるはしは売店でも買えます"]),
        faq=[
            ("歩数はどこに保存されますか", "Bonewalkはヘルスケアから歩数を読むだけです。iPhoneの外には何も送らず、アカウントもありません。{priv}もご覧ください。"),
            ("歩数が出ません", "ヘルスケアアプリの右上の自分の写真 › プライバシーの「App」 › Bonewalk を開き、歩数をオンにしてください。"),
            ("恐竜や発掘地は本物ですか", "本物です。発掘地ごとに、そこで実際に見つかった恐竜が出てきます。博物館の解説はすべて出典で確かめたものです。"),
            ("別のiPhoneで購入しました", "「売店」のタブを開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">歩きに出よう。</span>骨が待っているかもしれません。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
