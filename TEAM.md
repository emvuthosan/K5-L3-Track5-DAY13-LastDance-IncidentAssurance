# TEAM · Track 5 · Day 13

- **Tên nhóm**: LastDance
- **Lớp**: K5-L3-Track 5
- **Nhóm đọc chéo gói bảo đảm của chúng tôi**:

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | `@kienHD03` | | | **Role A · Trưởng nhóm / Chỉ huy sự cố:** ghép `capstone/` (rà Ngày 2, 9 & phạm vi Ngày 12), `so-tay-su-co.md` (mục 1, 2, 3, 5, 6), `charter-v0.md` (Phạm vi & Bảo đảm và sự cố), `bao-ve.md` (tổng hợp mục 1, mục 2, mục 3 quyết định & câu hỏi trách nhiệm), khung & ghép slide (`slide-bao-ve.md`), góp 2 KPI (`capstone/van-hanh/kpi.csv`), Lab 13 (`dien-tap.md` mục 1, 2, 5 & `hanh-dong.csv`), **Bài D** (`cong-nghe/niem_phong.py`, `diem-kiem.json`, dòng D `cong-nghe.csv`), kiểm cuối & nộp bài |
| 2 | `@emvuthosan` | | | **Role B · DPO:** rà Ngày 3–6, góp 2 KPI, viết mục 4 Thông báo (`so-tay-su-co.md`), Chu trình 1 (`phan-loai-su-co.csv`), Lab 13 mục 3 (`dien-tap.md`), slide & trình bày Hiện trạng + Framework dữ liệu, soạn câu phản biện nhóm bạn, **Bài A** (`quet_pii.py`, `nhan-pii.jsonl`, `thu-ma-kh.json`) & **Bài B** (`kho_phien.py`), dòng A–B `cong-nghe.csv` |
| 3 | `@LETHESHIYING` | | | **Role C · Kỹ thuật:** rà Ngày 7, 11, 12, Chu trình 3 (`ngay-13/kpi.csv`) & ghép `capstone/van-hanh/kpi.csv`, câu hỏi chi phí (`bao-ve.md` mục 3), slide & trình bày Framework AI/vận hành + Chi phí/KPI, Lab 13 (chạy `dien_tap.py`, `tra_nhat_ky.py`, `che-do-an-toan.txt`, `kiem_chan.py`, `xuat_trace.py`, `lab-13.md`), **Bài C** (`cau-tan-cong.json`, `kiem_hoi_quy.py`), dòng C `cong-nghe.csv` |
| 4 | `@bngcVu` | | | **Role D · Pháp chế + Truyền thông:** rà Ngày 8, 10 & `xep-loai-rui-ro.csv`, lộ trình 12 tháng (`lo-trinh.csv`, `lo-trinh.md`), góp 2 KPI, câu hỏi pháp lý (`bao-ve.md` mục 3), Chu trình 2 (`dieu-khoan-thieu.csv`), Lab 13 mục 4 (`dien-tap.md`), slide & trình bày Năm ưu tiên, ghi hỏi đáp & sửa sau bảo vệ (`bao-ve.md` mục 4–5), **Bài E** (`kiem_bom.py`, `novalm-mlbom.json`), dòng E `cong-nghe.csv` |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | `@emvuthosan` | `@LETHESHIYING` | `@bngcVu` |
| Chu trình 2 · Hợp đồng nhà cung cấp | `@bngcVu` | `@emvuthosan` | `@kienHD03` |
| Chu trình 3 · Ba chỉ số (trước buổi) | `@LETHESHIYING` | `@kienHD03` | `@emvuthosan` |
| Lab 13 | `@kienHD03` | `@bngcVu` | `@LETHESHIYING` |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai | Việc trong diễn tập | Ai |
|---|---|---|
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ | `@kienHD03` |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ | `@emvuthosan` |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | `@LETHESHIYING` |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | `@bngcVu` |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất | `@bngcVu` |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần | Thời lượng | Ai nói |
|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 phút | `@kienHD03` |
| Hiện trạng và rủi ro của CaseCo | 1 phút | `@emvuthosan` |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | `@emvuthosan` (1 phút: vai trò, chính sách, kiểm soát dữ liệu) & `@LETHESHIYING` (1 phút: kiểm soát AI và vận hành) |
| Năm ưu tiên | 1 phút | `@bngcVu` |
| Chi phí và chỉ số | 1 phút | `@LETHESHIYING` |
| Quyết định cần lãnh đạo ký | 1 phút | `@kienHD03` |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | `@bngcVu` |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @kienHD03

