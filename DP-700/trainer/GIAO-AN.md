# Giáo án DP-700: 5 buổi 120 phút và 1 buổi clinic

Bản nháp cho người dẫn lớp, tự rà soát trước khi dạy. Không phải tư vấn bảo mật hay tuân thủ. Nhóm 4 đến 12 người, hybrid. Bài lab chi tiết nằm ở `DP-700/content/90-on-tap/a5-thuc-hanh.html` (L1 đến L12); nội dung chương ở `DP-700/content/`; thiết kế ở `DP-700/CURRICULUM.md`.

## 0. Quy tắc chung cho mọi buổi

**Khung 120 phút**

| Phút | Hoạt động |
|---|---|
| 0-10 | Khởi động: một câu tình huống cho cả nhóm đoán; nhắc lại buổi trước (retrieval) |
| 10-35 | Mini-lecture có sơ đồ, tối đa 3 khái niệm mới, mỗi khái niệm một ví dụ |
| 35-45 | Demo trực tiếp trong Fabric (người dẫn làm, nói to lý do chọn) |
| 45-90 | Lab theo cặp, có checklist; mốc "stuck thì hỏi sau 5 phút" |
| 90-110 | Thảo luận tình huống kiểu đề thi: nhóm chọn, bảo vệ lý do, đối chiếu |
| 110-120 | Exit ticket: 3 câu tự kiểm tra và một điều còn mơ hồ |

**Trước mọi buổi (người dẫn)**
- Chạy thử toàn bộ lab của buổi trên đúng tenant lab. Các lab hiện chưa được chạy thử trên Fabric thật; mọi lệch giữa tài liệu và giao diện thật phải ghi lại và sửa tài liệu.
- Số liệu, giới hạn, trạng thái preview/GA nêu trong buổi phải được đối chiếu Learn hoặc gắn "kiến thức nền". Nhờ `dp700-data-engineer` xác minh trước khi giảng. Study guide DP-700 chưa được đối chiếu (CURRICULUM ghi ngày đối chiếu còn trống).
- Capacity: trial hoặc capacity lab; kiểm tra còn hạn và còn đủ chỗ cho cả nhóm vào giờ học. Mỗi cặp một workspace lab đặt tên `lab-dp700-<cặp>-<tuần>`.
- Quyền: học viên dùng tài khoản lab được cấp theo IS 02 Access Control Policy. Không thu mật khẩu hay token; không ai dán bí mật vào chat. Danh sách policy: https://app.notion.com/p/325b1344ecea8040a8e1d7e8ef2bd7df
- Dịch vụ chưa từng dùng (ví dụ kết nối email cho cảnh báo ở tuần 5): đi qua form New Third-Party trước khi dùng (IS 14, IS 26): https://app.notion.com/p/330b1344ecea80449a5fea69949a3251. Không nói dịch vụ nào đã hay chưa được duyệt.
- Dữ liệu: chỉ dữ liệu tự sinh. Nếu học viên muốn mang tình huống thật, yêu cầu ẩn danh hóa và nhắc một lần: xác nhận hợp đồng khách hàng cho phép dùng AI.
- Code và repo lab thuộc IS 19 Secure Development Policy; deploy giữa môi trường thuộc IS 13 Change Management Policy. Không diễn giải nội dung policy.

**Sau mọi buổi**
- Dọn: tắt schedule, dừng Eventstream, xóa workspace lab, tạm dừng capacity trả phí. Dành 5 phút cuối của lab cho việc này (người dẫn kiểm tra danh sách workspace).
- Exit ticket và kết quả bài tập chỉ để học viên tự cải thiện, không dùng cho đánh giá nhân sự, thưởng phạt hay quyết định về một người. Phản hồi dựa trên hành vi quan sát được ("bạn chọn pipeline vì...").

