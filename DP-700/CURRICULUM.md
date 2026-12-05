# Chương trình học DP-700 (Fabric Data Engineer Associate)

Bản nháp thiết kế, theo mô hình AB-100 trong repo này. Đã đối chiếu study guide DP-700 trên learn.microsoft.com ngày 06/12/2026 (trang ghi cập nhật 30/11/2026): cả ba domain 30–35%, thi 100 phút, điểm đạt 700. Nên đối chiếu lại trước khi thi vì Fabric đổi nhanh.

## 1. Mục tiêu và người học
- Người học: kỹ sư/analyst SBI có SQL hoặc BI, chưa chắc biết Fabric, Spark, KQL.
- Kết quả: (a) qua kỳ thi DP-700; (b) tự dựng được một giải pháp Fabric end-to-end nhỏ (ingest, transform, serve, giám sát).
- Cách thi: đề thiên tình huống, nên mỗi chương dạy "khi nào dùng gì, vì sao, đánh đổi gì".

## 2. Năm vai trò (agent) và việc của từng vai

| Agent | Vai trò trong chương trình | Dùng khi |
|---|---|---|
| `dp700-instructional-designer` | Ánh xạ đề cương sang chương, mục tiêu Bloom, thứ tự, bài đánh giá | Dựng/rà một chương, kiểm độ phủ |
| `dp700-data-engineer` | Xác minh kỹ thuật, bảng quyết định, code mẫu, thiết kế lab | Soạn nội dung, kiểm lab |
| `dp700-trainer` | Giáo án buổi, kịch bản demo, thảo luận, exit ticket | Chuẩn bị buổi dẫn |
| `dp700-tutor` | Gia sư 1-1: giải thích, câu hỏi luyện, vá lỗ hổng | Người học tự ôn |
| `dp700-techlead` | Cấu trúc repo, build, deploy, localStorage, rủi ro | Trước khi build/đưa lên Pages |

Luồng làm một chương: designer (mục tiêu, khung) -> data-engineer (nội dung đúng, lab chạy) -> designer (câu tự kiểm tra) -> trainer (giáo án) -> techlead (build, kiểm tra) -> tutor (người học dùng).

## 3. Khung nội dung: 3 domain, 12 chương

Giữ cấu trúc AB-100: `00-tong-quan`, ba thư mục domain, `85-so-do`, `90-on-tap`.

### 00 Tổng quan (10 phút)
- ch00: Kỳ thi, bản đồ Fabric (OneLake, Lakehouse, Warehouse, Eventhouse, pipeline, Dataflow Gen2, notebook, semantic model), trọng số, lộ trình.

### Domain 1: Implement and manage an analytics solution (~30–35%)
| Chương | Nội dung chính | Mục tiêu (Bloom) | Lab |
|---|---|---|---|
| ch01 Workspace và OneLake | Workspace settings (Spark, domain, OneLake, data workflow), capacity, shortcut so với mirroring | Configure workspace; Choose shortcut/mirroring/copy | L1: dựng workspace, tạo shortcut tới nguồn mẫu |
| ch02 Vòng đời (ALM) | Git integration, database projects, deployment pipelines, rule theo môi trường | Implement version control và deployment | L2: nối Git, deploy Dev sang Test |
| ch03 Bảo mật và governance | Workspace/item access, RLS/CLS/OLS, dynamic data masking, sensitivity label, endorsement, audit | Configure đúng cấp quyền tối thiểu | L3: RLS + masking trên Warehouse |
| ch04 Orchestration | Pipeline, notebook, Dataflow Gen2: chọn công cụ; schedule, event trigger, parameter, dynamic expression | Choose công cụ; Implement luồng có tham số | L4: pipeline gọi notebook, có tham số và trigger |

### Domain 2: Ingest and transform data (~30–35%)
| Chương | Nội dung chính | Mục tiêu | Lab |
|---|---|---|---|
| ch05 Loading pattern | Full, incremental, watermark, SCD, chuẩn bị dimensional model | Design và Implement incremental load | L5: incremental bằng watermark vào Delta |
| ch06 Batch: chọn store và công cụ | Lakehouse vs Warehouse; Dataflow vs pipeline vs notebook vs T-SQL | Choose store/engine theo ràng buộc | L6: cùng một bài toán làm bằng hai cách, so sánh |
| ch07 Transform với PySpark, SQL, KQL | Join, aggregate, denormalize, trùng, thiếu, dữ liệu đến muộn | Implement transform đúng và idempotent | L7: làm sạch + dedup + late-arriving |
| ch08 Streaming | Eventstream, Eventhouse/KQL, Spark Structured Streaming, windowing | Choose streaming engine; Implement window | L8: Eventstream sang Eventhouse, truy vấn tumbling window |

### Domain 3: Monitor and optimize an analytics solution (~30–35%)
| Chương | Nội dung chính | Mục tiêu | Lab |
|---|---|---|---|
| ch09 Giám sát và cảnh báo | Monitoring hub, run history, semantic model refresh, alert | Monitor ingest/transform/refresh | L9: dựng cảnh báo cho pipeline lỗi |
| ch10 Xử lý sự cố | Lỗi pipeline, dataflow, notebook, Eventhouse, Eventstream, T-SQL | Troubleshoot từ log/thông báo lỗi | L10: bộ "lỗi cài sẵn", tìm và sửa |
| ch11 Tối ưu lakehouse và Spark | V-Order, OPTIMIZE, VACUUM, partition, small files, Spark config | Optimize table và job | L11: đo trước/sau OPTIMIZE |
| ch12 Tối ưu warehouse, Eventhouse, query | Cache, statistics, policy Eventhouse, tối ưu truy vấn | Optimize query và pipeline | L12: sửa 3 truy vấn chậm |

