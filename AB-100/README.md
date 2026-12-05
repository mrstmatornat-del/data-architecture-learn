# Web ôn tập AB-100

## Mở trang
Bấm đúp **`mo-trang.bat`** (hoặc bấm đúp `index.html`). Không cần server, không cần cài gì để xem.
Chữ đẹp hơn khi có Internet (Google Fonts); offline vẫn đọc được bằng font hệ thống.

## Cấu trúc thư mục
```
web/
  index.html        <- TẠO TỰ ĐỘNG, đừng sửa tay
  build.py          <- ghép content/ thành index.html
  build.bat         <- bấm đúp để build (cần Python 3)
  mo-trang.bat      <- build rồi mở trang
  assets/
    style.css       <- giao diện
    app.js          <- chuyển mục theo thanh trái
    img/            <- ảnh của bạn (tự tạo thư mục khi cần)
  src/
    template.html   <- khung trang
    legend.html     <- chú thích nhãn "đã đối chiếu Learn / kiến thức nền"
  content/          <- NỘI DUNG, chỉ sửa ở đây
    00-tong-quan/            mục đơn (không có _index.html)
    10-domain-1/             một domain = một trang riêng ở thanh trái
      _index.html            tiêu đề + mô tả domain + dòng cấu hình
      ch01-....html          mỗi file = một chương
    20-domain-2/ ...
    30-domain-3/ ...
    90-on-tap/ ...
```
Thứ tự hiển thị theo **tên thư mục và tên file** (hãy giữ tiền tố số).

## Thêm kiến thức mới
**Thêm chương vào domain có sẵn:** tạo file `content/20-domain-2/ch07-ten-chuong.html`:
```html
<section class="ch" id="ch10">
  <span class="tag">Domain 2 · Design</span>
  <h2 class="t">10. Tên chương</h2>
  <p>Nội dung...</p>
</section>
```
- `id` phải **không trùng** với chương khác.
- Tiêu đề ở `<h2 class="t">` được dùng làm tên trong thanh trái và mục lục domain.

**Thêm một mục mới (ví dụ ghi chú thực hành, tài liệu đội):**
1. Tạo thư mục `content/40-ghi-chu-thuc-hanh/`.
2. Tạo `_index.html`:
   ```html
   <!-- nav: Ghi chú thực hành -->
   <!-- group: Tài liệu của đội -->
   <!-- toc: yes -->
   <span class="tag">Thực hành</span>
   <h1>Ghi chú thực hành</h1>
   <p class="lead">Mô tả ngắn.</p>
   ```
3. Thêm các file chương `ch01-....html` như trên.

**Thêm ảnh:** bỏ file vào `assets/img/`, dùng `<img src="assets/img/ten.png" alt="mô tả" style="max-width:100%">`.

**Mẫu có sẵn để copy:** hộp ví dụ `<div class="box ex">`, bẫy thi `<div class="box trap">`, hộp thông tin `<div class="box">`, bảng bọc trong `<div class="tw"><table>...`, phần đi sâu `<h3 class="deeph">`, nhãn `<span class="v">đã đối chiếu Learn</span>` và `<span class="u">kiến thức nền</span>`, câu hỏi `<details class="q">` (xem `90-on-tap/a2-luyen-tap.html`).

## Build lại
Sau mỗi lần sửa `content/`, bấm đúp `build.bat` (hoặc `python build.py`). Lỗi trùng `id` sẽ được báo ngay.

## Lưu ý
- Nội dung là bản nháp do AI soạn từ study guide AB-100 và Microsoft Learn (11/2026). Tên sản phẩm, giới hạn và trạng thái preview/GA đổi nhanh; hãy đối chiếu Microsoft Learn trước khi thi.
- Nếu thêm tài liệu của khách hàng, xác nhận hợp đồng của họ cho phép trước khi đưa vào.

## Thành phần học tập (LMS)
- `src/glossary.json`: bảng thuật ngữ (khóa, `t` tên, `d` định nghĩa, `u` link Learn đã kiểm chứng, `m` chuỗi tự gắn gạch chấm trong bài). Build dừng nếu thiếu khóa.
- `src/meta.json`: theo id chương: thời lượng, mục tiêu, thuật ngữ nên biết trước, một câu, hiểu nhầm hay gặp, câu tự kiểm tra, sơ đồ (`fig`).
- `src/figs/*.html`: sơ đồ SVG dùng các lớp màu có sẵn.
- Tiến độ, kết quả tự kiểm tra và chế độ Người mới/Ôn thi lưu trong localStorage (`ab100.v1`) của từng trình duyệt.
- `.claude/` (agent, skill) chỉ dành cho thư mục này, không đưa lên repo public.
