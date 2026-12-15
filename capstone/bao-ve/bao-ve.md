# Bảo vệ capstone · nhóm LastDance

> Mục 1–3 nộp **trước 12:00 ngày học** (`python3 -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python3 -m labkit --capstone`).
> Thay mọi “…”. Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.
> Role A đã hoàn thiện phần của mình (mục 1 dòng 1 từ rà Ngày 2, 9 & phạm vi Ngày 12; toàn bộ mục 2 kịch bản 7 phút; mục 3 slide, quyết định cần ký và câu hỏi Trách nhiệm). Các ô còn `…` thuộc phần Role B, C, D để các bạn điền đúng vai rồi Role A tổng hợp trước giờ khóa.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | **Ngày 2 (RACI `Vai trò`) & Ngày 9 (`Bộ máy quản trị AI`) lệch với Ngày 12–13 (`du-lieu/vai-tro.csv`, `capstone/khung-ai/danh-muc-ai.csv` và `xep-loai-rui-ro.csv`):** (a) mục `Vai trò` Ngày 2 còn ghi chú chưa xác nhận nguồn "Nhóm 3" và chỉ có mã dữ liệu (`CT HĐ`, `TK VH`, `DE`) mà chưa ánh xạ sang mã vai trò AI/sự cố (`CHU_HT`, `CHU_DL`, `RR_AI`, `AN_NINH`, `PHAP_CHE`, `TRUYEN_THONG`, `UB_AI`); (b) mục `Bộ máy quản trị AI` Ngày 9 ghi 10 hệ thống AI (7 `CAP_2`, 3 `CAP_3`, gồm shadow AI `A11`–`A14`) trong khi danh mục chuẩn hóa Ngày 12–13 chốt **7 hệ thống AI** (`A01`, `A03`, `A05`, `A06` Trợ lý CaseCo GenAI+RAG, `A08`, `A10`, `A11` FaceCheck; 3 hệ thống EU `CAO`: `A05`, `A08`, `A10`). | Đã cập nhật trực tiếp tại `capstone/van-hanh/charter-v0.md` (mục `Phạm vi và mục tiêu`, `Vai trò` và `Bộ máy quản trị AI`): xác nhận dùng thống nhất tên nhóm LastDance, bổ sung bảng ánh xạ chức danh Ngày 2 ↔ `du-lieu/vai-tro.csv`, chuẩn hóa phạm vi sổ đăng ký về 7 hệ thống AI theo `capstone/khung-ai/danh-muc-ai.csv` (tách riêng theo dõi shadow AI nếu phát sinh) và bổ sung cổng thay đổi bắt buộc cho `A06` Trợ lý CaseCo. |
| 2 | **Ngày 5 (mục `Phân loại, truy cập và vòng đời`) lệch Ngày 12 (mục `AI tạo sinh`):** Ngày 5 xếp họ tên, số điện thoại, lịch sử chuyến ở lớp `MAT` và không nêu địa chỉ nhà; Ngày 12 xếp hồ sơ khách ở lớp `HAN_CHE`. Địa chỉ nhà chính là trường bị lộ trong sự cố Ngày 13. Kèm theo: Ngày 6 còn để ngỏ ai phụ trách bảo vệ dữ liệu và nhận báo cáo vi phạm. | Sửa `capstone/van-hanh/charter-v0.md`: hồ sơ khách ghép nhiều trường xếp `HAN_CHE`, chỉ chủ hồ sơ được đọc; Ngày 6 ghi `DPO` phụ trách, `CHU_HT` tiếp nhận yêu cầu chủ thể. |
| 3 | … *(Role D rà Ngày 8, 10 và `xep-loai-rui-ro.csv` góp ít nhất 1 chỗ không khớp tại đây)* | … |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | `@kienHD03` (Role A) | Sự cố lộ dữ liệu 10 khách qua 12 lượt trong 42,5 giờ của Trợ lý CaseCo (`TD-07`) chứng minh kiểm thử đạt 8/8 ở Ngày 12 vẫn vô hiệu sau một tuần nếu thiếu cổng phê duyệt thay đổi sản xuất, rào chắn truy xuất bắt buộc và cảnh báo lệch cấu hình. |
| Hiện trạng và rủi ro của CaseCo | 1 | `@emvuthosan` (Role B) | CaseCo đang vận hành 7 hệ thống AI (gồm 4 hệ thống tác động cao `A05`, `A08`, `A10`, `A11` và GenAI `A06` Trợ lý CaseCo) ở mức trưởng thành thấp, đối mặt trực tiếp rủi ro lộ dữ liệu cá nhân, thiên lệch tuyển dụng và nghĩa vụ kép Luật Việt Nam – EU AI Act. |
| Framework: vai trò, chính sách, kiểm soát | 2 | `@emvuthosan` (Role B · 1′ dữ liệu) & `@LETHESHIYING` (Role C · 1′ AI & vận hành) | Khung quản trị đặt trách nhiệm vào chủ nghiệp vụ và tuyến 2 theo mô hình ba tuyến, nối kiểm soát dữ liệu (Ngày 3–6) với 5 cổng vòng đời, kiểm định công bằng, rào chắn GenAI và sổ tay sự cố 30 phút (Ngày 7–13) kèm bằng chứng lưu vết trong repo. |
| Năm ưu tiên | 1 | `@bngcVu` (Role D) | Lộ trình 12 tháng chia 4 quý tập trung 5 việc ưu tiên có chủ là chức danh CaseCo và đầu ra đo được bằng số để nâng CaseCo lên đúng 1 bậc trưởng thành mà không dàn trải. |
| Chi phí và chỉ số | 1 | `@LETHESHIYING` (Role C) | Kế hoạch năm đầu minh bạch ngân sách (nhân sự, công cụ, kiểm định) và đo tiến độ bằng bộ 8–10 chỉ số quản trị phủ đủ các nhóm dữ liệu, AI, sự cố, bên thứ ba và con người tại `capstone/van-hanh/kpi.csv`. |
| Quyết định cần lãnh đạo ký | 1 | `@kienHD03` (Role A) | Đề nghị Ban Giám đốc và Chủ tịch Ủy ban Quản trị AI ký ban hành Charter v1, Sổ tay sự cố và khóa cổng thay đổi cấu hình AI sản xuất trước 31/01/2027 để chặn lặp lại sự cố `TD-07` ngay lập tức. |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): `capstone/bao-ve/slide-bao-ve.md` (xem trực tiếp trong repo không cần đăng nhập; khung 8 slide đã hoàn thiện phần Role A, chờ Role B/C/D điền slide 3–7 trước 12:00)
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): Đề nghị Tổng Giám đốc (`BAN_GD`) và Chủ tịch Ủy ban Quản trị AI (`UB_AI`) ký phê duyệt ban hành Charter quản trị Dữ liệu & AI, Sổ tay sự cố (khóa quyền tắt khẩn cấp về `CHU_HT`/`AN_NINH`/`RR_AI`) và lệnh khóa cổng thay đổi cấu hình sản xuất bắt buộc duyệt + kiểm thử hồi quy cho mọi hệ thống AI trước ngày **31/01/2027**.
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Theo `du-lieu/vai-tro.csv` và `capstone/van-hanh/so-tay-su-co.md` mục 2, **Giám đốc Chăm sóc khách hàng (`CHU_HT`)** là Chủ hệ thống chịu trách nhiệm chính về Trợ lý CaseCo và là Chỉ huy sự cố (tuyệt đối không đùn đẩy cho `NHOM_PT` hay nhà cung cấp `NCC`, còn `CHU_DL` chịu trách nhiệm về phạm vi dữ liệu đưa vào kho truy xuất); ba kiểm soát lẽ ra phải chặn sự cố là: (1) cổng quản lý thay đổi bắt buộc phê duyệt + chạy bộ kiểm thử hồi quy trên đúng cấu hình sản xuất để chặn thay đổi không duyệt như `TD-07` (`du-lieu/nhat-ky-thay-doi.csv`, `ngay-13/hanh-dong.csv` dòng 1), (2) rào chắn lớp truy xuất `truy_xuat_theo_quyen = BAT` và phân tách chỉ mục hồ sơ khách khỏi chính sách công khai (`ngay-13/hanh-dong.csv` dòng 4), và (3) quy tắc cảnh báo thời gian thực khi cấu hình lệch bản duyệt hoặc phát sinh truy xuất chéo hồ sơ như tài khoản `KH-0388` (`ngay-13/hanh-dong.csv` dòng 2, `capstone/van-hanh/kpi.csv` dòng 1–2).
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: Chưa có báo giá, thời lượng nhân sự hoặc ngân sách được phê duyệt nên chưa thể xác định tổng chi phí. Cần dự toán thời gian của chủ hệ thống, an ninh và rủi ro AI; chi phí giám sát, kiểm định và bảo toàn bằng chứng, sau đó trình Ban Giám đốc xác nhận nguồn ngân sách. Đây là đề xuất, không phải kinh phí đã cam kết.
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: … *(Role D điền văn bản pháp lý, điều khoản đã kiểm chứng nguồn gốc và hạn)*

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được. (Role D phụ trách mục 4–5.)

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | … | … | … |
| 2 | … | … | … |
| 3 | … | … | … |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| … | … | … |
| … | … | … |
