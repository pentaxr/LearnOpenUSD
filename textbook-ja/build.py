"""日本語テキストブックのビルドスクリプト。

src/chXX_*.py の CH 辞書を読み、dist/ に章ごとの HTML と目次 index.html を書き出す。
Python 例（run=True）は usd-core で実行して出力を取り込み、outputs.json にキャッシュする。

使い方: python build.py [--python /path/to/python-with-usd] [--only 1-2]
"""
import argparse
import hashlib
import html
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
DIST = ROOT / "dist"
CACHE = ROOT / "outputs.json"

PARTS = {
    0: "はじめに",
    1: "Setting the Stage",
    2: "Scene Description Blueprints",
    3: "Composition Basics",
    4: "Beyond the Basics",
    5: "Creating Composition Arcs",
    6: "Asset Structure",
    7: "Developing Data Exchange Pipelines",
    8: "Asset Modularity and Instancing",
    9: "模擬試験",
}

DOMAINS = [
    ("comp", "Composition", 23, "#7048e8"),
    ("dx", "Data Exchange", 15, "#1c7ed6"),
    ("pipe", "Pipeline Development", 14, "#2f9e44"),
    ("model", "Data Modeling", 13, "#e8590c"),
    ("dbg", "Debugging & Troubleshooting", 11, "#e03131"),
    ("agg", "Content Aggregation", 10, "#8d6e63"),
    ("vis", "Visualization", 8, "#15aabf"),
    ("cust", "Customizing USD", 6, "#868e96"),
]
DOM = {d[0]: d for d in DOMAINS}
BASE_URL = "https://docs.nvidia.com/learn-openusd/latest/"

# ---------------------------------------------------------------- highlight
PY_KW = r"\b(from|import|as|def|return|for|in|if|elif|else|not|and|or|with|print|None|True|False|class|while|try|except|lambda|is|assert|pass|break|continue|yield)\b"
USDA_KW = r"\b(def|over|class|uniform|custom|prepend|append|delete|add|reorder|rel|variantSet|variants|references|payload|inherits|specializes|subLayers|kind|instanceable|active|timeSamples|connect|float|float3|double|double3|int|token|string|bool|point3f|vector3f|normal3f|color3f|asset|matrix4d|quatf|texCoord2f|bool)\b"


def hl(code: str, lang: str) -> str:
    """とても小さなシンタックスハイライタ（文字列→コメント→キーワード→関数）。"""
    if lang == "py":
        tok = re.compile(r'(?P<s>"""[\s\S]*?"""|"[^"\n]*"|\'[^\'\n]*\')|(?P<c>#[^\n]*)|(?P<k>' + PY_KW + r')|(?P<f>(?<=\.)[A-Za-z_]\w*(?=\())')
    elif lang == "usda":
        tok = re.compile(r'(?P<h>^#usda[^\n]*)|(?P<s>"""[\s\S]*?"""|"[^"\n]*"|@[^@\n]*@|</?[^>\s]*>)|(?P<c>#[^\n]*)|(?P<k>' + USDA_KW + r')', re.M)
    else:
        return html.escape(code)
    out, pos = [], 0
    for m in tok.finditer(code):
        out.append(html.escape(code[pos:m.start()]))
        cls = {"s": "s", "c": "c", "k": "kw", "f": "fn", "h": "kw"}[m.lastgroup]
        out.append(f'<span class="{cls}">{html.escape(m.group())}</span>')
        pos = m.end()
    out.append(html.escape(code[pos:]))
    return "".join(out)


# ---------------------------------------------------------------- run python
def run_examples(chapters, py):
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    for ch in chapters:
        for ex in ch.get("examples", []):
            if not ex.get("run") or not ex.get("py"):
                continue
            src = ex.get("setup", "") + "\n" + ex["py"]
            key = hashlib.sha1(src.encode()).hexdigest()
            if key not in cache:
                with tempfile.TemporaryDirectory() as td:
                    for name, body in ex.get("files", {}).items():
                        Path(td, name).parent.mkdir(parents=True, exist_ok=True)
                        Path(td, name).write_text(body)
                    r = subprocess.run([py, "-c", src], cwd=td, capture_output=True, text=True, timeout=120)
                    outp = r.stdout
                    if r.returncode != 0:
                        print(f"!! {ch['id']} {ex['title']} failed:\n{r.stderr}", file=sys.stderr)
                        outp += "\n[ERROR]\n" + r.stderr[-800:]
                        ch.setdefault("_errors", []).append(ex["title"])
                    cache[key] = outp.replace(td + "/", "").replace(td, ".")
            ex["_out"] = cache[key]
    CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=0))