**Phân hóa (áp dụng mọi buổi)**
- Bản đệm (người mới Spark/KQL): đưa sẵn notebook có khung code, học viên chỉ điền chỗ trống; ghép cặp với người có kinh nghiệm.
- Bản nhanh (đã biết Spark/KQL): bỏ phần code mẫu, tự viết từ mô tả; làm việc mở rộng ghi trong lab.
- Người xong sớm: việc mở rộng của lab, hoặc viết một câu thảo luận kiểu đề thi cho nhóm khác.

---

## Buổi 1 (tuần 1): Tổng quan, Workspace và OneLake, vòng đời ALM

**Phạm vi:** ch00, ch01, ch02. **Lab:** L1 (chính), L2 (phần Git, deploy làm theo demo nếu hết giờ).

**Mục tiêu (Bloom)**
- Mô tả được các thành phần trên bản đồ Fabric và vai trò của OneLake.
- Phân biệt được shortcut, mirroring và copy; chọn được cho tình huống cụ thể.
- Cấu hình được workspace và tạo được shortcut giữa hai lakehouse.
- Giải thích được vai trò của Git integration và deployment pipeline.

**Chuẩn bị**
- Capacity trial hoặc lab đủ cho mọi cặp; hai workspace lab mỗi cặp (Dev, Test) nếu làm L2.
- Một repo Git lab riêng tư cho mỗi cặp hoặc cho cả nhóm (không dùng repo public của dự án). Tài khoản có quyền kết nối.
- Sơ đồ: `fabric-map` (tổng quan), `alm-pipeline` (ch02). Notebook sinh dữ liệu mẫu của L1.
- Cổng kiểm tra: tất cả học viên đăng nhập được Fabric trước buổi (gửi hướng dẫn trước 2 ngày).

**Khởi động (0-10)**
- Tình huống: "Dữ liệu bán hàng nằm trong một storage account ngoài Fabric. Bạn muốn analyst dùng ngay mà không copy. Bạn nghĩ có cách nào?" Thu 3 đáp án, chưa chốt; quay lại sau lab.

**Mini-lecture (10-35):** 3 khái niệm: (1) OneLake là một nơi lưu logic chung cho cả tenant; (2) shortcut so với mirroring so với copy; (3) Git theo dõi code/định nghĩa item, không theo dõi dữ liệu. Ví dụ cho từng khái niệm bằng sơ đồ.

**Kịch bản demo (35-45):** người dẫn làm trực tiếp.
1. Tạo workspace, mở Workspace settings, chỉ ra 3 mục đáng chú ý (nói to vì sao). Câu dẫn: "Nếu bật nhầm một cài đặt ở cấp workspace, ai bị ảnh hưởng?"
2. Tạo lakehouse, chạy đoạn sinh dữ liệu L1, tạo shortcut sang lakehouse thứ hai. Câu dẫn: "Dữ liệu đang nằm ở đâu? Nếu tôi xóa shortcut thì sao?" Đáp án mong đợi: dữ liệu ở nguồn, xóa shortcut không xóa nguồn (kiến thức nền; kiểm chứng ngay trong demo).
3. Mở trang Git integration, chỉ cách kết nối (không gõ token trước màn hình chiếu).

**Lab (45-90):** L1 theo cặp, rồi L2 nếu còn thời gian. Checklist: (a) có hai lakehouse; (b) bảng shortcut hiện ở lakehouse thứ hai; (c) đếm hàng khớp sau khi thêm dòng ở nguồn; (d) trả lời câu "nguồn là ADLS Gen2 thì khác gì". Mốc 5 phút: stuck thì gọi người dẫn hoặc hỏi cặp bên cạnh.

