"""紹介ページの画面画像を高画質で作り直す。python3 apps/_lp2/prep_hd.py <slug> [...] / all
元＝apps/_lp2/imgsrc/<slug>.json ＝ {"<名前>": {"ja": "/abs/path", "en": ..., ...}, "_notes": "..."}
書く物＝apps/<slug>/img/lp2/<名前>.jpg（ja）と <名前>_<言語>.jpg（幅は元のまま・最大1206。写真は最大2000）。"""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
APPS = os.path.dirname(HERE)
names = sys.argv[1:]
if names == ["all"]:
    names = sorted(f[:-5] for f in os.listdir(os.path.join(HERE, "imgsrc")) if f.endswith(".json"))
for slug in names:
    src = json.load(open(os.path.join(HERE, "imgsrc", slug + ".json")))
    d = os.path.join(APPS, slug, "img", "lp2")
    os.makedirs(d, exist_ok=True)
    for name, by in src.items():
        if name.startswith("_") or not isinstance(by, dict):
            continue
        for lang, p in by.items():
            lang = {"zh-Hans": "zh", "zh-Hant": "zh-hant", "pt-BR": "pt", "es-MX": "es", "es-ES": "es"}.get(lang, lang)
            if not p or not os.path.exists(p):
                print("無い", slug, name, lang, p); continue
            im = Image.open(p).convert("RGB")
            tall = im.height > im.width * 1.6  # 画面（縦長）か写真か
            maxw = 1206 if tall else 2000
            if im.width > maxw:
                im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
            out = os.path.join(d, name + ("" if lang == "ja" else "_" + lang) + ".jpg")
            im.save(out, quality=84, optimize=True, progressive=True)
        print(slug, name, sorted(by))
