"""紹介ページ（2026-12 作り直し）の画面画像を apps/<slug>/img/lp2/<名前>.jpg（幅750）に用意する。"""
import json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
APPS = os.path.dirname(HERE)
sel = json.load(open(sys.argv[1]))
for slug, paths in sel.items():
    d = os.path.join(APPS, slug, "img", "lp2"); os.makedirs(d, exist_ok=True)
    for p in paths:
        name = os.path.basename(p).rsplit(".", 1)[0].removesuffix("_ja")
        im = Image.open(p).convert("RGB")
        im = im.resize((750, round(im.height * 750 / im.width)), Image.LANCZOS)
        im.save(os.path.join(d, name + ".jpg"), quality=82, optimize=True, progressive=True)
print("ok")
