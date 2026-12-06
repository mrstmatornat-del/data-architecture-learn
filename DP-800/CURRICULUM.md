# Chương trình DP-800: Developing AI-Enabled Database Solutions

Bản nháp thiết kế (06/12/2026), do AI soạn từ study guide và các báo cáo rà soát; người dùng rà lại trước khi dùng. Không phải tư vấn bảo mật hay tuân thủ.

## Nguồn và độ tin cậy
- Study guide: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-800 (metadata cập nhật 30/11/2026; "skills measured as of March 12, 2026").
- Trang không nêu số câu, thời lượng; không liệt kê learning path hay module riêng cho DP-800 (link "Get trained" trỏ nhầm sang DP-750). Điểm đạt 700.
- Vì không có module Learn để đối chiếu từng unit, mọi chương dùng nhãn "đã đối chiếu Learn" CHỈ khi đã mở đúng trang tài liệu (URL ghi ở chương); còn lại là "kiến thức nền".
- Link luyện tập trên trang: Practice Assessment http://aka.ms/DP800-PA (cần đăng nhập AI Skills Navigator), exam sandbox https://aka.ms/examdemo. Chưa mở được thì không đưa vào site.
- Tỷ lệ theo chương dưới đây là ước tính của người soạn, không phải số của Learn (guide chỉ có % theo domain).

## Người học và nền giả định
Nhóm SBI nghiêng BI. Giả định: SELECT, JOIN, GROUP BY, INSERT/UPDATE, khóa chính/ngoại; dùng được SSMS hoặc VS Code; Git cơ bản. Dạy từ đầu trong chương: window function, CTE, JSON trong SQL, index và execution plan, transaction và isolation, embedding và khoảng cách vector, HTTP/REST, GraphQL, Managed Identity, pull request và pipeline. Có bài xếp trình độ 10 câu ở ch00 (tự soạn).

## Danh sách chương (13 chương + ch00)
| Chương | Nội dung | Mục đề cương | Ước tính |
|---|---|---|---|
| ch00 | Tổng quan kỳ thi, xếp trình độ, cách học | - | - |
| ch01 | Thiết kế bảng và đối tượng đặc biệt (kiểu dữ liệu, index, columnstore, in-memory, temporal, external, ledger, graph, cột JSON, ràng buộc, SEQUENCE, partition) | D1 | ~10% |
| ch02 | Programmability: view, scalar/TVF, stored procedure, trigger, xử lý lỗi | D1 | ~8% |
| ch03 | T-SQL nâng cao: CTE, window, hàm JSON, REGEXP_*, fuzzy, MATCH, correlated | D1 | ~13% |
| ch04 | Công cụ AI hỗ trợ và MCP: rủi ro bảo mật, Copilot, file instruction, MCP | D1 | ~6% |
| ch05 | Bảo mật dữ liệu: Always Encrypted, DDM, RLS, quyền đối tượng, passwordless, audit | D2 | ~8% |
| ch06 | Hiệu năng: isolation, execution plan, DMV, Query Store, blocking, deadlock | D2 | ~8% |
| ch07 | SQL Database Projects và CI/CD: SDK-style, drift, pipeline, secrets, kiểm soát deploy | D2 | ~8% |
| ch08 | Data API builder: cấu hình, REST/GraphQL, endpoint, deploy, Azure Monitor | D2 | ~8% |
| ch09 | Phát hiện thay đổi: CES, CDC, Change Tracking, Azure Functions SQL trigger, Logic Apps | D2 | ~5% |
| ch10 | Model ngoài và embedding: chọn model, external model, chọn cột, chunk, sinh và duy trì embedding | D3 | ~7% |
| ch11 | Tìm kiếm: full-text và vector (kiểu vector, VECTOR_*, VECTOR_SEARCH, index, ANN vs ENN) | D3 | ~9% |
| ch12 | Hybrid search, RRF, đánh giá hiệu năng tìm kiếm | D3 | ~5% |
| ch13 | RAG với sp_invoke_external_rest_endpoint | D3 | ~5% |

Thư mục theo domain như AB-100/DP-700 (ch01-04 ở `10-domain-1`, ch05-09 ở `20-domain-2`, ch10-13 ở `30-domain-3`).

## Thứ tự học đề xuất (6 đến 7 tuần, khoảng 11-12 giờ đọc + 8-10 giờ lab)
ch00 → ch01 → ch02 → ch03 → ch05 → ch06 → ch09 → ch10 → ch11 → ch12 → ch13 → ch07 → ch08 → ch04 → ôn tập.
Lý do: ch09 (cơ chế phát hiện thay đổi) là tiền đề của "cách duy trì embedding" ở ch10; phần AI (D3) đứng trước CI/CD và DAB để giữ động lực; ch04 để cuối vì cần ý thức bảo mật từ ch05 và ch07. Hai chương dễ làm người học kẹt: ch03 và ch11.

