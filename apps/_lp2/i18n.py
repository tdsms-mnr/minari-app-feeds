"""紹介ページの多言語化。

日本語ページ（正本）を組んでから、デザインの中の日本語の文（＝「単位」）を言語ごとの訳に置き換える。
  単位＝タグで区切られた文の並び（<br> は単位の中に残す）と、alt・aria-label の値。
  よくある質問・タイトル・説明・App Store のリンク・言語の行は、その言語の今のページから引き継ぐ（訳さない）。
訳の置き場：apps/_lp2/i18n/<slug>.json ＝ {"<日本語の単位>": {"en": "...", "de": "...", ...}}
           apps/_lp2/i18n/_common.json ＝ 共通部品（よくある質問・フッター・ほかのアプリの一言など）
言語のコード＝サイトのフォルダ名（en はアプリの直下 apps/<slug>/index.html、zh＝簡体、zh-hant＝繁体、pt＝ブラジル）。
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
APPS = os.path.dirname(HERE)
TR_DIR = os.path.join(HERE, "i18n")
JA = re.compile(r"[぀-ヿ㐀-鿿！-～　-〿¥]")
SKIP_TAGS = ("script", "style")


def site_langs(slug):
    """その アプリのページがある言語（ja を除く）。en＝直下。"""
    out = []
    if os.path.exists(os.path.join(APPS, slug, "index.html")):
        out.append("en")
    for d in sorted(os.listdir(os.path.join(APPS, slug))):
        if d in ("ja", "img", "guide", "privacy", "terms", "support", "faq"):
            continue
        f = os.path.join(APPS, slug, d, "index.html")
        if os.path.exists(f) and re.fullmatch(r"[a-z]{2}(-[a-z]+)?", d) and d not in out \
                and 'http-equiv="refresh"' not in open(f, encoding="utf-8").read(2000):
            out.append(d)
    return out


def _strip_inherited(body):
    """引き継ぐ部分（よくある質問・フッター）を除く。"""
    body = re.sub(r'<div class="faq[^"]*">.*?</div>', "", body, flags=re.S)
    body = re.sub(r"<footer.*?</footer>", "", body, flags=re.S)
    return body


def _tokens(body):
    """script・style の中身を除いた、タグと文の列。"""
    body = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", body, flags=re.S)
    return re.split(r"(<[^>]+>)", body)


def _runs(body):
    """文の並び（<br> を含む）を順に返す。前後の空白は除く。"""
    runs, cur = [], []
    for t in _tokens(body):
        if not t:
            continue
        if t.startswith("<"):
            if re.fullmatch(r"<br\s*/?>", t):
                cur.append("<br>")
                continue
            s = "".join(cur).strip()
            if s:
                runs.append(s)
            cur = []
        else:
            cur.append(t)
    s = "".join(cur).strip()
    if s:
        runs.append(s)
    return runs


def _attrs(body):
    return re.findall(r'\b(?:alt|aria-label|title)="([^"]*)"', body)


def body_of(html):
    i = html.find("<body")
    return html[i:] if i >= 0 else html


def units(html):
    """訳す単位（日本語を含むもの）を出てくる順に。"""
    body = _strip_inherited(body_of(html))
    seen, out = set(), []
    for u in _runs(body) + _attrs(body):
        u = re.sub(r"\s+", " ", u).strip()
        if u and JA.search(u) and u not in seen:
            seen.add(u)
            out.append(u)
    return out


def load(slug):
    p = os.path.join(TR_DIR, slug + ".json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def common():
    return load("_common")


def translate(html, table, lang, keys):
    """body の中の単位を訳に置き換える。keys＝日本語ページの単位。訳が無い単位は残し、一覧を返す。"""
    head, body = html[: html.find("<body")], body_of(html)
    missing = []
    parts = re.split(r"(<(?:script|style)\b[^>]*>.*?</(?:script|style)>)", body, flags=re.S)
    out = []
    for part in parts:
        if re.match(r"<(script|style)\b", part):
            out.append(part)
            continue
        toks = re.split(r"(<[^>]+>)", part)
        # 文の並びを組み直して置き換える
        res, buf = [], []

        def flush():
            if not buf:
                return
            raw = "".join(buf)
            key = re.sub(r"\s+", " ", raw).strip()
            if key in keys:
                t = table.get(key, {}).get(lang)
                if t is None:
                    missing.append(key)
                    res.append(raw)
                else:
                    lead = raw[: len(raw) - len(raw.lstrip())]
                    trail = raw[len(raw.rstrip()):]
                    res.append(lead + t + trail)
            else:
                res.append(raw)
            buf.clear()

        for t in toks:
            if t.startswith("<") and not re.fullmatch(r"<br\s*/?>", t):
                flush()
                # 属性の値
                def attr(m):
                    v = m.group(2)
                    k = re.sub(r"\s+", " ", v).strip()
                    if k in keys:
                        tv = table.get(k, {}).get(lang)
                        if tv is None:
                            missing.append(k)
                            return m.group(0)
                        return '%s="%s"' % (m.group(1), tv.replace('"', "&quot;"))
                    return m.group(0)
                res.append(re.sub(r'\b(alt|aria-label|title)="([^"]*)"', attr, t))
            elif t.startswith("<"):
                buf.append("<br>")
            else:
                buf.append(t)
        flush()
        out.append("".join(res))
    return head + "".join(out), sorted(set(missing))


def leftover(html, keys):
    """訳したあとに残った日本語の単位（引き継ぎ部分を除く）。"""
    return [u for u in units(html) if u in keys]


# ---------------------------------------------------------------- 言語のページを組む

FONT = {
    "zh": '"PingFang SC","Hiragino Sans GB","Noto Sans SC",sans-serif',
    "zh-hant": '"PingFang TC","Noto Sans TC",sans-serif',
    "ko": '"Apple SD Gothic Neo","Noto Sans KR",sans-serif',
    "th": '"Thonburi","Noto Sans Thai",sans-serif',
}
LATIN = '-apple-system,BlinkMacSystemFont,"Helvetica Neue","Segoe UI",Arial,sans-serif'
SITE = os.path.dirname(APPS)


def _img(slug, name, lang, up):
    d = os.path.join(APPS, slug, "img", "lp2")
    for cand in ([name + "_" + lang] if lang != "ja" else []) + ([name + "_en"] if lang != "ja" else []) + [name]:
        if os.path.exists(os.path.join(d, cand + ".jpg")):
            return up + "img/lp2/" + cand + ".jpg"
    return up + "img/lp2/" + name + ".jpg"


def _badge_file(slug, lang, up):
    """今のページにバッジが無い言語＝その言語の公式バッジ（無ければ英語）をアプリの img に置いて使う。"""
    import glob, shutil
    name = {"ko": "badge_ko.svg", "zh": "badge_zh-Hans.svg"}.get(lang, "badge_en.svg")
    dst = os.path.join(APPS, slug, "img", name)
    if not os.path.exists(dst):
        src = sorted(glob.glob(os.path.join(APPS, "*", "img", name)))
        if not src:
            name, dst = "badge_en.svg", os.path.join(APPS, slug, "img", "badge_en.svg")
            src = sorted(glob.glob(os.path.join(APPS, "*", "img", name)))
        if not os.path.exists(dst):
            shutil.copy(src[0], dst)
    return up + "img/" + name


def localize_paths(html, slug, lang, cur):
    """日本語ページ用に組んだ相対パス・言語の切り替えを、その言語のページ用に直す。"""
    root = lang == "en"
    up = "" if root else "../"
    head, body = html[: html.find("<body")], html[html.find("<body"):]
    bsrc = cur.get("badge_src") or ""
    if not bsrc or "badge_ja" in bsrc:  # 書き出し済みのページを読んだ時の日本語バッジは引き継がない
        bsrc = _badge_file(slug, lang, up)
    body = body.replace('src="../img/badge_ja.svg"', 'src="%s"' % bsrc)
    body = re.sub(r"\.\./img/lp2/([A-Za-z0-9_\-]+)\.jpg", lambda m: _img(slug, m.group(1), lang, up), body)

    def other(m):
        s = m.group(1)
        if s == "":
            return m.group(0)
        if lang != "en" and os.path.exists(os.path.join(APPS, s, lang, "index.html")):
            return up + "../" + s + "/" + lang + "/"
        return up + "../" + s + "/"
    body = re.sub(r'(?<=href=")\.\./\.\./([a-z0-9]+)/ja/', other, body)
    top = lang + "/" if os.path.exists(os.path.join(SITE, lang, "index.html")) and lang != "en" else ""
    body = body.replace('href="../../../ja/"', 'href="%s../../%s"' % (up, top))
    if root:
        body = body.replace('"../../../', '"../../').replace("(../img/", "(img/").replace('"../img/', '"img/')
        body = re.sub(r'href="\.\./" hreflang="en">English</a>', 'href="ja/" hreflang="ja">日本語</a>', body)
    head = head.replace("(../img/", "(%simg/" % up)
    head = re.sub(r"\.\./img/lp2/([A-Za-z0-9_\-]+)\.jpg", lambda m: _img(slug, m.group(1), lang, up), head)
    return head + body


def localize_style(html, lang):
    fam = FONT.get(lang, LATIN)
    html = html.replace('"Zen Kaku Gothic New",', fam.rstrip(",sans-serif") + ",")
    html = re.sub(r'<link href="https://fonts.googleapis.com/css2\?family=Zen\+Kaku[^>]*>', "", html)
    extra = "h1,h2,h3,.h1,.h2,.h3{letter-spacing:0}body{word-break:normal;overflow-wrap:break-word}"
    if lang in ("zh", "zh-hant", "ko"):
        extra = "body{word-break:normal;overflow-wrap:break-word}"
    if lang == "th":
        extra += "body{line-break:auto;word-break:normal}"
    return html.replace("</style>", extra + "</style>", 1)


def render(slug, lang, module, kit):
    """lang のページを組んで (html, 訳の無い単位) を返す。"""
    kit.L = "ja"
    ja_html = module.build(kit, kit.read_current(slug, "ja"))
    keys = set(units(ja_html))
    com = common()
    keys |= set(json.load(open(os.path.join(TR_DIR, "_units", "_common.json")))["units"])
    table = dict(com)
    table.update(load(slug))
    kit.L = lang
    cur = kit.read_current(slug, lang)
    html = module.build(kit, cur)
    kit.L = "ja"
    html = re.sub(r'<html lang="[^"]*">', '<html lang="%s">' % cur["html_lang"], html, count=1)
    html, missing = translate(html, table, lang, keys)
    html = localize_paths(html, slug, lang, cur)
    html = localize_style(html, lang)
    left = [u for u in units(html) if u in keys and table.get(u, {}).get(lang) != u]
    return html, sorted(set(missing) | set(left))
