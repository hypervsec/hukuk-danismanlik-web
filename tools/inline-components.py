#!/usr/bin/env python3
"""components/header.html ve footer.html içeriğini tüm sayfalara doğrudan yazar.

Header veya footer'ı değiştirince components/ altındaki dosyayı düzenleyip
şunu çalıştırın:  python3 tools/inline-components.py
"""
import glob, os, re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def indent(t):
    return "\n".join(("    " + l if l.strip() else l) for l in t.rstrip("\n").split("\n"))


for name in ("header", "footer"):
    body = indent(read(f"components/{name}.html"))
    tag = name.upper()
    block = f"<!-- {tag}:START (components/{name}.html) -->\n{body}\n    <!-- {tag}:END -->"
    pat = re.compile(rf'<div id="{name}"></div>|<!-- {tag}:START[^>]*-->.*?<!-- {tag}:END -->', re.S)
    for page in sorted(glob.glob("*.html")):
        s = read(page)
        n = pat.sub(lambda m: block, s)
        if n != s:
            with open(page, "w", encoding="utf-8") as f:
                f.write(n)
            print(f"{page}: {name} güncellendi")