# ---------------------------------------------------------------- render
def tags(ch):
    return "".join(f'<span class="tag t-{d}">{DOM[d][1]} {DOM[d][2]}%</span>' for d in ch["domains"])


def code_block(cls, label, body, lang):
    return f'<div class="code"><div class="hd {cls}">{html.escape(label)}<button class="cp" type="button">Copy</button></div><pre><code>{hl(body.strip(chr(10)), lang)}</code></pre></div>'


def render_example(i, ex, cid):
    g = f"{cid}-ex{i}"
    parts = []
    if ex.get("py"):
        parts.append(("py", "Python で書く", code_block("py", ex.get("py_title", "Python（pxr）"), ex["py"], "py")
                      + (code_block("out", "実行結果（usd-core で確認）", ex["_out"], "none") if ex.get("_out", "").strip() else "")))
    if ex.get("usda"):
        parts.append(("usda", "usda で見る", code_block("usda", ex.get("usda_title", "usda"), ex["usda"], "usda")))
    h = f'<h3>{ex["title"]}</h3>' + (f'<p>{ex["lead"]}</p>' if ex.get("lead") else "")
    if len(parts) > 1:
        h += f'<div class="tabs" data-group="{g}">' + "".join(
            f'<button type="button" aria-selected="{"true" if k == 0 else "false"}" data-t="{p[0]}">{p[1]}</button>' for k, p in enumerate(parts)) + "</div>"
        h += "".join(f'<div class="tabpanel{" on" if k == 0 else ""}" data-group="{g}" data-t="{p[0]}">{p[2]}</div>' for k, p in enumerate(parts))
    else:
        h += "".join(p[2] for p in parts)
    if ex.get("note"):
        h += f'<p class="small">{ex["note"]}</p>'
    return h


def render_widget(i, w, cid):
    wid = f"w{i}"
    head = f'<div class="widget" id="{wid}"><div class="wt">{w["title"]}</div>' + (f'<p class="small">{w["desc"]}</p>' if w.get("desc") else "")
    if w["kind"] == "raw":
        return head + w["html"] + "</div>", w.get("js", "")
    cfg = json.dumps(w, ensure_ascii=False)
    return head + '<div class="wbody"></div>' + (f'<p class="small muted">{w["note"]}</p>' if w.get("note") else "") + "</div>", f"W.{w['kind']}(document.getElementById('{wid}'),{cfg});"


def render_chapter(ch, prev, nxt, all_ids):
    cid = ch["id"]
    exs = "".join(render_example(i, ex, cid) for i, ex in enumerate(ch.get("examples", [])))
    widgets, wjs = [], []
    for i, w in enumerate(ch.get("widgets", [])):
        h, j = render_widget(i, w, cid)
        widgets.append(h)
        wjs.append(j)
    traps = "".join(f'<div class="box trap"><span class="lbl">TRAP {k+1}　{t[0]}</span>{t[1]}</div>' for k, t in enumerate(ch.get("traps", [])))
    learn = "".join(f"<li>{x}</li>" for x in ch["learn"])
    summary = "".join(f"<li>{x}</li>" for x in ch["summary"])
    rel = set(ch["domains"])
    doms = "".join(
        f'<div class="dom {"rel" if d[0] in rel else "dim"}"><span>{d[1]}</span><div class="bar"><i style="width:{d[2]/23*100:.0f}%;background:{d[3]}"></i></div><span>{d[2]}%</span></div>' for d in DOMAINS)
    srcs = " ／ ".join(f'<a href="{BASE_URL}{s[1]}">{html.escape(s[0])}</a>' for s in ch["sources"])
    navp = f'<a href="{prev["id"]}.html">← {prev["id"]} {prev["title"]}</a>' if prev else "<span></span>"
    navn = f'<a href="{nxt["id"]}.html">{nxt["id"]} {nxt["title"]} →</a>' if nxt else "<span></span>"
    data = json.dumps({"id": cid, "quiz": ch["quiz"], "cards": ch["cards"]}, ensure_ascii=False)
    nq = len(ch["quiz"])
    sec_ex = f'<section id="code"><h2><span class="no">2</span>usda で見る ／ Python で書く</h2>{ch.get("code_lead", "")}{exs}{ch.get("api_table", "")}</section>' if exs else ""
    sec_w = f'<section id="try"><h2><span class="no">3</span>触って確かめる</h2>{"".join(widgets)}</section>' if widgets else ""
    return TEMPLATE.format(
        css=CSS, title=html.escape(f'{cid} {ch["title"]}（{ch["title_en"]}）'), search=html.escape(ch.get("search", f'OpenUSD の「{ch["title_en"]}」を日本語で学ぶスマホ向け教材ページ。図解、usda と Python の例、インタラクティブな図、用語カード、NCP-OUSD 対策の4択クイズがある。')),
        crumb=f'第{ch["part"]}部 {PARTS[ch["part"]]} ／ {cid}', h1=ch["title"], h1en=ch["title_en"], tags=tags(ch), srcs=srcs,
        learn=learn, body=ch["body"], sec_ex=sec_ex, sec_w=sec_w, doms=doms, traps=traps, nq=nq,
        summary=summary, newterms=ch.get("new_terms", "なし"), nextinfo=ch.get("next", ""), navp=navp, navn=navn,
        data=data, wjs="\n".join(wjs), js=JS, extra_js=ch.get("js", ""))


