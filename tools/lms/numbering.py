"""Đánh số mục con (1.a, 1.b, ...) và dựng mục lục trong chương, chạy lúc build.

- Chỉ áp cho chương có tiêu đề h2 bắt đầu bằng số ("7. Transform ...") và chương id "nen-tang" (nhãn N.a, N.b).
- Bỏ số/chữ đánh dấu cũ ở đầu h3 ("1.4 ", "A. ") để không bị đánh số hai lần.
- Không đụng tới h3 class="deeph" (phần "Đi sâu" tự gập).
"""
import html
import re

LET = "abcdefghijklmnopqrstuvwxyz"
H3 = re.compile(r"<h3(?![^>]*deeph)([^>]*)>(.*?)</h3>", re.S)
OLD_NUM = re.compile(r"^(?:\d+(?:\.\d+)*\.?|[A-Z]\.)\s+")


def chapter_key(sid, text):
    m = re.search(r'<h2 class="t">\s*(\d+)\.', text)
    if m:
        return m.group(1)
    return "N" if sid == "nen-tang" else None


def number_subsections(sid, text):
    """Trả về (html mới, [(id, nhãn, tiêu đề thuần)])."""
    key = chapter_key(sid, text)
    if not key:
        return text, []
    items = []

    def rep(m):
        attrs, inner = m.groups()
        i = len(items)
        if i >= len(LET) or " id=" in attrs:
            return m.group(0)
        title = OLD_NUM.sub("", inner.strip())
        label = "%s.%s" % (key, LET[i])
        hid = "%s-%s" % (sid, LET[i])
        items.append((hid, label, html.unescape(re.sub(r"<[^>]+>", "", title)).strip()))
        return '<h3 id="%s"%s><span class="sn">%s</span> %s</h3>' % (hid, attrs, label, title)

    out = H3.sub(rep, text)
    if len(items) >= 3:
        toc = ('<nav class="ch-toc" aria-label="Trong chương này"><b>Trong chương này</b><ol>%s</ol></nav>' %
               "".join('<li><a href="#%s"><span class="sn">%s</span> %s</a></li>' % (h, l, html.escape(t))
                       for h, l, t in items))
        out = re.sub(r"(</h2>)", lambda mm: mm.group(1) + toc, out, count=1)
    return out, items