**Thảo luận kiểu đề thi (90-110)**
1. Dữ liệu ở ADLS Gen2 bên ngoài, 2 TB, thay đổi hằng ngày, analyst cần đọc trong Fabric. Shortcut hay copy? Vì sao không chọn phương án còn lại? Gợi ý đối chiếu: độ trễ, chi phí, kiểm soát, ai sở hữu nguồn.
2. Nguồn là cơ sở dữ liệu vận hành, cần bản sao gần thời gian thực, không muốn tự xây ETL. Mirroring có hợp lý không, điều kiện gì phải kiểm tra? (nguồn có hỗ trợ không: kiến thức nền, phải đối chiếu danh sách hỗ trợ hiện hành.)
3. Đội muốn sửa notebook trực tiếp trong workspace Test cho nhanh. Vì sao đề thi sẽ coi đó là sai? Cách làm đúng là gì?

**Lỗi học viên hay mắc**
- Coi shortcut là bản sao dữ liệu.
- Nghĩ Git lưu cả dữ liệu trong lakehouse.
- Nhầm workspace role với quyền ở item.
- Bấm đồng bộ Git mà không đọc hướng (workspace sang repo hay ngược lại).

**Kế hoạch B**
- Capacity không khả dụng: người dẫn demo trên một workspace đã dựng sẵn qua màn hình chia sẻ; học viên làm "lab giấy" (điền bảng chọn shortcut/mirroring/copy cho 4 tình huống). Chuẩn bị ảnh chụp từng bước L1.
- Không kết nối được Git: bỏ L2 phần Git, dùng ảnh chụp và video ghi sẵn; giữ phần thảo luận.
- Notebook lỗi: có notebook đã chạy sẵn (xuất ra file) để học viên xem kết quả.

**Exit ticket (110-120)**
1. Một câu: shortcut khác copy ở điểm nào?
2. Chọn: để theo dõi thay đổi code của notebook, ta dùng gì (Git, deployment pipeline, cả hai)? Vì sao?
3. Viết một tình huống mà shortcut KHÔNG phù hợp.
4. Điều còn mơ hồ nhất hôm nay?

**Tự học tuần 1 (6 đến 8 giờ):** đọc ch00, ch01, ch02; làm lại L1, L2; làm câu luyện tập của chương 1 và 2.

---

## Buổi 2 (tuần 2): Bảo mật, governance và orchestration

**Phạm vi:** ch03, ch04. **Lab:** L3 hoặc L4 làm trong lớp (khuyến nghị L4 trong lớp, L3 làm theo demo và tự học nếu thiếu tài khoản lab thứ hai).

**Mục tiêu (Bloom)**
- Phân biệt được quyền cấp workspace, item, và cấp dữ liệu (RLS, CLS, OLS, masking).
- Cấu hình được quyền tối thiểu cho một tình huống cho trước.
- Chọn được pipeline, Dataflow Gen2 hay notebook cho một tình huống.
- Xây được pipeline có tham số và dynamic expression.

**Chuẩn bị**
- Một tài khoản lab thứ hai cho mỗi cặp để thử quyền (cấp trước theo IS 02). Nếu không đủ, người dẫn dùng một tài khoản thử duy nhất cho demo.
- Sơ đồ: `security-layers`, `orchestration`.
- Warehouse mẫu cho L3 và notebook `nb_log_run` mẫu cho L4.

**Khởi động (0-10):** nhắc lại buổi 1 bằng 2 câu hỏi nhanh (shortcut so với copy). Tình huống: "Một analyst thấy được cả cột lương. Bạn có mấy chỗ để chặn? Chặn ở đâu là hợp lý?"

**Mini-lecture (10-35):** 3 khái niệm: (1) các lớp bảo mật từ workspace tới dòng/cột; (2) RLS khác masking (lọc dòng so với che giá trị); (3) pipeline điều phối, notebook xử lý, Dataflow cho người ít code, kèm tham số.

**Kịch bản demo (35-45)**
1. Mở Warehouse, tạo bảng nhỏ có cột email với mask, chạy một SELECT bằng tài khoản chủ, rồi bằng tài khoản thử. Câu dẫn: "Cột nào bị che, cột nào không, vì sao?"
2. Tạo pipeline có tham số, gọi notebook, truyền `@pipeline().parameters.p_run_date`. Câu dẫn: "Nếu tôi gõ tên tham số sai chữ hoa, điều gì xảy ra?"
3. Chạy hai lần với hai giá trị, mở bảng log.