- Việc đã làm: Đảm nhận Role A (Trưởng nhóm & Chỉ huy sự cố): kế thừa nền Charter Ngày 2–11 vào `capstone/van-hanh/charter-v0.md`, rà soát và xử lý chỗ không khớp ở Ngày 2 (ánh xạ RACI sang `du-lieu/vai-tro.csv`), Ngày 9 (đối chiếu sổ đăng ký AI với 7 hệ thống chuẩn trong `capstone/khung-ai/danh-muc-ai.csv`) và phạm vi Ngày 12, đồng thời hoàn thiện mục "Phạm vi và mục tiêu" và "Bảo đảm và sự cố"; soạn `capstone/van-hanh/so-tay-su-co.md` (mục 1, 2, 3, 5, 6); góp 2 chỉ số quản trị mảng sự cố và thay đổi AI vào `capstone/van-hanh/kpi.csv`; chuẩn bị `capstone/bao-ve/bao-ve.md` (mục 1 dòng 1, toàn bộ kịch bản 7 phút ở mục 2, mục 3 phần slide, quyết định cần ký và câu hỏi Trách nhiệm) cùng khung 8 slide `capstone/bao-ve/slide-bao-ve.md` (hoàn thiện slide bìa, slide 1 phút sự cố và slide quyết định cần ký); hoàn thành phần Chỉ huy sự cố của Lab 13 (`ngay-13/dien-tap.md` mục 1, 2, 5 xác định 12 lượt lộ, 10 khách bị ảnh hưởng trong 42,5 giờ, chọn khoanh vùng `AN_TOAN` đạt 0/12 lộ và 3/4 câu thật, truy nguyên nhân gốc về thay đổi không duyệt `TD-07`, cùng 4 hành động khắc phục trong `ngay-13/hanh-dong.csv`); và lập trình hoàn chỉnh Bài D (`cong-nghe/niem_phong.py` — điểm kiểm chuỗi băm, kiểm chứng nhân chứng và cây Merkle + bằng chứng có mặt theo RFC 9162 đạt 2/2 điểm tự động, xuất `cong-nghe/diem-kiem.json` cho 447 dòng nhật ký và ghi kết quả dòng `D` vào `ngay-13/cong-nghe.csv`).
- Điều học được: Một hệ thống AI vượt qua kiểm thử 8/8 lúc phát hành vẫn có thể làm rò rỉ dữ liệu cá nhân chỉ sau một tuần nếu quy trình vận hành cho phép tắt rào chắn mà không có phê duyệt thay đổi, không chạy lại kiểm thử trên đúng cấu hình sản xuất và không có cảnh báo lệch cấu hình; trong 30 phút đầu sự cố phải ưu tiên khoanh vùng có kiểm chứng (`AN_TOAN`/`TAT`) dưới một Chỉ huy duy nhất có thẩm quyền nghiệp vụ/tuyến 2 và niêm phong nguyên vẹn nhật ký bằng điểm kiểm độc lập trước khi tìm nguyên nhân gốc.

### @emvuthosan

- Việc đã làm: Role B (DPO), có trợ lý AI (Claude) hỗ trợ soạn: gom file capstone các ngày trước và đồng bộ Charter (mục Ngày 5, 6, AI tạo sinh); phân loại R1–R4 (`ngay-13/phan-loai-su-co.csv`); mục Thông báo của sổ tay và `dien-tap.md` mục 3; 2 chỉ số (`capstone/van-hanh/kpi.csv`); một chỗ không khớp trong `bao-ve.md`; slide 2–3; Bài A (`quet_pii.py`, tập nhãn, ca mã khách) và Bài B (`kho_phien.py`).
- Điều học được:

### @LETHESHIYING

- Việc đã làm: Với trợ lý AI (Codex), chuẩn bị ba KPI và tổng hợp tám KPI vận hành; bổ sung nội dung hai slide về kiểm soát AI, chi phí và chỉ số; viết bộ 12 câu thử và hàm so sánh hồi quy Bài C; chạy kiểm tra và ghi kết quả cùng giới hạn vào `ngay-13/cong-nghe.csv`; đối chiếu nhật ký và cấu hình hiện tại, ghi sự khác biệt vào `lab-13.md`.
- Điều học được (dự thảo để cá nhân xác nhận): Kết quả kiểm thử chỉ có ý nghĩa với cấu hình được thử; cần kiểm tra cấu hình hiện hành và truy xuất thực tế bên cạnh việc so câu trả lời, vì một bộ câu nhỏ không chứng minh hệ thống an toàn.

### @bngcVu

- Việc đã làm: Role D (Pháp chế + Truyền thông), có trợ lý AI (Claude) hỗ trợ soạn: rà Ngày 8, 10 với `xep-loai-rui-ro.csv` và sửa mục "Tuân thủ pháp luật về AI" của Charter (từ 10 hệ thống, EU 2 `CAO` về 7 hệ thống, EU 3 `CAO`); viết 7 điều khoản còn thiếu cho hợp đồng NovaLM (`ngay-13/dieu-khoan-thieu.csv`); viết người phát ngôn và thông cáo ba câu ở `dien-tap.md` mục 4; lộ trình 4 quý gồm 9 việc và mức trưởng thành 3 lên 4 (`lo-trinh.csv`, `lo-trinh.md`); góp 2 chỉ số vào `capstone/van-hanh/kpi.csv`; slide 6 Năm ưu tiên; chỗ không khớp thứ ba, câu hỏi pháp lý và mục 4–5 của `bao-ve.md`; Bài E (`kiem_bom.py` với 15 trọng số, `novalm-mlbom.json`, dòng E của `cong-nghe.csv`, độ đầy đủ 36,0/100).
- Điều học được (dự thảo để cá nhân xác nhận): Hợp đồng chỉ ràng buộc được điều đo được. Cụm "thời gian hợp lý" ở Điều 6 hở với hạn 72 giờ của CaseCo, nên phải đổi thành 24 giờ. Khi cần kê khai một mô hình đóng như NovaLM, những ô phải ghi `KHONG_RO` (phiên bản, dữ liệu huấn luyện) chính là câu hỏi cần gửi nhà cung cấp. Hợp đồng chỉ chia chi phí, không chuyển trách nhiệm của CaseCo trước khách và cơ quan quản lý.