def render_exam(ch, prev):
    import random
    rnd = random.Random(20261213)
    qs = []
    for d, ref, en, ok, wrong, x in ch["exam"]:
        opts = [ok] + list(wrong)
        order = list(range(4))
        rnd.shuffle(order)
        qs.append({"d": d, "ref": ref, "en": en, "o": [opts[k] for k in order], "a": order.index(0), "x": x})
    rnd.shuffle(qs)
    doms = {d[0]: [d[1], d[2], d[3]] for d in DOMAINS}
    data = json.dumps({"id": ch["id"], "q": qs, "doms": doms, "min": ch.get("minutes", 120)}, ensure_ascii=False)
    mix = "".join(f'<div class="dom rel"><span>{d[1]}</span><div class="bar"><i style="width:{d[2]/23*100:.0f}%;background:{d[3]}"></i></div><span>{sum(1 for q in qs if q["d"] == d[0])}問</span></div>' for d in DOMAINS)
    navp = f'<a href="{prev["id"]}.html">← {prev["id"]} {prev["title"]}</a>' if prev else "<span></span>"
    page = EXAM
    for k, v in {"CSS": CSS, "N": str(len(qs)), "MINS": str(ch.get("minutes", 120)), "MIX": mix, "DATA": data, "NAVP": navp}.items():
        page = page.replace("%%" + k + "%%", v)
    return page


def render_index(chs):
    rows = []
    cur = None
    for ch in chs:
        if ch["part"] != cur:
            cur = ch["part"]
            rows.append(f'<h2 class="part">第{cur}部　{PARTS[cur]}</h2>')
        dtags = "".join(f'<i class="dot t-{d}" title="{DOM[d][1]}"></i>' for d in ch["domains"])
        rows.append(f'<a class="row" href="{ch["id"]}.html" data-id="{ch["id"]}"><span class="num">{ch["id"]}</span><span class="tt">{ch["title"]}<small>{ch["title_en"]}</small></span><span class="dots">{dtags}</span><span class="sc"></span></a>')
    legend = "".join(f'<span><i class="dot t-{d[0]}"></i>{d[1]} {d[2]}%</span>' for d in DOMAINS)
    return INDEX.format(css=CSS, rows="".join(rows), legend=legend, n=len(chs))