## Lab (mỗi lab một đầu ra kiểm được; dữ liệu mẫu tự sinh)
L1 (ch01-03) schema, bảng temporal, cột JSON, window và REGEXP; L2 (ch05) RLS và DDM so sánh hai vai trò; L3 (ch06) truy vấn chậm và deadlock cài sẵn, tìm bằng Query Store; L4 (ch09-10) trigger hoặc Change Tracking giữ embedding đồng bộ; L5 (ch11-12) vector và hybrid (RRF); L6 (ch13) RAG nhỏ; L7 (ch07) project và pipeline GitHub Actions; L8 (ch08) DAB hai entity và một stored procedure; L9 bài tích hợp cuối khóa. Môi trường cần (nền nào hỗ trợ tính năng nào, GA hay preview, chi phí Azure) CHƯA kiểm chứng: xem mục "Việc đang chờ".

## Sơ đồ và bảng quyết định
Sơ đồ (tối đa 8): bản đồ nền tảng SQL Server/Azure SQL/Fabric; cây chọn bảng đặc biệt; dòng RAG trong T-SQL; chuỗi embedding (dữ liệu, chunk, model, cột vector, index); cây chọn tìm kiếm; RRF; chọn cơ chế thay đổi; vòng CI/CD cho SQL Database Project.
Bảng quyết định đầu mỗi domain (5 cột, mẫu AB-100): D1 view/function/procedure, temporal/ledger/CDC, JSON column/bảng quan hệ; D2 Always Encrypted/DDM/RLS, isolation level, DAB REST/GraphQL/MCP, CES/CDC/Change Tracking/Functions trigger; D3 ANN/ENN, full-text/vector/hybrid, cách duy trì embedding, chunk, RAG hay không.

## Quy ước kỹ thuật
- Build: lõi dùng chung `tools/lms/` (phương án C); `DP-800/build.py` là vỏ mỏng. Chưa chuyển AB-100 và DP-700 sang lõi này (pha 2, làm riêng, so sánh `index.html` trước/sau).
- Khóa tiến độ `dp800.v1`. Không dùng Google Fonts.
- Code mẫu: ≤15 dòng, T-SQL tô màu lúc build, kèm kết quả mẫu tự soạn; không chuỗi kết nối hay key (dùng Managed Identity, placeholder `&lt;endpoint&gt;`). Code dài (>25 dòng) đặt trong khối "Đi sâu" gập.
- Quiz có code: viết trong phần câu luyện tập (cho phép HTML) hoặc thêm trường `code` vào lõi build.
- Không dùng đề thi thật hay dump; mọi số liệu trong câu hỏi truy được về chương.

## Việc đang chờ
- Đã đối chiếu Learn (xem FACTS-LEARN.md): vector, VECTOR_*, VECTOR_SEARCH, vector index, EXTERNAL MODEL và AI_GENERATE_EMBEDDINGS, sp_invoke_external_rest_endpoint, RRF (chỉ có mẫu), full-text, REGEXP_LIKE, JSON_*, EDIT_DISTANCE, CES, CDC, Change Tracking, DAB, SQL Database Projects, file instruction, MCP cho Fabric Warehouse.
- Chưa đối chiếu: các hàm REGEXP_* còn lại, JSON_OBJECTAGG, AI_GENERATE_CHUNKS, "Feature availability" của DAB, MCP cho Fabric lakehouse, full-text trên Fabric, môi trường lab cụ thể và chi phí.
- Viết ch00 đầy đủ (xếp trình độ), ch03 và ch11 làm mẫu (ba chương khác loại), cho người học thử, rồi nhân rộng.
- Sau khi có nội dung: thêm bước build vào `.github/workflows/pages.yml` (IS 13), thẻ DP-800 ở `index.html` gốc và README gốc.

## Chính sách SBI liên quan (nhắc một lần)
IS 19 Secure Development Policy (code, CI/CD); IS 13 Change Management Policy (sửa workflow); IS 14 và IS 26 (nếu lab dùng dịch vụ Azure hoặc AI mới, nộp form New Third-Party; ISMS xác nhận); IS 28 AI Policy. Danh sách: https://app.notion.com/p/325b1344ecea8040a8e1d7e8ef2bd7df. Không dùng dữ liệu khách hàng trong ví dụ.