Phần cuối: `85-so-do` (sơ đồ tư duy), `90-on-tap` (bản đồ đề cương, bảng tổng hợp, luyện tập theo chương và theo domain, lộ trình, nguồn, thực hành).

## 4. Bảng quyết định bắt buộc (xương sống của đề tình huống)
1. Lakehouse vs Warehouse vs Eventhouse.
2. Dataflow Gen2 vs pipeline vs notebook (theo khối lượng, kỹ năng đội, logic).
3. Shortcut vs mirroring vs copy data.
4. Eventstream vs Spark Structured Streaming vs KQL.
5. Direct Lake vs Import vs DirectQuery.
Mỗi bảng: tiêu chí, khi nào chọn, khi nào KHÔNG, bẫy thi.

## 5. Lộ trình 6 tuần (6 đến 8 giờ/tuần)
| Tuần | Nội dung | Sản phẩm |
|---|---|---|
| 1 | ch00 và Domain 1: ch01–ch02 | Workspace có Git, deploy Dev -> Test |
| 2 | Domain 1: ch03–ch04 | RLS/masking chạy được; pipeline có tham số |
| 3 | Domain 2: ch05–ch06 | Incremental load; bảng so sánh công cụ |
| 4 | Domain 2: ch07–ch08 | Pipeline batch hoàn chỉnh; luồng streaming nhỏ |
| 5 | Domain 3: ch09–ch12 | Cảnh báo; nhật ký 3 sự cố đã sửa; số đo tối ưu |
| 6 | Ôn: bảng tổng hợp, luyện tập tự soạn, Practice Assessment chính thức | Danh sách chủ đề yếu và kế hoạch vá |

Mô hình buổi dẫn (trainer): tuần 1 đến 5 mỗi tuần 1 buổi 120 phút + tự học; tuần 6 làm clinic hỏi đáp.

## 6. Cấu trúc kỹ thuật (techlead)
```
DP-700/
  CURRICULUM.md            <- file này
  content/00-tong-quan, 10-domain-1, 20-domain-2, 30-domain-3, 85-so-do, 90-on-tap
  src/template.html, legend.html, glossary.json, meta.json, figs/
  assets/style.css, app.js
  build.py, build.bat, mo-trang.bat
```
- Khởi tạo bằng cách sao `AB-100/` làm khung, rồi đổi nội dung; khuyến nghị sau đó tách `build.py` dùng chung để không phân kỳ (quyết định của techlead).
- localStorage dùng khóa `dp700.v1`, không đè `ab100.v1`.
- Thêm một thẻ DP-700 vào `index.html` gốc; kiểm tra `pages.yml` build cả hai thư mục.
- Sơ đồ SVG: Fabric map, decision tree lưu trữ, luồng incremental, kiến trúc streaming, medallion, vòng đời ALM.

## 7. Quy tắc nội dung
- Tự soạn; không dùng đề thi thật hay dump. Câu hỏi tình huống, mỗi đáp án sai có lý do.
- Mỗi sự kiện gắn "đã đối chiếu Learn" (URL đã mở) hoặc "kiến thức nền".
- Lab dùng dữ liệu mẫu công khai hoặc tự sinh; không dùng dữ liệu khách hàng; dọn tài nguyên sau lab.
- Tính năng Fabric đổi nhanh: ghi ngày đối chiếu cho mỗi chương.

## 8. Tuân thủ SBI (nhắc)
- Mã nguồn, CI/CD, repo: IS 19 Secure Development Policy. Thay đổi deploy: IS 13 Change Management Policy. Chia sẻ nội dung: IS 05, IS 18. Danh sách: https://app.notion.com/p/325b1344ecea8040a8e1d7e8ef2bd7df
- Repo là public: không đưa `.claude/`, bí mật, dữ liệu khách hàng, đề thi thật lên.
- Nếu dùng dữ liệu hay môi trường của khách hàng, xác nhận hợp đồng khách hàng cho phép dùng AI.
- Kết quả bài tập chỉ để người học tự cải thiện, không dùng đánh giá nhân sự.
- Tài liệu này là bản nháp, không phải tư vấn bảo mật hay tuân thủ; người dùng rà soát trước khi phát hành.

## 9. Thứ tự làm tiếp (đề xuất)
1. Đối chiếu study guide hiện hành, cập nhật mục 3 (designer + data-engineer).
2. Techlead dựng khung `DP-700/` từ AB-100 và build thử khung rỗng.
3. Viết ch00 và ch01 làm mẫu, chạy cả vòng designer -> engineer -> trainer; rồi nhân ra các chương còn lại.
4. Soạn `glossary.json`, `meta.json`, câu tự kiểm tra, sơ đồ.
5. Thử với 2 đến 3 người học, chỉnh, rồi mới triển khai Pages (chỉ khi bạn yêu cầu).