def load_chapters():
    chs = []
    for f in sorted(SRC.glob("ch*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        chs.append(mod.CH)
    def key(c):
        a, b = c["id"].split("-")
        return (int(a), int(b))
    return sorted(chs, key=key)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--python", default=os.environ.get("USD_PYTHON", "/tmp/usdenv/bin/python"))
    ap.add_argument("--only")
    a = ap.parse_args()
    chs = load_chapters()
    run_examples([c for c in chs if not a.only or c["id"] == a.only], a.python)
    DIST.mkdir(exist_ok=True)
    ids = [c["id"] for c in chs]
    errs = []
    for i, ch in enumerate(chs):
        if a.only and ch["id"] != a.only:
            continue
        prev = chs[i - 1] if i > 0 else None
        nxt = chs[i + 1] if i + 1 < len(chs) else None
        page = render_exam(ch, prev) if ch.get("exam") else render_chapter(ch, prev, nxt, ids)
        (DIST / f'{ch["id"]}.html').write_text(page)
        if ch.get("_errors"):
            errs.append((ch["id"], ch["_errors"]))
    (DIST / "index.html").write_text(render_index(chs))
    print(f"built {len(chs)} chapters")
    if errs:
        print("PYTHON ERRORS:", errs)
        sys.exit(1)


CSS = (ROOT / "assets" / "style.css").read_text()
JS = (ROOT / "assets" / "app.js").read_text()

TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}｜OpenUSD 日本語テキスト</title>
<meta name="claude:search" content="{search}">
<style>{css}</style>
</head>
<body>
<div id="progress"></div>
<div class="wrap">
<header class="hero">
  <div class="crumb"><a href="index.html">目次</a> ／ {crumb}</div>
  <h1>{h1}<small>{h1en}</small></h1>
  <div class="tags">{tags}</div>
  <div class="src">原典：{srcs}（Apache-2.0）</div>
</header>
<nav class="toc"><a href="index.html">目次</a><a href="#learn">①分かること</a><a href="#body">②本文</a><a href="#code">usda/Python</a><a href="#try">③触って確認</a><a href="#cards">④用語</a><a href="#exam">⑤試験対策</a><a href="#sum">⑥まとめ</a></nav>
<section id="learn"><h2><span class="no">1</span>この章で分かること</h2><ul class="check">{learn}</ul></section>
<section id="body"><h2><span class="no">2</span>本文</h2>{body}</section>
{sec_ex}
{sec_w}
<section id="cards"><h2><span class="no">4</span>用語カード</h2><p class="small">タップで裏返ります。表の英語で答えられるようにしましょう。</p><div class="cards"></div></section>
<section id="exam"><h2><span class="no">5</span>試験対策</h2>
<h3>NCP-OUSD 出題ドメインとこの章の関係</h3>{doms}
<p class="small muted">太字がこの章に関係するドメイン（本書による対応付け）。</p>
<h3>ひっかけポイント</h3>{traps}
<h3>確認問題（4択×{nq}）</h3><div class="quiz"></div><div class="score">0 / {nq}</div>
</section>
<section id="sum"><h2><span class="no">6</span>要点まとめ</h2><ul class="check">{summary}</ul>
<h3>用語集への追加候補</h3><p class="small">{newterms}</p>
<h3>次の章とカリキュラム上の位置</h3><div class="small">{nextinfo}</div>
</section>
<nav class="pn">{navp}{navn}</nav>
<footer>Learn OpenUSD 日本語テキストブック｜原典：NVIDIA Learn OpenUSD（Apache License 2.0）を日本語で再構成</footer>
</div>
<script>{{
const CH={data};
{js}
{wjs}
{extra_js}
}}</script>
</body>
</html>
"""

INDEX = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OpenUSD 日本語テキストブック</title>
<meta name="claude:search" content="NVIDIA の Learn OpenUSD を章ごとに日本語の教材にしたテキストブックの目次。各章は図解、usda と Python の例、インタラクティブな図、用語カード、NCP-OUSD／NCA-OUSD 試験対策クイズつき。最後に英語の模擬試験がある。">
<style>{css}</style>
</head>
<body>
<div class="wrap">
<header class="hero">
  <div class="crumb">Learn OpenUSD 日本語テキストブック</div>
  <h1>OpenUSD を体系的に学ぶ<small>NCP-OUSD ／ NCA-OUSD 対策つき・全{n}章</small></h1>
  <div class="src">原典：<a href="https://docs.nvidia.com/learn-openusd/latest/index.html">NVIDIA Learn OpenUSD</a>（Apache-2.0）を日本語で再構成</div>
</header>
<section><p class="small">各章の右端に、確認問題のベストスコアが表示されます（この端末のブラウザにだけ保存）。色の点はその章が関係する試験ドメインです。</p><div class="legend">{legend}</div></section>
<section class="index">{rows}</section>
<footer>原典：NVIDIA Learn OpenUSD（Apache License 2.0）</footer>
</div>
<script>{{
let S={{}};try{{S=JSON.parse(localStorage.getItem('lousd-ja-scores')||'{{}}')}}catch(e){{}}
document.querySelectorAll('.row').forEach(r=>{{const s=S[r.dataset.id];if(s)r.querySelector('.sc').textContent=s;}});
}}</script>
</body>
</html>
"""

EXAM = (ROOT / "assets" / "exam.html").read_text()

if __name__ == "__main__":
    main()