**Lab (45-90):** L4 theo cặp. Checklist: (a) parameter cell đã đánh dấu; (b) bảng `run_log` có hai dòng với giá trị khác nhau; (c) đặt lịch rồi tắt lịch; (d) trả lời câu chọn công cụ. Phần dành cho người xong sớm: L3 hoặc trigger theo sự kiện.

**Thảo luận kiểu đề thi (90-110)**
1. Analyst chỉ được thấy khách hàng của vùng mình trong một Warehouse chung. RLS, tạo nhiều Warehouse, hay cấp quyền theo workspace? Vì sao không chọn hai phương án còn lại?
2. Chỉ cần che 4 số cuối của số điện thoại khi hiển thị; có cần RLS không? Masking có thay thế được phân quyền không?
3. Một luồng ETL cần chạy khi file mới đến, có phụ thuộc giữa 3 bước. Pipeline, notebook hay Dataflow Gen2 là lớp điều phối? Vì sao các công cụ kia là lớp thực thi?

**Lỗi học viên hay mắc**
- Cho rằng vai trò Admin hoặc Member vẫn bị RLS lọc (cần kiểm tra bằng tài khoản quyền thấp; hành vi chính xác là kiến thức nền, phải đối chiếu).
- Dùng masking như biện pháp bảo mật duy nhất.
- Quên đánh dấu parameter cell, nên notebook không nhận tham số.
- Quên tắt schedule sau lab.

**Kế hoạch B**
- Không có tài khoản thứ hai: người dẫn demo RLS bằng ảnh chụp và video ghi sẵn; học viên viết câu T-SQL chính sách trên giấy và so với đáp án.
- Pipeline không chạy: dùng notebook đã chạy kèm ảnh Monitoring hub.
- Mất mạng hoặc Fabric sập: chuyển sang thảo luận ba tình huống trên bảng, thêm bài "vẽ ma trận quyền" (vai trò, item, dữ liệu).

**Exit ticket**
1. RLS lọc gì, masking che gì?
2. Kể hai nơi có thể truyền tham số vào notebook từ pipeline.
3. Một ví dụ tình huống chỉ cần masking, không cần RLS.
4. Điều còn mơ hồ?

**Tự học tuần 2:** đọc ch03, ch04; làm L3 (nếu chưa), tự viết thêm một chính sách RLS khác; luyện tập chương 3, 4 và bộ domain 1.

---

## Buổi 3 (tuần 3): Loading pattern và chọn công cụ batch

**Phạm vi:** ch05, ch06. **Lab:** L5 (chính), L6 (làm trong buổi nếu thời gian, hoặc giao tự học).

**Mục tiêu (Bloom)**
- Thiết kế được incremental load bằng watermark; nêu được hạn chế (xóa, dữ liệu đến muộn).
- Cài đặt được MERGE idempotent vào Delta.
- Chọn được Lakehouse hay Warehouse, Dataflow hay pipeline hay notebook theo ràng buộc.
- So sánh được hai công cụ bằng số đo.

**Chuẩn bị**
- Sơ đồ: `incremental-load`, `storage-decision`.
- Notebook mẫu sinh `src_orders` (L5) và `orders_big` (L6); giảm số dòng nếu capacity yếu.
- Bảng trống cho học viên điền kết quả so sánh L6.

**Khởi động (0-10):** "Bảng nguồn 100 triệu dòng, mỗi ngày đổi 0,1%. Bạn chạy lại toàn bộ mỗi đêm hay làm cách khác? Vì sao?"

**Mini-lecture (10-35):** 3 khái niệm: (1) full so với incremental, watermark; (2) idempotent và MERGE; (3) cây quyết định Lakehouse, Warehouse, Eventhouse. Một ví dụ bẫy cho mỗi khái niệm (watermark ghi sớm, xóa ở nguồn, nhầm engine).

