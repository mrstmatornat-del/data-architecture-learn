"""Sinh sơ đồ tư duy AB-100 từ một cây dữ liệu duy nhất:
  - content/85-so-do/so-do.html  (cây gập/mở trong web)
  - so-do-tu-duy.drawio          (mở bằng extension draw.io)
Sửa TREE rồi chạy:  python tools/mindmap.py  &&  python build.py
"""
import html, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parent.parent

TREE = ("AB-100 · Agentic AI Business Solutions Architect", [
 ("Domain 1 · Plan (35–40%)", [
  ("Yêu cầu & dữ liệu grounding", [
   "Đánh giá use case: task automation, data analytics, ra quyết định",
   "Rà soát dữ liệu: accuracy, relevance, timeliness, cleanliness, availability",
   "RAG: agent trả lời dựa trên nguồn của bạn",
   "Giới hạn knowledge source (generative: 25 website; classic: 4)",
  ]),
  ("Chiến lược AI & nền tảng", [
   "Build / buy / extend",
   "Harness: standard, Microsoft Copilot, Customer Conversation",
   "Declarative agent: chỉ phản hồi khi người dùng gọi",
   "Custom engine agent: chủ động + điều phối riêng",
   "Agent Registry / Agent 365",
  ]),
  ("CAF adoption", [
   "Plan: use case, giá trị, rủi ro",
   "Ready: landing zone (platform + workload), governance baseline",
   "Govern: chính sách, RAI",
   "Secure: bảo mật dữ liệu và agent",
   "Manage: vận hành, giám sát",
  ]),
  ("ROI, TCO, model router", [
   "Copilot Credits: tính phí theo mức dùng",
   "Deployment: Global / DataZone / Standard / Provisioned / Batch / Developer",
   "Model router: Balanced / Quality / Cost",
   "Router DataZone Standard không định tuyến tới Claude",
  ]),
 ]),
 ("Domain 2 · Design (30–35%)", [
  ("Copilot Studio", [
   "Orchestration: classic và generative",
   "NLU / NLU+ / CLU",
   "System topic: Fallback, Escalate",
   "Agent flows, prompt tool",
   "Child agent và connected agent",
   "Giới hạn tool: 128 (khuyến nghị 25–30)",
  ]),
  ("Mở rộng: MCP, A2A, Computer Use", [
   "MCP: Streamable transport, tools + resources, cần generative orchestration",
   "A2A: agent giao tiếp với agent",
   "Computer Use: thao tác UI khi không có API",
  ]),
  ("Agent dựng sẵn: Dynamics 365", [
   "Sales: glossary/synonym trong SalesSpecificQnA (cần Copilot Studio Author)",
   "Customer Service: Contact Center, Bot-as-an-Agent vs Bot-in-the-Loop, handoff",
   "Finance & Operations: in-app help (tệp / SharePoint), virtual entities cho agent chat",
   "Dual-write, ERP MCP server",
  ]),
  ("Power Platform", [
   "AI Builder, prompt builder, .Predict, credit rate",
   "Generative pages, Power Apps MCP server",
   "Copilot control trên canvas app: ngừng cho app mới từ 2/2/2026",
  ]),
 ]),
 ("Domain 3 · Deploy (20–25%)", [
  ("Giám sát & kiểm thử", [
   "Analytics trong Copilot Studio",
   "Tracing: Application Insights / OpenTelemetry",
   "Evaluators dạng rubric",
   "AI Red Teaming Agent: ASR",
  ]),
  ("ALM", [
   "Solution: managed vs unmanaged",
   "Environment variables, connection references",
   "Pipelines, GitHub Actions",
   "Agent deployment wizard",
   "Vòng đời model Foundry: Preview, GA, Legacy, Deprecated, Retired (410 Gone)",
  ]),
  ("Bảo mật, quản trị, RAI", [
   "DLP data policy, managed environments",
   "Prompt Shields: direct vs indirect",
   "Content Safety",
   "Purview audit",
   "Data residency, EU Data Boundary",
   "6 nguyên tắc Responsible AI",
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
  <h2 class="t">Sơ đồ tư duy AB-100</h2>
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
    xml = '<mxfile host="app.diagrams.net"><diagram name="AB-100"><mxGraphModel dx="1400" dy="900" grid="0" page="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>%s</root></mxGraphModel></diagram></mxfile>' % "".join(cells)
    (ROOT / "so-do-tu-duy.drawio").write_text(xml, encoding="utf-8")

web(); drawio(); print("OK")
