#!/usr/bin/env python3
"""Lõi build dùng chung (tools/lms). Ghép thư mục content/ của một khóa thành index.html (mở bằng cách bấm đúp, không cần server).

Quy ước (xem README.md):
  content/
    00-ten-muc/            thư mục KHÔNG có _index.html  -> mục đơn, hiện ở thanh trái
    10-domain-1/           thư mục CÓ _index.html        -> một "domain" (một trang riêng)
      _index.html          phần đầu trang (tiêu đề, mô tả) + dòng comment cấu hình
      ch01-xxx.html        mỗi file là một chương: <section class="ch" id="...">...</section>
Thanh trái và mục lục từng domain được tạo tự động từ các file này.
"""
import html
import json
import re
import sys
from pathlib import Path

from highlight import highlight_code
from numbering import number_subsections


try:
    sys.stdout.reconfigure(encoding="utf-8")  # console Windows mặc định không in được tiếng Việt
except Exception:
    pass

# Đường dẫn của khóa học đang build; đặt bởi run(). Module này dùng chung cho nhiều khóa (xem tools/lms/README.md).
ROOT = CONTENT = SRC = OUT = None


def configure(root):
    global ROOT, CONTENT, SRC, OUT
    ROOT = Path(root).resolve()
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


SKIP_TAGS = {"code", "a", "h1", "h2", "h3", "h4", "summary", "dfn", "svg", "script", "style", "button", "title", "pre"}


def load_json(name):
    p = SRC / name
    return json.loads(read(p)) if p.exists() else {}


def _pat(ms):
    core = re.escape(ms)
    if not ms.isupper():
        core = "(?i:%s)" % core
    return re.compile(r"(?<![\w-])(" + core + r")(?![\w-])")


def autotag(body, gloss):
    """Gắn <dfn data-term> vào lần xuất hiện đầu tiên của mỗi thuật ngữ trong một chương
    (bỏ qua code, tiêu đề, liên kết, svg, nút)."""
    pats = [(k, _pat(ms)) for k, v in gloss.items() for ms in v.get("m", [])]
    done = set()
    parts = re.split(r"(<[^>]+>)", body)
    depth = {}
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", part)
            if m and m.group(2).lower() in SKIP_TAGS and not part.endswith("/>"):
                n = m.group(2).lower()
                depth[n] = depth.get(n, 0) + (-1 if m.group(1) else 1)
            continue
        if not part.strip() or any(v > 0 for v in depth.values()):
            continue
        spans = []
        for k, pat in pats:
            if k in done:
                continue
            m = pat.search(part)
            if m:
                spans.append((m.start(), m.end(), k))
        spans.sort(key=lambda x: (x[0], -(x[1] - x[0])))
        chosen, last = [], -1
        for st, en, k in spans:
            if st >= last and k not in done:
                chosen.append((st, en, k))
                done.add(k)
                last = en
        for st, en, k in reversed(chosen):
            part = part[:st] + '<dfn data-term="%s">%s</dfn>' % (k, part[st:en]) + part[en:]
        parts[i] = part
    return "".join(parts)


def section_info(path):
    t = read(path)
    sid = re.search(r'<section[^>]*\sid="([^"]+)"', t)
    title = re.search(r'<h2 class="t">(.*?)</h2>', t, re.S)
    if not sid:
        sys.exit("Thiếu <section ... id=\"...\"> trong " + str(path))
    label = re.sub(r"<[^>]+>", "", title.group(1)).strip() if title else sid.group(1)
    return sid.group(1), html.unescape(label), t


SUBS = {}


def prep(sid, text):
    text, items = number_subsections(sid, text)
    SUBS[sid] = items
    return text


def esc(x):
    return html.escape(x, quote=True)


def fold_deep(text):
    """Gập mỗi khối <h3 class="deeph"> (Đi sâu, Bổ sung) thành <details class="deep"> để chương gọn hơn."""
    tail = ""
    if text.rstrip().endswith("</section>"):
        text = text.rstrip()[: -len("</section>")]
        tail = "</section>"
    pieces = re.split(r"(?=<h3[\s>])", text)
    out = []
    for p in pieces:
        m = re.match(r'<h3 class="deeph">(.*?)</h3>', p, re.S)
        if m:
            p = '<details class="deep"><summary>%s</summary>%s</details>\n' % (m.group(1), p[m.end():])
        out.append(p)
    return "".join(out) + tail


PRACTICE_RE = re.compile(
    r'<details class="q"><summary>(.*?)</summary>\s*<p class="qq">(.*?)</p>\s*<ol>(.*?)</ol>\s*<div class="ans">(.*?)</div></details>',
    re.S)


