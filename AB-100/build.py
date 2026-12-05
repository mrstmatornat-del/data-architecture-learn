#!/usr/bin/env python3
"""Ghép thư mục content/ thành index.html (mở bằng cách bấm đúp, không cần server).

Quy ước (xem README.md):
  content/
    00-ten-muc/            thư mục KHÔNG có _index.html  -> mục đơn, hiện ở thanh trái
    10-domain-1/           thư mục CÓ _index.html        -> một "domain" (một trang riêng)
      _index.html          phần đầu trang (tiêu đề, mô tả) + dòng comment cấu hình
      ch01-xxx.html        mỗi file là một chương: <section class="ch" id="...">...</section>
Thanh trái và mục lục từng domain được tạo tự động từ các file này.
"""
import html
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")  # console Windows mặc định không in được tiếng Việt
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
SRC = ROOT / "src"
OUT = ROOT / "index.html"


def meta(text, key):
    m = re.search(r"<!--\s*%s:\s*(.*?)\s*-->" % key, text)
    return m.group(1) if m else None


def strip_meta(text):
    return re.sub(r"<!--\s*(nav|group|toc):.*?-->\s*", "", text)


def read(p):
    return p.read_text(encoding="utf-8")


def section_info(path):
    t = read(path)
    sid = re.search(r'<section[^>]*\sid="([^"]+)"', t)
    title = re.search(r'<h2 class="t">(.*?)</h2>', t, re.S)
    if not sid:
        sys.exit("Thiếu <section ... id=\"...\"> trong " + str(path))
    label = re.sub(r"<[^>]+>", "", title.group(1)).strip() if title else sid.group(1)
    return sid.group(1), html.unescape(label), t


def main():
    folders = sorted(p for p in CONTENT.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
    nav, views, seen_ids = [], [], set()
    last_group = None
    legend = read(SRC / "legend.html").strip() if (SRC / "legend.html").exists() else ""

    for idx, folder in enumerate(folders):
        files = sorted(f for f in folder.glob("*.html") if not f.name.startswith("_"))
        secs = [section_info(f) for f in files]
        for sid, _, _ in secs:
            if sid in seen_ids:
                sys.exit("Trùng id: " + sid)
            seen_ids.add(sid)
        index_file = folder / "_index.html"
        slug = re.sub(r"^\d+-", "", folder.name)
        on = " on" if idx == 0 else ""

        if index_file.exists():
            it = read(index_file)
            view_id = slug
            label = meta(it, "nav") or slug
            group = meta(it, "group")
            if group and group != last_group:
                nav.append("<h2>%s</h2>" % group)
                last_group = group
            nav.append('<a href="#%s">%s</a>' % (view_id, label))
            for sid, lab, _ in secs:
                nav.append('<a class="sub2" href="#%s">%s</a>' % (sid, lab))
            hero = strip_meta(it).strip()
            toc = ""
            if meta(it, "toc") == "yes" and secs:
                toc = '<div class="toc"><b>Trong mục này</b>%s</div>' % "".join(
                    '<a href="#%s">%s</a>' % (sid, lab) for sid, lab, _ in secs)
                toc += legend
            header = '<header class="hero">%s%s</header>' % (hero, toc)
            body = header + "\n" + "\n".join(t for _, _, t in secs)
        else:
            view_id = "v-" + slug
            if secs:
                nav.append('<a href="#%s">%s</a>' % (secs[0][0], secs[0][1]))
            body = "\n".join(t for _, _, t in secs)
        views.append('<div class="view%s" id="%s">\n%s\n</div>' % (on, view_id, body))

    tpl = read(SRC / "template.html")
    out = tpl.replace("{{nav}}", "\n  ".join(nav)).replace("{{views}}", "\n".join(views))
    OUT.write_text(out, encoding="utf-8")
    print("OK: %s (%d mục, %d chương)" % (OUT, len(folders), len(seen_ids)))


if __name__ == "__main__":
    main()
