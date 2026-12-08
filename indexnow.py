#!/usr/bin/env python3
"""ページを足した・直したあとに、Bing（と IndexNow 参加の検索エンジン）へ「更新した」と知らせる。

ChatGPT のウェブ検索は Bing の索引を主に使うので、知らせると拾われるのが早くなる。
  python3 indexnow.py                 # sitemap.xml の全URLを送る
  python3 indexnow.py apps/datto/ ...  # 指定したページだけ送る（リポ内のパス）
鍵ファイル＝リポ直下の <32桁>.txt（中身＝鍵そのもの）。消さないこと。2026-12-08 追加。
"""
import glob, json, os, re, sys, urllib.request

BASE = "https://tdsms-mnr.github.io/minari-app-feeds/"
HERE = os.path.dirname(os.path.abspath(__file__))
key_files = [p for p in glob.glob(os.path.join(HERE, "*.txt"))
             if re.fullmatch(r"[0-9a-f]{32}\.txt", os.path.basename(p))]
assert len(key_files) == 1, f"鍵ファイルが1つではない: {key_files}"
key = os.path.basename(key_files[0])[:-4]

if len(sys.argv) > 1:
    urls = [BASE + p.lstrip("/") for p in sys.argv[1:]]
else:
    urls = re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(HERE, "sitemap.xml")).read())
urls = [u for u in urls if u.startswith(BASE)]

body = json.dumps({"host": "tdsms-mnr.github.io", "key": key,
                   "keyLocation": f"{BASE}{key}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(r.status, f"{len(urls)}件を送信")
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode()[:300], f"（{len(urls)}件）")
    sys.exit(1)