**Kịch bản demo (35-45)**
1. Chạy đoạn incremental trên 1000 dòng: 1000 dòng, rồi 0 dòng. Câu dẫn: "Vì sao lần hai là 0?"
2. Sửa 50 dòng, thêm 20, chạy: 70 dòng. Câu dẫn: "Nếu tôi xóa một dòng ở nguồn, điều gì xảy ra ở đích?"
3. Đặt cạnh nhau hai cách ghi (append và MERGE) rồi chạy lại cả hai để cho thấy trùng.

**Lab (45-90):** L5 theo cặp. Checklist: (a) lần 1 xử lý 1000 dòng; (b) lần 2 xử lý 0; (c) sau thay đổi xử lý 70; (d) không có id trùng ở đích; (e) ghi cách xử lý xóa ở nguồn. Nếu còn thời gian, bắt đầu L6 (cách A notebook); phần còn lại là tự học.

**Thảo luận kiểu đề thi (90-110)**
1. 50 triệu dòng mỗi đêm, đội chỉ biết SQL. Dataflow Gen2, notebook hay T-SQL trong Warehouse? Vì sao không chọn hai cái còn lại? (nhóm phải nêu ràng buộc dùng để loại).
2. Nguồn không có cột ngày sửa đổi tin cậy. Watermark có dùng được không? Phương án thay thế?
3. Cần giao dịch nhiều bảng và T-SQL đầy đủ, nhưng dữ liệu nguồn là file Parquet lớn. Chọn Lakehouse hay Warehouse, hay kết hợp?

**Lỗi học viên hay mắc**
- Dùng giờ hiện tại làm watermark thay vì giá trị lớn nhất của lô.
- Ghi watermark trước khi MERGE xong.
- Dùng append rồi ngạc nhiên vì bản ghi trùng.
- So sánh công cụ chỉ bằng một lần đo (bỏ qua thời gian khởi động Spark).

**Kế hoạch B**
- Capacity chậm: giảm số dòng còn 100 nghìn; hoặc để người dẫn chạy L6 và chia sẻ số đo, học viên phân tích.
- Notebook lỗi cú pháp ở môi trường: có file notebook đã chạy xuất sẵn và bảng kết quả chụp màn hình.
- Không dùng được Dataflow Gen2: bỏ cách B, thay bằng so sánh notebook với T-SQL.

**Exit ticket**
1. Vì sao ghi watermark sau cùng?
2. Hai thứ watermark không xử lý được.
3. Chọn Lakehouse hay Warehouse cho: file Parquet lớn, cần Spark.
4. Điều còn mơ hồ?

**Tự học tuần 3:** đọc ch05, ch06; làm L6; điền bảng so sánh; luyện tập chương 5, 6.

---

## Buổi 4 (tuần 4): Transform và streaming

**Phạm vi:** ch07, ch08. **Lab:** L7 và L8 (mỗi lab khoảng 30 phút trong lớp; phần còn lại tự học).

**Mục tiêu (Bloom)**
- Làm sạch, khử trùng và xử lý dòng đến muộn sao cho idempotent.
- Phân biệt Eventstream, Eventhouse/KQL và Spark Structured Streaming; chọn theo ràng buộc.
- Viết được truy vấn tumbling window bằng KQL.

**Chuẩn bị**
- Sơ đồ: `medallion`, `streaming-arch`.
- Dữ liệu bẩn L7 (sẵn trong lab); Eventhouse và Eventstream đã dựng sẵn khung nếu thời gian chặt; nguồn sự kiện mẫu của Eventstream (kiểm tra có trong môi trường không).
- Nhắc: Eventstream chạy liên tục sẽ tiêu thụ capacity; lập danh sách kiểm tra dừng.

**Khởi động (0-10):** nhắc lại buổi 3. Tình huống: "Hai dòng cùng khóa, cùng giờ, số tiền khác nhau. Giữ dòng nào? Dựa trên gì?"

