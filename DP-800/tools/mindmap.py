"""Sinh sơ đồ tư duy DP-800 từ một cây dữ liệu duy nhất:
  - content/85-so-do/so-do.html  (cây gập/mở trong web)
  - so-do-tu-duy.drawio          (mở bằng extension draw.io)
Sửa TREE rồi chạy:  python tools/mindmap.py  &&  python build.py
"""
import html, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parent.parent

TREE = ("DP-800 · Developing AI-Enabled Database Solutions", [
 ("Domain 1 · Design and develop (35–40%)", [
  ("Đối tượng cơ sở dữ liệu (ch01)", [
   "Kiểu dữ liệu, cột, index, columnstore",
   "Bảng đặc biệt: in-memory, temporal, external, ledger, graph",
   "Cột JSON và index trên JSON",
   "Ràng buộc: PRIMARY KEY, FOREIGN KEY, UNIQUE, CHECK, DEFAULT",
   "SEQUENCE; chia partition cho bảng và index",
  ]),
  ("Lập trình trong SQL (ch02)", [
   "View, scalar function, table-valued function",
   "Stored procedure và trigger",
   "Xử lý lỗi: TRY/CATCH, THROW",
  ]),
  ("T-SQL nâng cao (ch03)", [
   "CTE, window function (ROW_NUMBER, RANK, SUM OVER, LAG)",
   "Correlated query, EXISTS và NOT EXISTS",
   "JSON: JSON_VALUE, OPENJSON, JSON_OBJECT, JSON_ARRAYAGG, JSON_CONTAINS",
   "Regular expression: REGEXP_LIKE (cần compatibility level 170)",
   "Fuzzy matching: EDIT_DISTANCE, JARO_WINKLER_DISTANCE",
  ]),
  ("Công cụ AI hỗ trợ và MCP (ch04)", [
   "Rủi ro bảo mật khi dùng công cụ AI với cơ sở dữ liệu",
   "GitHub Copilot và file instruction (.github/instructions)",
   "MCP: kết nối công cụ AI tới nguồn dữ liệu, duyệt trước khi chạy",
  ]),
 ]),
 ("Domain 2 · Secure, optimize, deploy (35–40%)", [
  ("Bảo mật dữ liệu (ch05)", [
   "Always Encrypted, Dynamic Data Masking, Row-Level Security",
   "Quyền theo đối tượng, truy cập không mật khẩu",
   "Audit",
  ]),
  ("Hiệu năng (ch06)", [
   "Isolation level, blocking, deadlock",
   "Execution plan, DMV, Query Store",
  ]),
  ("SQL Database Projects và CI/CD (ch07)", [
   "SDK-style project, build ra .dacpac, deploy bằng SqlPackage",
   "Pipeline GitHub Actions, drift, secrets, kiểm soát deploy",
  ]),
  ("Data API builder (ch08)", [
   "dab-config.json: entity, quyền theo role",
   "REST, GraphQL, SQL MCP Server",
   "Triển khai và giám sát",
  ]),
  ("Phát hiện thay đổi (ch09)", [
   "Change Tracking: đồng bộ, nhẹ, chỉ biết dòng nào đổi",
   "CDC: bất đồng bộ, đọc transaction log, có giá trị trước và sau",
   "CES: đẩy thay đổi ra Event Hubs hoặc Eventstream (preview)",
   "Azure Functions SQL trigger, Logic Apps",
  ]),
 ]),
 ("Domain 3 · AI capabilities (25–30%)", [
  ("Model ngoài và embedding (ch10)", [
   "CREATE EXTERNAL MODEL, AI_GENERATE_EMBEDDINGS",
   "Chọn cột để embed, chunking",
   "Giữ embedding mới: nối với ch09",
   "Managed Identity, không để key trong SECRET",
  ]),
  ("Tìm kiếm: full-text và vector (ch11)", [
   "Kiểu vector: tối đa 1.998 chiều (float32), 3.996 (float16)",
   "VECTOR_DISTANCE: chính xác (ENN), không dùng index",
   "VECTOR_SEARCH + vector index: gần đúng (ANN), đánh đổi recall",
   "ENN khi tập sau lọc dưới khoảng 50.000 vector",
   "Vector index và VECTOR_SEARCH: preview ở SQL Server 2025",
  ]),
  ("Hybrid search và RRF (ch12)", [
   "Full-text + vector, trộn xếp hạng",
   "RRF: điểm 1/(k + thứ hạng), mẫu của Learn dùng k = 60; không có hàm RRF dựng sẵn",
   "Đánh giá chất lượng tìm kiếm",
  ]),
  ("RAG với REST endpoint (ch13)", [
   "sp_invoke_external_rest_endpoint: gọi model từ T-SQL",
   "Truy xuất, ghép ngữ cảnh, gọi model",
   "Rủi ro exfiltration, danh sách domain cho phép",
  ]),
 ]),
])


