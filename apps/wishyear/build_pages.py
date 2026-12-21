#!/usr/bin/env python3
"""Wishyear のサポートページ（英・日）。操作の名前はアプリの文言（~/Hitotose/tools/strings.py）に合わせる。
App Store で公開されたら、紹介ページとしての節とストアへのリンクを足す。使い方：python3 apps/wishyear/build_pages.py"""
import os
H = os.path.dirname(os.path.abspath(__file__))
U = "https://tdsms-mnr.github.io/minari-app-feeds/apps/wishyear/"
T = {
 "ja": dict(title="Wishyearのサポート", desc="Wishyearの使い方と、よくある質問。", lead="今年やりたいことを書いて、叶ったら写真と一緒に1枚の画像に。", other="English", ohref="../", root="../", priv="../../../privacy/wishyear/ja/", h_q="よくある質問", h_c="お問い合わせ",
  mail="うまく動かないときは、iPhoneの機種とiOSのバージョンも書いてもらえると助かります。", privt="プライバシーポリシー", q=[
  ("書く数を変えたい", "一覧の左上にある年を押して、「数を変える」を選んでください。書いた願いはそのまま残ります。"),
  ("来年のリストを始めたい", "一覧の左上にある年を押して、始めたい年を選んでください。今年のリストは消えず、いつでも戻れます。"),
  ("メモに書いてあるリストを入れたい", "メモでリストをコピーしてから、まだ何も書いていない一覧を開いて、貼り付けのボタンを押してください。1行が1つの願いになります。"),
  ("写真の位置や大きさを直したい", "叶った日の1枚を開いて、写真を指で動かしたり、2本の指で広げたりしてください。文字の位置は、右上の「…」から上か下を選べます。"),
  ("間違えて叶ったことにした", "叶った日の1枚を開いて、右上の「…」から「まだに戻す」を選んでください。日付と場所と、アプリの中の写真が消えます。写真アプリの写真は消えません。"),
  ("画像を保存できない", "iPhoneの設定で、Wishyearに写真への追加を許可してください。"),
  ("無料でどこまで使えますか", "願いを書く、叶ったことにする、叶った日の1枚、文字だけの一年の画像、保存とシェアは無料です。書ける数に制限はありません。Proは一度のお支払いで、一年の写真を1枚に並べる、1枚の写真に願いをいくつも載せる、写真の帯、ジャンルが使えます。"),
  ("Proを買ったのに使えない", "アプリの設定から「Pro」を開いて、「購入を復元」を押してください。買ったときと同じApple Accountでサインインしている必要があります。"),
  ("iPhoneを替えたらどうなりますか", "願いと写真はiPhoneの中にあり、ほかの端末とは同期しません。iPhoneのバックアップから復元するか、新しいiPhoneへデータを直接移すと、一緒に移ります。"),
  ("アプリを消すとどうなりますか", "アプリの中の願いと写真も消えて、元に戻せません。写真アプリに保存した画像は残ります。"),
  ("願いや写真は誰かに見られますか", "見られません。どちらも開発者には送っていません。匿名の利用データは、設定からいつでも止められます。")]),
 "en": dict(title="Wishyear Support", desc="How to use Wishyear, and answers to common questions.", lead="Write down what you want to do this year. When one comes true, turn it into an image with that day’s photo.", other="日本語", ohref="ja/", root="", priv="../../privacy/wishyear/", h_q="Questions", h_c="Contact",
  mail="If something isn’t working, it helps to include your iPhone model and iOS version.", privt="Privacy Policy", q=[
  ("How do I change how many wishes to write?", "Tap the year at the top left of the list and choose “%s”. The wishes you’ve written stay."),
  ("How do I start next year’s list?", "Tap the year at the top left of the list and pick the year. This year’s list stays, and you can go back to it any time."),
  ("Can I bring in a list from my notes?", "Copy the list in your notes, open a year with nothing written yet, and tap the paste button. Each line becomes one wish."),
  ("How do I adjust the photo?", "Open the image for that day, then drag the photo or pinch to enlarge it. To move the words to the top or bottom, use the “…” menu at the top right."),
  ("I marked a wish as done by mistake", "Open the image for that day and choose “%s” from the “…” menu at the top right. The date, place and the photo inside Wishyear are removed. Your Photos library doesn’t change."),
  ("I can’t save an image", "In your iPhone’s Settings, allow Wishyear to add photos."),
  ("What’s free?", "Writing wishes, marking them as done, the image for each day, the year in words, saving and sharing are free, with no limit on how many wishes you write. Pro is a one-time purchase that adds all of your year’s photos in one image, several wishes on one photo, photo strips and categories."),
  ("I bought Pro but can’t use it", "In the app’s Settings, open Pro and tap “%s”. You need to be signed in with the Apple Account you bought it with."),
  ("What happens when I change iPhones?", "Your wishes and photos are on your iPhone and don’t sync to other devices. They move with you if you restore from a backup or transfer directly to a new iPhone."),
  ("What happens if I delete the app?", "Your wishes and photos in the app are deleted and can’t be brought back. Images saved to Photos stay."),
  ("Can anyone see my wishes or photos?", "No. Neither is sent to the developer. You can turn off anonymous usage data in Settings at any time.")])}