**Mini-lecture (10-35):** 3 khái niệm: (1) medallion và nơi đặt dedup, ép kiểu; (2) dòng đến muộn, event time so với ingestion time; (3) cửa sổ thời gian (tumbling, hopping, sliding, session) và engine nào làm tốt việc gì.

**Kịch bản demo (35-45)**
1. Chạy cast sai kiểu, cho thấy `abc` thành null âm thầm. Câu dẫn: "Lỗi nằm ở đâu và vì sao không có thông báo?"
2. Dedup bằng window `row_number`, giải thích cột sắp xếp thứ hai.
3. Mở Eventstream đang chảy vào Eventhouse, chạy `summarize count() by bin(ingestion_time(), 1m)`. Câu dẫn: "Nếu sự kiện đến muộn 5 phút, cột thời gian nào tin được?"

**Lab (45-90):** L7 (khoảng 30 phút), L8 (khoảng 30 phút), 15 phút còn lại để dọn (dừng Eventstream trước tiên). Checklist L7: silver không trùng, quarantine có 2 dòng, chạy hai lần cho cùng kết quả. Checklist L8: bảng có dữ liệu, truy vấn bin cho ra các cửa sổ, Eventstream đã dừng cuối buổi.

**Thảo luận kiểu đề thi (90-110)**
1. Cảm biến gửi 10 nghìn sự kiện mỗi giây, cần cảnh báo dưới vài giây và truy vấn lịch sử gần. Eventhouse hay Lakehouse với Spark Structured Streaming? Vì sao không phương án còn lại? (nêu độ trễ, ngôn ngữ, nơi dữ liệu nằm).
2. Cần tính doanh thu theo cửa sổ trượt 5 phút mỗi phút. Tumbling hay hopping hay sliding? Vì sao chọn?
3. Một đêm nạp lại lô cũ làm số liệu doanh thu tăng gấp đôi. Nguyên nhân nào trong thiết kế transform? (không idempotent) Cách sửa?

**Lỗi học viên hay mắc**
- Dedup không có thứ tự rõ nên kết quả không ổn định.
- Cast kiểu lỗi thành null mà không cách ly.
- Nhầm ingestion time với event time.
- Để Eventstream chạy sau buổi học.

**Kế hoạch B**
- Không có nguồn mẫu hoặc Eventstream lỗi: người dẫn dùng dữ liệu tạo sẵn trong bảng KQL bằng `.set-or-replace` với `range` (xem L12) để học viên vẫn chạy được truy vấn window.
- Spark session không khởi động được: dùng notebook đã chạy sẵn, học viên đọc kết quả và viết câu giải thích.
- Eventhouse không có quyền: chỉ demo, thảo luận bằng ảnh chụp.

**Exit ticket**
1. Vì sao `dropDuplicates` không đủ để giữ bản ghi mới nhất?
2. `ingestion_time()` khác thời điểm sự kiện thật thế nào?
3. Một tình huống nên chọn Eventhouse, một tình huống nên chọn Spark.
4. Điều còn mơ hồ?

**Tự học tuần 4:** đọc ch07, ch08; làm L7, L8 trọn vẹn; luyện tập chương 7, 8 và bộ domain 2.

---

## Buổi 5 (tuần 5): Giám sát, xử lý sự cố, tối ưu

**Phạm vi:** ch09 đến ch12 (nội dung nhiều nhất; chia 2 nhịp). **Lab:** L10 và L11 trong lớp; L9 và L12 làm theo demo, giao tự học.

**Mục tiêu (Bloom)**
- Theo dõi và cảnh báo được ingest, transform, refresh.
- Chẩn đoán được lỗi từ log và thông báo lỗi; viết nhật ký sự cố.
- Đo và tối ưu bảng lakehouse (OPTIMIZE, VACUUM); nhận ra truy vấn kém hiệu quả.