# ---------- web ----------
def node(n, depth):
    if isinstance(n, str):
        return '<li class="mm-leaf">%s</li>' % html.escape(n)
    label, kids = n
    op = " open" if depth == 0 else ""
    inner = "".join(node(k, depth + 1) for k in kids)
    return '<li><details class="mm d%d"%s><summary>%s</summary><ul>%s</ul></details></li>' % (
        min(depth, 3), op, html.escape(label), inner)

def web():
    body = node(TREE, 0)
    page = '''<section class="ch" id="so-do">
  <span class="tag">Sơ đồ</span>
  <h2 class="t">Sơ đồ tư duy DP-800</h2>
  <p>Bấm vào từng nhánh để mở các ý. <button type="button" class="mm-btn" onclick="document.querySelectorAll('details.mm').forEach(function(d){d.open=true})">Mở hết</button> <button type="button" class="mm-btn" onclick="document.querySelectorAll('details.mm').forEach(function(d){d.open=false});document.querySelector('details.mm').open=true">Thu gọn</button></p>
  <ul class="mm-tree">%s</ul>
  <p class="note">Bản draw.io của cùng sơ đồ: tệp <b>so-do-tu-duy.drawio</b> trong thư mục web.</p>
</section>
''' % body
    d = ROOT / "content" / "85-so-do"
    d.mkdir(exist_ok=True)
    (d / "so-do.html").write_text(page, encoding="utf-8")

# ---------- drawio ----------
def leaves(n):
    return 1 if isinstance(n, str) else sum(leaves(k) for k in n[1])

def drawio():
    cells, eid = [], [1]
    W = [260, 230, 250, 420]; X = [0, 330, 640, 960]
    COL = ["#1f4e9c", "#2e7d32", "#b26a00"]
    H, GAP = 34, 10
    def nid():
        eid[0] += 1; return "n%d" % eid[0]
    def add(n, depth, y0, parent, color):
        text = n if isinstance(n, str) else n[0]
        h = leaves(n)
        cy = y0 + h * (H + GAP) / 2 - (H + GAP) / 2
        i = nid()
        fill = color or "#1f4e9c"
        if depth == 0: st = "rounded=1;whiteSpace=wrap;fillColor=#14325f;fontColor=#ffffff;fontStyle=1;strokeColor=none;"
        elif depth == 1: st = "rounded=1;whiteSpace=wrap;fillColor=%s;fontColor=#ffffff;fontStyle=1;strokeColor=none;" % fill
        elif depth == 2: st = "rounded=1;whiteSpace=wrap;fillColor=#ffffff;strokeColor=%s;strokeWidth=2;fontStyle=1;" % fill
        else: st = "rounded=1;whiteSpace=wrap;fillColor=#f5f7fb;strokeColor=#c5cdd9;align=left;spacingLeft=6;fontSize=11;"
        st += "treeFolding=1;treeMoving=1;"
        w = W[min(depth, 3)]
        hh = H if depth < 3 else H
        cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="1"><mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>' % (i, html.escape(text, quote=True), st, X[min(depth, 3)], cy, w, hh))
        if parent:
            cells.append('<mxCell id="%s" style="edgeStyle=orthogonalEdgeStyle;rounded=1;endArrow=none;strokeColor=%s;strokeWidth=2;treeFolding=1;" edge="1" parent="1" source="%s" target="%s"><mxGeometry relative="1" as="geometry"/></mxCell>' % (nid(), fill, parent, i))
        if not isinstance(n, str):
            y = y0
            for k in n[1]:
                add(k, depth + 1, y, i, color)
                y += leaves(k) * (H + GAP)
    y = 0
    # root
    rid_dummy = None
    add_root_children = TREE[1]
    # gốc đặt giữa toàn cây
    total = leaves(TREE)
    root_id = nid()
    cells.append('<mxCell id="%s" value="%s" style="rounded=1;whiteSpace=wrap;fillColor=#14325f;fontColor=#ffffff;fontStyle=1;fontSize=14;strokeColor=none;treeFolding=1;treeMoving=1;" vertex="1" parent="1"><mxGeometry x="-300" y="%d" width="240" height="70" as="geometry"/></mxCell>' % (root_id, html.escape(TREE[0], quote=True), total * (H + GAP) / 2 - 40))
    for idx, dom in enumerate(TREE[1]):
        add(dom, 1, y, root_id, COL[idx])
        y += leaves(dom) * (H + GAP)
    xml = '<mxfile host="app.diagrams.net"><diagram name="DP-800"><mxGraphModel dx="1400" dy="900" grid="0" page="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>%s</root></mxGraphModel></diagram></mxfile>' % "".join(cells)
    (ROOT / "so-do-tu-duy.drawio").write_text(xml, encoding="utf-8")

web(); drawio(); print("OK")