def convert_practice(text):
    """Đổi <details class="q"> (đáp án lộ sẵn) thành câu chọn đáp án: chọn xong mới hiện đáp án và giải thích."""
    total = text.count('<details class="q"')
    if not total:
        return text
    n = {"i": 0}

    def rep(m):
        head, qq, ol, ans = m.groups()
        letter = re.search(r"Đáp án:\s*([A-F])", ans)
        num = re.search(r"Câu\s+(\d+)", head)
        opts = re.findall(r"<li>(.*?)</li>", ol, re.S)
        if not letter or not num or not opts or ord(letter.group(1)) - 65 >= len(opts):
            sys.exit("Câu luyện tập sai định dạng: " + re.sub(r"<[^>]+>", "", head))
        n["i"] += 1
        return ('<div class="qz" role="group" aria-label="Câu hỏi" data-id="p%s" data-answer="%d"><p class="qh">%s</p><p class="qq" lang="en">%s</p><ol class="opts">%s</ol>'
                '<div class="why" hidden>%s</div><p class="qres" role="status" aria-live="polite"></p></div>' % (
                    num.group(1), ord(letter.group(1)) - 65, head, qq,
                    "".join('<li><button type="button" lang="en">%s</button></li>' % o for o in opts), ans))
    out = PRACTICE_RE.sub(rep, text)
    left = total - n["i"]
    if left:
        # khối <details class="q"> không có phương án A-D (hỏi đáp tự kiểm tra) được giữ nguyên
        print("Ghi chú: %d khối câu hỏi không có phương án, giữ nguyên." % left)
    return out