import re
# 英語のボタン名は、アプリの訳をそのまま使う。
src = open(os.path.expanduser("~/Hitotose/tools/strings.py"), encoding="utf-8").read()
en = lambda k: re.search(r"^" + re.escape(k) + r"\|([^|]*)\|", src, re.M).group(1)
names = iter([en("数を変える"), en("まだに戻す"), en("購入を復元")])
T["en"]["q"] = [(q, a % next(names) if "%s" in a else a) for q, a in T["en"]["q"]]
CSS = """:root{--ink:#1A1A1A;--sub:#6E6E6E;--line:#E2E2E2}*{box-sizing:border-box}
body{margin:0;background:#fff;color:var(--ink);font-family:"LINE Seed JP",-apple-system,BlinkMacSystemFont,"Hiragino Sans",sans-serif;line-height:1.8;word-break:auto-phrase;-webkit-font-smoothing:antialiased;-webkit-text-size-adjust:100%}
.w{max-width:680px;margin:0 auto;padding:56px 24px 72px}header{display:flex;align-items:center;justify-content:space-between}
header img{width:64px;height:64px;border-radius:15px;border:1px solid var(--line)}header a{font-size:14px;color:var(--sub)}
h1{font-size:32px;line-height:1.35;margin:28px 0 8px}h2{font-size:20px;margin:56px 0 8px}p{margin:0 0 12px}
details{border-top:1px solid var(--line)}details:last-of-type{border-bottom:1px solid var(--line)}
summary{cursor:pointer;font-weight:700;padding:18px 32px 18px 0;list-style:none;position:relative}summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:4px;font-weight:400;color:var(--sub)}details[open] summary::after{content:"−"}
details p{padding:0 0 18px;color:#444}a{color:inherit}footer{margin-top:56px;font-size:14px;color:var(--sub)}"""
for l, t in T.items():
    out = f'''<!doctype html>
<html lang="{l}">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="{U}{"ja/" if l == "ja" else ""}">
<link rel="alternate" hreflang="en" href="{U}">
<link rel="alternate" hreflang="ja" href="{U}ja/">
<link rel="alternate" hreflang="x-default" href="{U}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=LINE+Seed+JP:wght@400;700&display=swap">
<style>{CSS}</style>
<div class="w">
<header><img src="{t["root"]}img/icon.png" alt="Wishyear"><a href="{t["ohref"]}">{t["other"]}</a></header>
<h1>{t["title"]}</h1>
<p>{t["lead"]}</p>
<h2>{t["h_q"]}</h2>
''' + "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["q"]) + f'''
<h2>{t["h_c"]}</h2>
<p><a href="mailto:minariapps@gmail.com">minariapps@gmail.com</a></p>
<p>{t["mail"]}</p>
<footer><a href="{t["priv"]}">{t["privt"]}</a></footer>
</div>
'''
    open(os.path.join(H, "ja" if l == "ja" else "", "index.html"), "w", encoding="utf-8").write(out)
