# Web ôn tập DP-700

## Mở trang
Bấm đúp **`mo-trang.bat`** (hoặc bấm đúp `index.html`). Không cần server, không cần cài gì để xem.
Chữ đẹp hơn khi có Internet (Google Fonts); offline vẫn đọc được bằng font hệ thống.

## Cấu trúc thư mục
```
DP-700/
  index.html        <- TẠO TỰ ĐỘNG, đừng sửa tay
  build.py          <- ghép content/ thành index.html
  build.bat         <- bấm đúp để build (cần Python 3)
  mo-trang.bat      <- build rồi mở trang
  CURRICULUM.md     <- thiết kế chương trình
  assets/
    style.css       <- giao diện
    app.js          <- chuyển mục theo thanh trái
    img/            <- ảnh của bạn (tự tạo thư mục khi cần)
  src/
    template.html   <- khung trang
    legend.html     <- chú thích nhãn "đã đối chiếu Learn / kiến thức nền"
    glossary.json   <- thuật ngữ
    meta.json       <- mục tiêu, thời lượng, câu tự kiểm tra, sơ đồ theo chương
    figs/           <- sơ đồ SVG
  content/          <- NỘI DUNG, chỉ sửa ở đây
    00-tong-quan/            mục đơn (không có _index.html)
    10-domain-1/             ch01-ch04
    20-domain-2/             ch05-ch08
    30-domain-3/             ch09-ch12
    85-so-do/                sơ đồ tư duy
    90-on-tap/               bản đồ đề cương, tổng hợp, luyện tập, lộ trình, nguồn, thực hành
```
Thứ tự hiển thị theo **tên thư mục và tên file** (hãy giữ tiền tố số). Mỗi domain có `_index.html` (tiêu đề, mô tả).

## 12 chương
| Domain | Chương |
|---|---|
| 1 · Implement and manage | ch01 Workspace và OneLake, ch02 Vòng đời (ALM), ch03 Bảo mật và governance, ch04 Orchestration |
| 2 · Ingest and transform | ch05 Loading pattern, ch06 Batch: chọn store và công cụ, ch07 Transform PySpark/SQL/KQL, ch08 Streaming |
| 3 · Monitor and optimize | ch09 Giám sát và cảnh báo, ch10 Xử lý sự cố, ch11 Tối ưu lakehouse và Spark, ch12 Tối ưu warehouse, Eventhouse, query |

## Thêm kiến thức mới
**Thêm chương vào domain có sẵn:** tạo file `content/20-domain-2/ch09-ten-chuong.html` (đổi tên cho đúng domain):
```html
<section class="ch" id="ch13">
  <span class="tag">Domain 2 · Ingest</span>
  <h2 class="t">13. Tên chương</h2>
  <p>Nội dung...</p>
</section>
```
- `id` phải **không trùng** với chương khác.
- Tiêu đề ở `<h2 class="t">` được dùng làm tên trong thanh trái và mục lục domain.
- Thêm khóa cùng `id` vào `src/meta.json`; thuật ngữ mới vào `src/glossary.json`.

**Thêm ảnh:** bỏ file vào `assets/img/`, dùng `<img src="assets/img/ten.png" alt="mô tả" style="max-width:100%">`.

**Mẫu có sẵn để copy:** hộp ví dụ `<div class="box ex">`, bẫy thi `<div class="box trap">`, hộp thông tin `<div class="box">`, bảng bọc trong `<div class="tw"><table>...`, phần đi sâu `<h3 class="deeph">`, nhãn `<span class="v">đã đối chiếu Learn</span>` và `<span class="u">kiến thức nền</span>`, câu hỏi `<details class="q">` (xem `content/90-on-tap/a2-luyen-tap.html`).

## Build lại
Sau mỗi lần sửa `content/` hoặc `src/`, bấm đúp `build.bat` (hoặc `python build.py`). Lỗi trùng `id`, thiếu thuật ngữ hay thiếu sơ đồ sẽ được báo ngay.

## Lưu ý
- Nội dung là bản nháp do AI soạn, tự viết, không dùng đề thi thật. Tính năng Fabric và trạng thái preview/GA đổi nhanh; hãy đối chiếu Microsoft Learn và study guide DP-700 hiện hành trước khi thi.
- Nếu thêm tài liệu hay dữ liệu của khách hàng, xác nhận hợp đồng của họ cho phép trước khi đưa vào.

## Thành phần học tập (LMS)
- `src/glossary.json`: bảng thuật ngữ (khóa, `t` tên, `d` định nghĩa, `u` link Learn đã kiểm chứng, `m` chuỗi tự gắn gạch chấm trong bài). Build dừng nếu thiếu khóa.
- `src/meta.json`: theo id chương: thời lượng, mục tiêu, thuật ngữ nên biết trước, một câu, hiểu nhầm hay gặp, câu tự kiểm tra, sơ đồ (`fig`).
- `src/figs/*.html`: sơ đồ SVG dùng các lớp màu có sẵn (`ac`, `bx`, `gd`, `wn`, `ln`, `b`, `s`).
- Tiến độ, kết quả tự kiểm tra và chế độ Người mới/Ôn thi lưu trong localStorage (`dp700.v1`) của từng trình duyệt, không đè `ab100.v1`.
- `.claude/` (agent, skill) chỉ dành cho máy local, không đưa lên repo public.
