#!/usr/bin/env python3
"""Star の公式ページ（英・日）。型は apps/_lp.py（購読のアプリ＝APP["sub"]）。
文言の出どころ＝ASC の店頭説明文・サブタイトル（1.0・2026-12-15 取得。プロモーション文はふたご座流星群の時期ものなので使わない）と、旧サポートページのよくある質問。
値段＝ASC（2026-12-15：Star Pro 月$4.99・年$34.99／月¥800・年¥6,000。買い切り＝古い星図$2.99・夜の音$1.99）。
画面＝シミュレーターで撮った素の画面（店頭スクショ figma_v2 の1〜5と同じ画面・2026-12-15）。img/s<番号>_<言語>.jpg
使い方：python3 apps/star/build_pages.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _lp import build  # noqa: E402

# 色＝~/Star/Star/Views/SkyCanvas.swift（空の上 #1B1F2A・地平 #3A3140・紙 #F3EEE4・惑星の金 #F4D9A0）
# アプリは夜空だけ＝ライトでも同じ色。surface・dim・track は紙の色を空の色に混ぜた中間色
DARK = {"bezel": "#3A3140", "bg": "#1B1F2A", "surface": "#282B35", "ink": "#F3EEE4", "dim": "#9D9B9A", "track": "#343743", "accent": "#F4D9A0"}
APP = dict(
    slug="star", name="Star", app_id="6841284161", privacy="star", category="EducationalApplication",
    pro_name="Star Pro", sub={"monthly": "4.99", "yearly": "34.99"},
    usd_label="$4.99/mo · $34.99/yr", jpy_label="月額¥800・年額¥6,000",
    light=DARK, dark=DARK,
    xapps=["aurora", "shinkai", "museday", "datto", "driftfall"],
)

T = {
    "en": dict(
        title="Star — tonight's real sky, from your room, with meteor shower alerts (iPhone)",
        desc="Star draws the real sky above where you are, right now, recalculated on your iPhone every minute. Meteor shower peaks and new moon nights, with an alert only on clear nights.",
        h1='<span class="lead">The real sky tonight,</span> <span class="nb">from your room.</span>',
        sub="Star draws the real sky above where you are, right now. It's the same sky as the one outside your window.",
        facts=["No ads", "Location never sent to the developer", "Calculated on your iPhone"],
        hero_shot="s1", hero_alt="Tonight's sky in Star, with constellation names",
        statement='<span class="lead">Recalculated every minute,</span> on your iPhone.',
        splits=[
            ("s2", '<span class="lead">Alerts only</span> <span class="nb">on good nights.</span>',
             "Meteor shower peaks and new moon nights, listed by date. With Star Pro, an alert comes an hour before the start, only on clear nights with little moonlight."),
            ("s3", '<span class="lead">The same sky,</span> <span class="nb">with someone far away.</span>',
             "Invite someone over FaceTime or Messages. A soft ring shows where they're looking, and a shooting star crosses both screens at the same moment. People you invite join for free."),
            ("s4", '<span class="lead">Gaze through</span> <span class="nb">an old star atlas.</span>',
             "An engraving-style look with constellation figures. Try it on the spot. Look up with night music or the sound of waves."),
            ("s5", '<span class="lead">Draw the sky</span> <span class="nb">of a night to remember.</span>',
             "The sky of a birthday or an anniversary. Save any sky to Photos as an image, or keep it on the Home Screen, Lock Screen and StandBy."),
        ],
        free_note="No ads.",
        free_items=["Tonight's real sky. Tap a star or the moon for its name and when it sets",
                    "Constellation lines and names", "Meteor shower peaks and new moon nights, by date",
                    "A Night to Remember", "Small widgets"],
        pro_note="Monthly or yearly.",
        pro_items=["Good-night alerts", "Look together", "Images without the watermark", "StandBy",
                   "Large widgets and Lock Screen", "All sounds"],
        faq=[
            ("Is my location sent anywhere?", "Never to the developer. The sky is calculated on your iPhone. Only to look up the weather and place names, a location rounded to about 1 km is shared with Apple. See the {priv}."),
            ("I don't get good-night alerts.", "Alerts are part of Star Pro and come only on clear nights with little moonlight. Check that \"Alert me on good nights\" is on in Good Nights, and that notifications for Star are allowed in the iPhone Settings app."),
            ("How do I look together?", "Tap Together at the bottom of the screen to invite someone over FaceTime or Messages. Inviting needs Star Pro; people you invite join for free."),
            ("I bought on another iPhone.", "Open the menu, go to Settings and tap Restore purchases."),
            ("How do I cancel my subscription?", "Open the iPhone Settings app › your name › Subscriptions."),
            ("How can I contact you?", "Email minariapps@gmail.com."),
        ],
        closing='<span class="lead">Too cold to go out?</span> Look up from your room.',
    ),
    "ja": dict(
        title="Star — 今夜の本物の星空を部屋で・流星群の見ごろ通知（iPhone）",
        desc="今いる場所の上にある、いまの本物の空を描きます。星の位置はiPhoneの中で1分ごとに計算し直します。流星群の極大や新月の夜を並べ、晴れた夜だけ知らせます。",
        h1='<span class="lead">今夜の本物の空を、</span><span class="nb">部屋で。</span>',
        sub="今いる場所の上にある、いまの本物の空を描きます。窓の外と同じ空です。",
        facts=["広告なし", "位置は開発者に送らない", "iPhoneの中で計算"],
        hero_shot="s1", hero_alt="Starで見る今夜の空と星座の名前",
        statement='<span class="lead">星の位置は1分ごとに、</span>iPhoneの中で計算し直します。',
        splits=[
            ("s2", '<span class="lead">見ごろの夜だけ、</span><span class="nb">知らせる。</span>',
             "流星群の極大や新月の夜を、これからの日付で並べます。Star Proなら、晴れて月明かりが少ない夜だけ、始まる1時間前にお知らせします。"),
            ("s3", '<span class="lead">離れた人と、</span><span class="nb">同じ空を。</span>',
             "FaceTimeやメッセージで招くと、離れた人と同じ空を見られます。相手が見ている向きは光の輪で分かり、二人の画面に同じ瞬間に流れ星が流れます。招かれた人は無料で参加できます。"),
            ("s4", '<span class="lead">古い星図で、</span><span class="nb">眺める。</span>',
             "版画の星座の絵で眺める着せ替え。その場で試せます。夜の音楽や波の音を流しながら眺められます。"),
            ("s5", '<span class="lead">あの日の</span><span class="nb">夜空を描く。</span>',
             "生まれた日や記念日の夜空を描きます。空は画像にして写真に保存でき、ホーム画面・ロック画面・スタンバイのウィジェットにも置けます。"),
        ],
        free_note="広告なし。",
        free_items=["今夜の本物の空。星や月を触ると名前と沈む時刻", "星座の線と名前",
                    "流星群の極大と新月の夜を日付で", "あの日の夜空", "小さいウィジェット"],
        pro_note="月額または年額。",
        pro_items=["見ごろの夜のお知らせ", "招いて一緒に見る", "透かしなしの書き出し", "スタンバイ表示",
                   "大きいウィジェットとロック画面", "すべての音"],
        faq=[
            ("位置はどこかに送られますか", "開発者には送りません。空はiPhoneの中で計算します。天気と地名を調べるときだけ、約1kmに丸めた位置をAppleに渡します。{priv}もご覧ください。"),
            ("見ごろのお知らせが届きません", "お知らせはStar Proの機能で、晴れて月明かりが少ない夜だけ届きます。「見ごろ」の「見ごろの夜にお知らせ」がオンか、iPhoneの設定アプリでStarの通知が許可されているかを確かめてください。"),
            ("一緒に見るには", "画面の下の「一緒に見る」から、FaceTimeやメッセージで招きます。招くにはStar Proが要り、招かれた人は無料で参加できます。"),
            ("別のiPhoneで購入しました", "メニューから設定を開き、「購入を復元」を押してください。"),
            ("購読をやめるには", "iPhoneの設定アプリ › 自分の名前 › サブスクリプション から解約できます。"),
            ("問い合わせ先は", "minariapps@gmail.comにメールしてください。"),
        ],
        closing='<span class="lead">外が寒い夜は、</span>部屋の中で空を見上げる。',
    ),
}

if __name__ == "__main__":
    build(HERE, APP, T)
