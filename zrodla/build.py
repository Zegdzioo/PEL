"""Build index.html from src/t*.md (markdown + KaTeX math) into the repo folder."""
import html
import json
import os
import re
import shutil
import sys

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

TOPICS = [f"t{i}" for i in range(1, 8)]

MATH_RE = re.compile(r"(\$\$.+?\$\$|\$[^$\n]+?\$)", re.S)


def render(md_text):
    store = []

    def keep(m):
        store.append(m.group(0))
        return f"MATHPH{len(store) - 1}X"

    protected = MATH_RE.sub(keep, md_text)
    body = markdown.markdown(protected, extensions=["tables", "attr_list", "sane_lists"])

    def restore(m):
        return html.escape(store[int(m.group(1))], quote=False)

    body = re.sub(r"MATHPH(\d+)X", restore, body)
    # images -> figures with captions (explicit size from the SVG keeps the layout stable while scrolling)
    def fig(m):
        alt, src = m.group(1), m.group(2)
        dims = ""
        p = os.path.join(OUT, src)
        if os.path.exists(p):
            head = open(p, encoding="utf-8").read(2000)
            w = re.search(r'<svg[^>]*\swidth="([\d.]+)pt"', head); h = re.search(r'<svg[^>]*\sheight="([\d.]+)pt"', head)
            if w and h:
                dims = f' width="{round(float(w.group(1)) * 4 / 3)}" height="{round(float(h.group(1)) * 4 / 3)}"'
        return (f'<figure><a href="{src}" target="_blank" rel="noopener">'
                f'<img src="{src}" alt="{alt}"{dims} loading="lazy"></a>'
                f'<figcaption>{alt}</figcaption></figure>')
    body = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)"\s*/?></p>', fig, body)
    # question boxes
    body = body.replace("<blockquote>", '<blockquote class="q"><span class="qlabel">Polecenie</span>')
    body = body.replace("</blockquote>", '</blockquote>\n<div class="sol-label">Rozwiązanie</div>')
    # wrap tables for horizontal scroll on phones
    body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    return body


sections, nav, index = [], [], []


def plain(t):
    t = re.sub("<[^>]+>", "", t)
    t = re.sub(r"\\overline\{(\w)\}", lambda m: m.group(1) + "\u0305", t)
    t = t.replace("\\,", "").replace("$", "")
    return html.unescape(t)

for t in TOPICS:
    src = open(os.path.join(HERE, "src", t + ".md"), encoding="utf-8").read()
    body = render(src)
    sections.append(f'<section class="topic" id="sec-{t}">{body}</section>')
    h1 = re.search(r'<h1 id="([^"]+)">(.*?)</h1>', body)
    qs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    items = "".join(
        f'<li><a href="#{qid}">{re.sub(r"^Pytanie (\\d+)\\. ", r"<b>\\1.</b> ", re.sub("<[^>]+>", "", qt))}</a></li>'
        for qid, qt in qs)
    title = re.sub(r"^Temat (\d+)\. ", r"\1. ", re.sub("<[^>]+>", "", h1.group(2)))
    for qid, qt in qs:
        m = re.match(r"Pytanie (\d+)\. (.*)", plain(qt))
        index.append({"id": qid, "n": int(m.group(1)), "title": m.group(2), "topic": plain(h1.group(2))})
    nav.append(f'<li class="navt"><a href="#{h1.group(1)}">{title}</a><ol>{items}</ol></li>')

TEMPLATE = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
page = (TEMPLATE.replace("{{NAV}}", "\n".join(nav)).replace("{{CONTENT}}", "\n".join(sections))
        .replace("{{INDEX}}", json.dumps(index, ensure_ascii=False)))
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)

img_out = os.path.join(OUT, "img")
os.makedirs(img_out, exist_ok=True)
src_img = os.path.join(HERE, "build", "img")
if os.path.isdir(src_img):  # rysunki wygenerowane skryptami figs/f*.py
    for f in os.listdir(src_img):
        shutil.copy(os.path.join(src_img, f), img_out)

refs = set(re.findall(r'src="img/([^"]+)"', page))
missing = [r for r in refs if not os.path.exists(os.path.join(img_out, r))]
print("sections:", len(sections), "figures referenced:", len(refs), "missing:", missing)
print("unrendered placeholders:", page.count("MATHPH"))