_VI = re.compile("[ăâêôơưđáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)


def _lang(s):
    """Câu không có dấu tiếng Việt thì gắn lang="en" cho trình đọc màn hình."""
    return "" if _VI.search(s) else ' lang="en"'


def why_html(w):
    if isinstance(w, list):
        return "<ul class=\"wl\">%s</ul>" % "".join("<li><b>%s.</b> %s</li>" % ("ABCDEF"[i], esc(x)) for i, x in enumerate(w))
    return esc(w)


def decorate(sid, label, text, ctx):
    """Thêm thuật ngữ, đầu chương, cuối chương (lỗi hay gặp, quiz, điều hướng) cho chương có trong meta.json."""
    gloss, metas, figs, order, labels = ctx
    m = metas.get(sid)
    if not m:
        return text
    text = autotag(text, gloss)
    text = fold_deep(text)
    head = ['<div class="lm-head">']
    bits = []
    if m.get("minutes"):
        bits.append('<span class="lm-time">⏱ khoảng %d phút</span>' % m["minutes"])
    head.append("".join(bits))
    if m.get("objectives"):
        head.append('<div class="lm-obj"><b>Học xong chương này bạn sẽ:</b><ul>%s</ul></div>' %
                    "".join("<li>%s</li>" % esc(o) for o in m["objectives"]))
    if m.get("prereq"):
        chips = []
        for k in m["prereq"]:
            if k not in gloss:
                sys.exit("prereq không có trong glossary: %s (%s)" % (k, sid))
            chips.append('<dfn data-term="%s">%s</dfn>' % (k, esc(gloss[k]["t"])))
        head.append('<p class="lm-pre"><b>Nên biết trước:</b> %s</p>' % ", ".join(chips))
    if m.get("one"):
        head.append('<p class="lm-one"><b>Một câu:</b> %s</p>' % esc(m["one"]))
    if m.get("read_first"):
        head.append('<aside class="box ex"><b>Đọc trước chương này</b><ul>%s</ul></aside>' %
                    "".join("<li>%s</li>" % esc(x) for x in m["read_first"]))
    head.append('<p class="lm-skip">Đây là bản tóm tắt do AI soạn, hãy đối chiếu Microsoft Learn trước khi thi. Chuyển sang Chế độ Ôn thi (cột bên trái) để thấy nhãn vàng "cần tra lại Learn" ở những mục chưa chắc.</p>')
    if m.get("skip"):
        head.append('<p class="lm-skip beg"><b>Lần đầu học:</b> %s</p>' % esc(m["skip"]))
    head.append("</div>")
    for f in m.get("fig", []):
        if f not in figs:
            sys.exit("Thiếu sơ đồ src/figs/%s.html (%s)" % (f, sid))
        head.append(figs[f])
    head_html = "".join(head)
    text = re.sub(r'(<h2 class="t">.*?</h2>)', lambda mm: mm.group(1) + head_html, text, count=1, flags=re.S)

    foot = []
    for f in m.get("foot", []):
        if f not in figs:
            sys.exit("Thiếu src/figs/%s.html (%s)" % (f, sid))
        foot.append(figs[f])
    if m.get("mistakes"):
        foot.append('<aside class="box trap"><b>Hiểu nhầm hay gặp</b><ul>%s</ul></aside>' %
                    "".join("<li>%s</li>" % esc(x) for x in m["mistakes"]))
    if m.get("quiz"):
        qs = []
        for n, q in enumerate(m["quiz"], 1):
            if not 0 <= q["a"] < len(q["o"]):
                sys.exit("Đáp án quiz ngoài phạm vi: %s q%d" % (sid, n))
            qs.append('<div class="qz" role="group" aria-labelledby="%sq%dh" data-id="%sq%d" data-answer="%d"><p class="qq" id="%sq%dh"%s>%s</p><ol class="opts">%s</ol>'
                      '<div class="why" hidden>%s</div><p class="qres" role="status" aria-live="polite"></p></div>' % (
                sid, n, sid, n, q["a"], sid, n, _lang(q["q"]), esc(q["q"]),
                "".join('<li><button type="button"%s>%s</button></li>' % (_lang(o), esc(o)) for o in q["o"]), why_html(q["w"])))
        foot.append('<div class="lm-quiz"><h3 class="deeph">Tự kiểm tra</h3>%s<div class="qscore" data-scope="%sq"></div> <button type="button" class="lnk qreset" data-scope="%sq">Làm lại phần tự kiểm tra</button></div>' % ("".join(qs), sid, sid))
    i = order.index(sid)
    prev_a = '<a class="lm-prev" href="#%s">← %s</a>' % (order[i - 1], esc(labels[order[i - 1]])) if i > 0 else "<span></span>"
    next_a = '<a class="lm-next" href="#%s">%s →</a>' % (order[i + 1], esc(labels[order[i + 1]])) if i + 1 < len(order) else "<span></span>"
    foot.append('<div class="lm-foot">%s<button type="button" class="lm-done" data-sec="%s" aria-pressed="false">Đánh dấu đã học</button>%s</div>' % (prev_a, sid, next_a))
    body = text.rstrip()
    if not body.endswith("</section>"):
        return text
    return body[: -len("</section>")] + "".join(foot) + "</section>"


def main():
    folders = sorted(p for p in CONTENT.iterdir() if p.is_dir() and not p.name.startswith((".", "_")))
    nav, views, seen_ids = [], [], set()
    last_group = None
    legend = read(SRC / "legend.html").strip() if (SRC / "legend.html").exists() else ""
    gloss = load_json("glossary.json")
    metas = load_json("meta.json")
    figs = {f.stem: read(f).strip() for f in (SRC / "figs").glob("*.html")} if (SRC / "figs").exists() else {}
    order, labels = [], {}
    for folder in folders:
        for f in sorted(folder.glob("*.html")):
            if f.name.startswith("_"):
                continue
            sid, lab, _ = section_info(f)
            labels[sid] = lab
            if sid in metas:
                order.append(sid)
    for k in metas:
        if k not in labels:
            sys.exit("meta.json có id không tồn tại: " + k)
    ctx = (gloss, metas, figs, order, labels)

    for idx, folder in enumerate(folders):
        files = sorted(f for f in folder.glob("*.html") if not f.name.startswith("_"))
        secs = [(a, b, highlight_code(convert_practice(decorate(a, b, prep(a, c), ctx)))) for a, b, c in (section_info(f) for f in files)]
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
                for hid, hlabel, htitle in SUBS.get(sid, []):
                    nav.append('<a class="sub3" data-ch="%s" href="#%s">%s %s</a>' % (sid, hid, hlabel, esc(htitle)))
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

    # bảng thuật ngữ
    used = set(re.findall(r'data-term="([^"]+)"', "".join(views)))
    missing = used - gloss.keys()
    if missing:
        sys.exit("Thuật ngữ chưa có trong glossary.json: " + ", ".join(sorted(missing)))
    items = []
    for k, v in sorted(gloss.items(), key=lambda kv: kv[1]["t"].lower()):
        link = ' <a href="%s" target="_blank" rel="noopener">Tài liệu Microsoft Learn ↗</a>' % v["u"] if v.get("u") else ""
        items.append('<div class="gl" id="g-%s"><dt>%s</dt><dd>%s%s</dd></div>' % (k, esc(v["t"]), esc(v["d"]), link))
    gview = ('<div class="view" id="thuat-ngu"><header class="hero"><h1>Bảng thuật ngữ</h1>'
             '<p class="lead">Giải thích bằng lời đơn giản. Thuật ngữ có gạch chấm dưới trong bài sẽ hiện định nghĩa khi bấm. '
             'Chỉ có link khi đã mở và đối chiếu được trang Microsoft Learn. Định nghĩa là bản tóm tắt do AI soạn, hãy đối chiếu tài liệu chính thức.</p></header>'
             '<label class="glq-l" for="glq">Lọc thuật ngữ</label><input id="glq" type="search" placeholder="Gõ để lọc">'
             '<dl>%s</dl></div>' % "".join(items))
    views.append(gview)
    nav.append("<h2>Công cụ học</h2>")
    nav.append('<a href="#thuat-ngu">Bảng thuật ngữ (%d)</a>' % len(gloss))
    gdata = {k: {"t": v["t"], "d": v["d"], "u": v.get("u", "")} for k, v in gloss.items()}
    gjson = '<script type="application/json" id="gloss">%s</script>' % json.dumps(gdata, ensure_ascii=False).replace("</", "<" + chr(92) + "/")

    tpl = read(SRC / "template.html")
    out = (tpl.replace("{{nav}}", "\n  ".join(nav)).replace("{{views}}", "\n".join(views))
              .replace("{{gloss}}", gjson))
    OUT.write_text(out, encoding="utf-8")
    print("OK: %s (%d mục, %d chương)" % (OUT, len(folders), len(seen_ids)))


def run(root):
    """Điểm vào cho vỏ mỏng <khóa>/build.py: lmsbuild.run(Path(__file__).parent)."""
    configure(root)
    main()
