# -*- coding: utf-8 -*-
"""站点静态检查：本地资源是否存在、id 是否重复、图片是否有 alt。"""
import os
import sys
from collections import Counter
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ["index.html", "cases.html", "capabilities.html", "team.html", "contact.html"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.refs = []
        self.imgs = []
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        if tag == "title":
            self._in_title = True
        if tag == "img":
            self.imgs.append(d)
        for key in ("href", "src", "data-real"):
            val = d.get(key)
            if val:
                self.refs.append(val)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def main():
    issues = []
    photos = []
    total_text = 0
    for page in PAGES:
        path = os.path.join(ROOT, page)
        parser = Page()
        with open(path, encoding="utf-8") as fh:
            source = fh.read()
        parser.feed(source)

        if not parser.title.strip():
            issues.append((page, "missing <title>"))

        dup = [k for k, v in Counter(parser.ids).items() if v > 1]
        if dup:
            issues.append((page, "duplicate ids: %s" % dup))

        for ref in parser.refs:
            if ref.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            target = ref.split("#")[0].split("?")[0]
            if not target:
                continue
            if os.path.exists(os.path.join(ROOT, target)):
                continue
            if target.startswith("assets/img/") and target.lower().endswith((".jpg", ".jpeg", ".png")):
                photos.append((page, target))
            else:
                issues.append((page, "missing asset: %s" % ref))

        for img in parser.imgs:
            if "alt" not in img:
                issues.append((page, "img without alt: %s" % img.get("src")))

        # 粗略统计正文字数（去掉标签与脚本样式）
        import re

        body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", source, flags=re.S)
        body = re.sub(r"<[^>]+>", " ", body)
        body = re.sub(r"\s+", "", body)
        total_text += len(body)

    pending = sorted({p for _, p in photos})
    print("pages:", len(PAGES), "| issues:", len(issues), "| photos pending:", len(pending), "| approx chars:", total_text)
    for page, msg in issues:
        print(" -", page, "->", msg)
    for item in pending:
        print(" · 待补图:", item)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
