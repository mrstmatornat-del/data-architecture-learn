"""Tô màu cú pháp cho khối <pre><code> ngay lúc build (không cần JS, chạy offline).

Hỗ trợ: PySpark, T-SQL, KQL, biểu thức pipeline, JSON, YAML (chuỗi, số, comment, từ khóa SQL).
Bản dùng chung (tools/lms): thêm từ khóa T-SQL cho DP-800, biến @x, nhãn JSON và YAML.
Đoán ngôn ngữ từ nội dung; nhãn hiển thị ở góc khối code.
"""
import html
import re

SQL_KW = ("select from where group by order having join left right inner outer full cross on as and or not in is null "
          "case when then else end insert into values update set delete merge using matched create table view alter drop "
          "top limit distinct union all with over partition qualify exec grant deny revoke to schema function returns "
          "begin declare if exists identity default primary key unique cast convert between like asc desc copy "
          "output inserted deleted try catch throw transaction commit rollback tran trigger procedure proc return while "
          "window rows range preceding following unbounded current row external model vector index columnstore clustered "
          "nonclustered temporal period system_time sequence next value for security policy filter predicate block masked "
          "masking_function ledger graph node edge match").split()
PY_KW = ("import from as def return if elif else for while in not and or is None True False class with try except "
         "finally lambda yield pass break continue").split()
KQL_KW = ("where project extend summarize by count take limit top sort order asc desc join on kind let distinct union "
          "render bin ago now datetime timespan between has contains startswith in mv-expand materialize parse "
          "evaluate print set-or-replace set append").split()

KEYWORDS = {"PySpark": PY_KW, "KQL": KQL_KW, "T-SQL": SQL_KW, "Expression": [], "JSON": [], "YAML": []}

TOKEN = re.compile(
    r"(?P<c>(?:#|--|//)[^\n]*)"
    r"|(?P<s>'[^'\n]*'|\"[^\"\n]*\")"
    r"|(?P<n>(?<![\w.])\d+(?:\.\d+)?(?!\w))"
    r"|(?P<f>[A-Za-z_][A-Za-z0-9_]*(?=\())"
    r"|(?P<v>@@?[A-Za-z_]\w*)"
)
SPLIT_TAGS = re.compile(r"(<[^>]+>|&\w+;)")
PRE = re.compile(r"<pre>\s*<code>(.*?)</code>\s*</pre>", re.S)

JSON_START = re.compile(r"\s*[\[{]")
JSON_KEY = re.compile(r'"[^"\n]+"\s*:')
YAML_HINT = re.compile(
    r"^\s*(?:on|jobs|steps|trigger|pool|stages|runs-on|uses|name|entities|data-source)\s*:\s*$"
    r"|^\s*-\s+(?:task|script|name|uses|run)\s*:", re.M)
SQL_HINT = re.compile(r"\b(select|insert|create table)\b", re.I)


def guess_lang(code):
    if JSON_START.match(code) and JSON_KEY.search(code):
        return "JSON"
    if YAML_HINT.search(code) and not SQL_HINT.search(code):
        return "YAML"
    if re.search(r"\bspark\.|\bdf\b|\bimport\b|\bdef\b|\.withColumn|\.write\.|notebookutils|display\(", code):
        return "PySpark"
    if re.search(r"^\s*\|", code, re.M) or re.search(r"\b(summarize|mv-expand|ingestion_time|arg_max)\b|^\s*\.(show|set|create|alter)\b", code, re.M):
        return "KQL"
    if re.search(r"@pipeline|@activity|@concat|@formatDateTime|@utcnow", code):
        return "Expression"
    return "T-SQL"


def _kw_regex(lang):
    kws = KEYWORDS[lang]
    if not kws:
        return None
    alt = "|".join(re.escape(k) for k in sorted(kws, key=len, reverse=True))
    flags = 0 if lang == "PySpark" else re.I
    return re.compile(r"(?<![&\w.@-])(" + alt + r")(?![\w-])", flags)


def _plain(text, kw):
    if not kw or not text:
        return text
    return "".join(p if p.startswith(("<", "&")) else kw.sub(r'<span class="k">\1</span>', p)
                   for p in SPLIT_TAGS.split(text))


def _one(m):
    code = m.group(1)
    lang = guess_lang(html.unescape(code))
    kw = _kw_regex(lang)
    out, pos = [], 0
    for t in TOKEN.finditer(code):
        out.append(_plain(code[pos:t.start()], kw))
        g, s = t.lastgroup, t.group(0)
        if g == "v" and lang != "T-SQL":
            out.append(s)  # biến @x chỉ tô trong T-SQL (Expression dùng @pipeline() v.v.)
        elif lang in ("JSON", "YAML") and g == "c" and not s.startswith("#"):
            out.append(s)  # // và -- không phải chú thích trong JSON/YAML (URL, giá trị)
        else:
            if g == "f":
                g = "k" if kw and kw.fullmatch(s) else "f"
            if g == "v":
                g = "var"  # tránh trùng class .v (nhãn "đã đối chiếu Learn")
            out.append('<span class="%s">%s</span>' % (g, s))
        pos = t.end()
    out.append(_plain(code[pos:], kw))
    return '<pre data-lang="%s" tabindex="0" role="region" aria-label="Code %s"><code>%s</code></pre>' % (lang, lang, "".join(out))


def highlight_code(text):
    return PRE.sub(_one, text)