**Chuẩn bị**
- Sơ đồ: `monitoring`, `optimize-flow`.
- Bộ lỗi L10 (code sẵn trong lab), bảng `t_small` sinh trước nếu thời gian ngắn (200 lần ghi mất vài phút).
- Một pipeline cố ý lỗi của L9 để demo Monitoring hub. Người nhận cảnh báo là tài khoản lab.
- Kiểm tra dịch vụ gửi thông báo có được phép dùng không (theo quy trình dịch vụ mới nếu chưa từng dùng).

**Khởi động (0-10):** nhắc lại buổi 4. Tình huống: "Pipeline báo thành công nhưng báo cáo hôm nay trống. Bạn kiểm tra gì đầu tiên?"

**Mini-lecture (10-35):** 3 khái niệm: (1) giám sát so với cảnh báo, và vì sao "chạy xong" khác "dữ liệu đúng"; (2) cách đọc lỗi: tìm tầng gây lỗi trước, sửa sau; (3) tối ưu theo vòng đo, chẩn đoán, sửa, đo lại (small files, OPTIMIZE, V-Order, VACUUM; chú ý time travel).

**Kịch bản demo (35-45)**
1. Mở Monitoring hub, vào một lần chạy lỗi, đọc thông báo từ activity. Câu dẫn: "Dòng nào là nguyên nhân gốc, dòng nào là hệ quả?"
2. Chạy `DESCRIBE DETAIL` trước và sau `OPTIMIZE` trên `t_small`. Câu dẫn: "Con số nào cho biết nó có tác dụng?"
3. Nhấn mạnh: không đặt VACUUM về thời gian giữ 0.

**Lab (45-90):** nhịp 1 (45-65) L10: tìm 3 lỗi đầu; nhịp 2 (65-90) L11: đo trước, OPTIMIZE, đo sau. Checklist L10: bảng ghi thông báo, tầng, nguyên nhân, cách sửa cho mỗi lỗi. Checklist L11: số file trước/sau, thời gian trước/sau, đếm hàng không đổi. Người xong sớm: L12 hoặc L9.

**Thảo luận kiểu đề thi (90-110)**
1. Một Notebook báo lỗi schema mismatch khi append. Cho phép đổi schema tự động hay sửa nguồn? Vì sao đáp án thứ nhất có thể nguy hiểm?
2. Truy vấn Warehouse chậm sau khi bảng tăng gấp 10. Thống kê, cache, hay viết lại truy vấn? Làm thế nào để biết nên thử cái nào trước?
3. Bảng có 20 nghìn file nhỏ do nhiều lần ghi nhỏ. Partition thêm cho chắc hay OPTIMIZE? Vì sao partition mịn có thể làm xấu hơn?

**Lỗi học viên hay mắc**
- Tối ưu khi chưa đo.
- Cho rằng VACUUM tăng tốc truy vấn.
- Sửa lỗi bằng cách bỏ kiểm tra thay vì tìm nguyên nhân.
- Nhầm cảnh báo "pipeline lỗi" với "dữ liệu sai".

**Kế hoạch B**
- Spark session chậm: giảm vòng lặp còn 50; hoặc người dẫn chạy sẵn `t_small`, học viên tự đo.
- Không gửi được thông báo: bỏ phần email, chỉ ghi log vào bảng ở nhánh lỗi.
- Hết giờ: L9 và L12 chuyển thành tự học có hướng dẫn trong tài liệu; ảnh chụp kết quả mẫu đã chuẩn bị.

**Exit ticket**
1. Ba cột/số bạn đo trước khi tối ưu một bảng.
2. VACUUM làm gì, và rủi ro khi giữ quá ngắn?
3. Cho một lỗi bạn từng thấy: tầng nào, đọc dòng nào đầu tiên?
4. Điều còn mơ hồ?

**Tự học tuần 5:** đọc ch09 đến ch12; làm L9, L12; viết nhật ký 3 sự cố (thông báo, tầng, nguyên nhân, cách sửa); luyện tập chương 9 đến 12 và bộ domain 3.

---

