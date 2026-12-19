"""訳の点検：python3 apps/_lp2/i18n_check.py <slug> [...]
足りない単位・言語、<br> の数のずれ、日本語の残り（zh・zh-hant 以外でかなが残る）を出す。"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
KANA = re.compile(r"[぀-ヿ]")
bad = 0
for slug in sys.argv[1:]:
    u = json.load(open(os.path.join(HERE, "i18n/_units", slug + ".json")))
    p = os.path.join(HERE, "i18n", slug + ".json")
    if not os.path.exists(p):
        print(slug, "訳のファイルが無い"); bad += 1; continue
    t = json.load(open(p, encoding="utf-8"))
    for k in u["units"]:
        for L in u["langs"]:
            v = t.get(k, {}).get(L)
            if v is None:
                print(slug, L, "無い:", k[:40]); bad += 1; continue
            if v.count("<br>") > k.count("<br>") + 1:
                print(slug, L, "<br> が多い:", v[:60]); bad += 1
            if KANA.search(v):
                print(slug, L, "かなが残る:", v[:60]); bad += 1
            if re.search(r"<(?!br>)", v):
                print(slug, L, "タグがある:", v[:60]); bad += 1
    extra = [k for k in t if k not in u["units"]]
    if extra:
        print(slug, "余分な単位（使われない）:", len(extra))
print("OK" if not bad else "問題 %d 件" % bad)
