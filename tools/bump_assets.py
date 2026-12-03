# -*- coding: utf-8 -*-
"""给 CSS / JS 引用加版本号，强制浏览器刷新缓存。"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["index.html", "cases.html", "capabilities.html", "team.html", "contact.html"]
V = "13"

for page in PAGES:
    path = os.path.join(ROOT, page)
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    src = re.sub(r"\?v=\d+", "?v=%s" % V, src)
    src = src.replace('href="assets/css/style.css"', 'href="assets/css/style.css?v=%s"' % V)
    src = src.replace('src="assets/js/main.js"', 'src="assets/js/main.js?v=%s"' % V)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(src)
    print(page, "ok")