## Buổi 6 (tuần 6): Clinic ôn tập (90 đến 120 phút, hỏi đáp)

**Mục tiêu:** vá chủ đề yếu, luyện chiến thuật đọc đề tình huống. Không giảng bài mới.

**Chuẩn bị**
- Trước 2 ngày: mỗi học viên gửi danh sách 3 chủ đề yếu (từ Practice Assessment chính thức, luyện tập tự soạn, exit ticket). Người dẫn nhóm theo chủ đề, ưu tiên chủ đề nhiều người gặp.
- Bảng tổng hợp và 5 bảng quyết định (Lakehouse/Warehouse/Eventhouse; Dataflow/pipeline/notebook; shortcut/mirroring/copy; Eventstream/Spark/KQL; Direct Lake/Import/DirectQuery).
- Không dùng đề thi thật hay dump; chỉ câu tự soạn và Practice Assessment chính thức.

**Lịch gợi ý**

| Phút | Hoạt động |
|---|---|
| 0-10 | Mỗi người nói một chủ đề yếu; người dẫn xếp thành 3 nhóm chủ đề |
| 10-40 | Nhóm nhỏ: mỗi nhóm giải thích chủ đề cho nhóm khác bằng bảng quyết định, không đọc lại slide |
| 40-70 | Luyện tình huống: mỗi nhóm viết một câu kiểu đề thi (đề bài, 4 phương án, lý do loại từng phương án), đổi nhóm giải |
| 70-90 | Kỹ thuật làm đề: gạch ràng buộc trong đề (chi phí, độ trễ, kỹ năng đội, bảo mật), loại phương án vi phạm ràng buộc, kiểm tra từ khóa bẫy |
| 90-110 | Hỏi đáp mở; người dẫn trả lời, câu chưa chắc thì ghi lại để xác minh với data-engineer |
| 110-120 | Mỗi người viết kế hoạch vá 1 tuần (3 chủ đề, việc cụ thể, thời lượng); exit ticket |

**Câu thảo luận mẫu**
1. Hai phương án đúng về kỹ thuật, một rẻ hơn, một nhanh hơn; đề chỉ nói "giảm chi phí vận hành". Chọn gì và vì sao?
2. Vì sao đề hay hỏi "ít nỗ lực quản trị nhất"? Từ khóa đó loại những phương án nào?

**Lỗi học viên hay mắc**
- Chọn phương án mình quen thay vì phương án khớp ràng buộc.
- Bỏ qua từ phủ định hoặc từ giới hạn trong đề.
- Học thuộc tên tính năng mà không nhớ khi nào KHÔNG dùng.

**Kế hoạch B:** nếu ít người gửi chủ đề yếu, người dẫn dùng 5 bảng quyết định làm trục, mỗi bảng 15 phút. Nếu mất kết nối, chạy bản giấy (bảng quyết định in sẵn).

**Exit ticket:** kế hoạch vá 1 tuần và một câu hỏi bạn muốn người dẫn xác minh. Nhắc: Practice Assessment chính thức, kết quả chỉ để bạn tự cải thiện.

---

## Phụ lục: danh sách kiểm tra cho người dẫn

- Đã chạy thử lab trên tenant lab, ghi lệch giữa tài liệu và giao diện.
- Capacity còn hạn; có lịch dừng capacity cuối buổi.
- Tài khoản lab phát đủ; không ai cần chia sẻ mật khẩu.
- Dữ liệu chỉ tự sinh; không có dữ liệu khách hàng trong notebook.
- Ảnh chụp và notebook đã chạy sẵn cho kế hoạch B.
- Sơ đồ của buổi đã build và mở được.
- Số liệu preview/GA nêu trong buổi đã đối chiếu hoặc gắn "kiến thức nền".
- Sau buổi: workspace lab đã xóa, schedule đã tắt, Eventstream đã dừng.
- Nếu lộ bí mật hoặc nghi ngờ sự cố: dừng và báo security@sbi-group.com ngay.
