"""紹介ページを書き出す。
  python3 apps/_lp2/run.py feelboard rowmark ... / all          # 日本語ページ
  python3 apps/_lp2/run.py datto --lang de,en / --lang all       # ほかの言語（訳は i18n/<slug>.json）
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, i18n
args = sys.argv[1:]
langs = None
if "--lang" in args:
    i = args.index("--lang"); langs = args[i + 1]; del args[i:i + 2]
names = args
if names == ["all"]:
    names = sorted(f[:-3] for f in os.listdir(os.path.dirname(os.path.abspath(__file__)))
                   if f.endswith(".py") and f not in ("kit.py", "run.py", "prep_images.py", "i18n.py", "i18n_check.py", "prep_hd.py"))
for n in names:
    m = importlib.import_module(n)
    if langs is None:
        kit.write(n, m.build(kit, kit.read_current(n)))
        continue
    for L in (i18n.site_langs(n) if langs == "all" else langs.split(",")):
        html, miss = i18n.render(n, L, m, kit)
        path = kit.page_path(n, L)
        if miss:
            print("SKIP", n, L, "訳が無い単位", len(miss), "例:", miss[0][:40])
            continue
        open(path, "w", encoding="utf-8").write(html)
        print("wrote", os.path.relpath(path, os.path.dirname(kit.APPS)))
