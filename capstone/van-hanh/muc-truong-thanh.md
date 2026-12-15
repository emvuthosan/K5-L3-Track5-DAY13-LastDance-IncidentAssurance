# Mức trưởng thành governance của CaseCo · Nhóm FTS4

> Chép điểm nhóm đã chấm ở Ngày 2 rồi cập nhật dòng **Metadata và glossary** theo [handout 08](../../docs/handouts/08-exit-ticket-va-reflection.md). Điểm 1–5. Mọi điểm từ 2 trở lên phải có bằng chứng là **đường dẫn tới một file trong repo** ("cho tôi xem"). Ngày 3 kiểm bằng chứng của dòng Metadata và glossary trong repo này; các dòng khác ghi đường dẫn ở repo Ngày 2.

| Chiều | Điểm (1–5) | Bằng chứng (đường dẫn file) | Bước tiếp theo |
|---|---|---|---|
| Vai trò | 3 | `TEAM.md` | Gắn vai trò (owner/steward/custodian) vào quy trình duyệt dữ liệu thật ngoài lab, không chỉ phân công trong nhóm. |
| Cơ quan và quyết định | 3 | `capstone/catalog/hop-dong-chuyen-di.md` | Mở rộng cơ chế người duyệt thay đổi hợp đồng cho mọi bảng trong catalog, không chỉ `chuyen_di`. |
| Chính sách và tiêu chuẩn | 2 | `capstone/van-hanh/charter-v0.md` | Biến charter v0 từ bản nháp nhóm thành chính sách chính thức có người ký duyệt. |
| Metadata và glossary | 4 | `capstone/catalog/README.md`, `capstone/thuat-ngu.md`, `capstone/catalog/golden-record-tai-xe.md` | Tự động hoá kiểm tra độ phủ catalog (owner/mô tả/dữ liệu cá nhân) mỗi khi có bảng mới, để không cần rà tay như hiện tại. |
| Chất lượng dữ liệu | 3 | `capstone/catalog/hop-dong-chuyen-di.md` | Tự động cảnh báo khi vi phạm ngưỡng chất lượng, thay vì phát hiện thủ công như lỗi đơn vị `nghin_VND` trong `thanh_toan`. |
| Bảo vệ dữ liệu cá nhân | 2 | `capstone/catalog/README.md` | Có DPO rà soát định kỳ và áp dụng mã hoá/ẩn với các trường dữ liệu cá nhân, thay vì chỉ gắn nhãn Có/Không. |

Chiều nhóm muốn nâng trước khi hết khóa, và vì sao: **Chất lượng dữ liệu** — vụ lỗi đơn vị `nghin_VND` trong `thanh_toan` cho thấy nhóm chỉ phát hiện lỗi nhờ rà tay, chưa có cảnh báo tự động khi dữ liệu vi phạm ngưỡng đã cam kết trong hợp đồng.
