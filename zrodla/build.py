"""Build index.html from src/t*.md (markdown + KaTeX math) into the repo folder."""
import html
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
    # images -> figures with captions
    body = re.sub(
        r'<p><img alt="([^"]*)" src="([^"]*)"\s*/?></p>',
        lambda m: (f'<figure><a href="{m.group(2)}" target="_blank" rel="noopener">'
                   f'<img src="{m.group(2)}" alt="{m.group(1)}" loading="lazy"></a>'
                   f'<figcaption>{m.group(1)}</figcaption></figure>'),
        body,
    )
    # question boxes
    body = body.replace("<blockquote>", '<blockquote class="q"><span class="qlabel">Treść pytania</span>')
    # wrap tables for horizontal scroll on phones
    body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    return body


sections, nav = [], []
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
    nav.append(f'<li class="navt"><a href="#{h1.group(1)}">{title}</a><ol>{items}</ol></li>')

TEMPLATE = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
page = TEMPLATE.replace("{{NAV}}", "\n".join(nav)).replace("{{CONTENT}}", "\n".join(sections))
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
