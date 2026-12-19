"""紹介ページを書き出す。python3 apps/_lp2/run.py feelboard rowmark ... / all"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
names = sys.argv[1:]
if names == ["all"]:
    names = sorted(f[:-3] for f in os.listdir(os.path.dirname(os.path.abspath(__file__)))
                   if f.endswith(".py") and f not in ("kit.py", "run.py", "prep_images.py"))
for n in names:
    m = importlib.import_module(n)
    cur = kit.read_current(n)
    kit.write(n, m.build(kit, cur))
