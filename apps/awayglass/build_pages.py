#!/usr/bin/env python3
"""Awayglass の公式ページ（英・日）。型は apps/_lp.py。
文言の出どころ＝ASC の店頭説明文・プロモーション文・サブタイトル（1.0・2026-11-30 取得）と、旧サポートページのよくある質問。
値段＝ASC（2026-11-30：$5.99／¥1,000）。画面＝~/Sunadokei/store/shots/raw の iPhone 版（英・日）。
使い方：python3 apps/awayglass/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Sunadokei/Shared/Theme.swift（石 #46403B→#3A3532→#2F2B29・砂 #E6D0B0・文字 #F2EAE0）と旧サポートページの dim／track
# アプリは暗い地だけ＝ライトモードでも同じ色（色を作らない）
DARK = {"bezel": "#2F2B29", "bg": "#3A3532", "surface": "#46403B", "ink": "#F2EAE0", "dim": "#B5A99C", "track": "#554D47", "accent": "#E6D0B0"}
APP = dict(
    slug="awayglass", name="Awayglass", app_id="6838161061", privacy="sunadokei", category="ProductivityApplication",
    usd="5.99", usd_label="$5.99", jpy_label="¥1,000",
    light=DARK, dark=DARK,
    xapps=["petalbook", "datto", "rowmark", "nightwick", "museday"],
)

T = {
    "en": dict(
        title="Awayglass — an hourglass that runs while your phone is closed (made for iPhone Duo)",
        desc="Awayglass is an hourglass that runs only while your phone is closed or face down. The time it stays shut is the time you spent away from it. Pro is a one-time purchase.",
        h1='<span class="lead">Fold it shut.</span> <span class="nb">The sand falls.</span>',
        sub="An hourglass that runs only while your phone is closed. The time it stays shut is the time you spent away from it.",
        facts=["No subscription", "No ads", "No account"],
        hero_shot="run", hero_alt="The hourglass running in Awayglass",
        statement='<span class="lead">Made for iPhone Duo.</span> Folding and opening are the controls. On other iPhones, lay it face down to start and pick it up to stop.',
        splits=[
            ("today", '<span class="lead">A glass for each day.</span>',
             "Your daily goal is the size of the glass: 3 hours, or anywhere from 1 to 12 with Pro. The longer you stay away, the more sand moves across, until it is a full glass. While it runs, the Lock Screen shows today's time and how full the glass is."),
            ("hist", '<span class="lead">Each day settles</span> <span class="nb">as one layer of sand.</span>',
             "Every day goes into this month's jar, with every day listed below it. Export your history as CSV."),
        ],
        free_note="No ads. No account.",
        free_items=["The hourglass and today's time", "History and CSV export", "A 3-hour glass", "The Lock Screen timer for your first glass"],
        pro_note="One-time purchase, no subscription.",
        pro_items=["The Lock Screen timer, every time", "A glass from 1 to 12 hours"],
        faq=[
            ("Where are my records stored?", "Only on your iPhone. There is no account. See the {priv}."),
            ("I bought Pro on another iPhone.", "Open Settings (gear), tap Awayglass Pro, then Restore Purchase."),
            ("The Lock Screen timer doesn't appear.", "Check that Live Activities are on for Awayglass in the iOS Settings app."),
            ("Does it work on iPhones that don't fold?", "Yes. Lay the phone face down to start, and pick it up to stop."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">There is nothing to start</span> or stop by hand.',
    ),
    "ja": dict(
        title="Awayglass — スマホを閉じている間だけ砂が落ちる砂時計（iPhone Duoのために・買い切り）",
        desc="Awayglassは、スマホを閉じている間だけ砂が落ちる砂時計です。閉じていた時間が、スマホから離れていた時間になります。Proは買い切り。",
        h1='<span class="lead">閉じている間だけ、</span><span class="nb">砂が落ちる。</span>',
        sub="スマホを閉じている間だけ砂が落ちる砂時計です。閉じていた時間が、スマホから離れていた時間になります。",
        facts=["サブスクなし", "広告なし", "アカウント不要"],
        hero_shot="run", hero_alt="Awayglassで砂が落ちている砂時計",
        statement='<span class="lead">iPhone Duoのために作りました。</span>閉じる・開くが、そのまま操作です。ほかのiPhoneでは、伏せて置くと始まり、起こすと止まります。',
        splits=[
            ("today", '<span class="lead">1日にひとつの砂時計。</span>',
             "1日の目標は砂時計の大きさです。無料では3時間、Proなら1〜12時間で選べます。長く離れるほど砂が移り、いっぱいになります。動いている間は、ロック画面に今日の時間と砂のたまり具合が出ます。"),
            ("hist", '<span class="lead">1日が、</span><span class="nb">ひと層の砂に。</span>',
             "1日がひと層の砂になって、今月の瓶に積もります。下に日ごとの一覧があります。履歴はCSVで書き出せます。"),
        ],
        free_note="広告なし・アカウント不要。",
        free_items=["砂時計と今日の時間", "履歴とCSVの書き出し", "3時間の砂時計", "ロック画面のタイマー（最初の1回）"],
        pro_note="買い切り・サブスクなし。",
        pro_items=["ロック画面のタイマーを毎回", "砂時計の大きさを1〜12時間で"],
        faq=[
            ("記録はどこに保存されますか", "iPhoneの中だけです。アカウントはありません。{priv}もご覧ください。"),
            ("別のiPhoneでProを買いました", "設定（歯車）の「Awayglass Pro」を開き、「購入を復元」を押してください。"),
            ("ロック画面にタイマーが出ません", "iPhoneの設定アプリで、Awayglassのライブアクティビティがオンになっているか確かめてください。"),
            ("折りたためないiPhoneでも使えますか", "使えます。伏せて置くと始まり、起こすと止まります。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">始める・止めるの</span>ボタンはありません。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
