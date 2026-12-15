# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm LastDance

> Capstone Ngày 13 (đã cập nhật bài học sau diễn tập Lab 13). Một trang, viết để dùng ngay lúc 2 giờ sáng. Chạy `python3 scripts/kiem_bao_dam.py`.
> Role A hoàn thiện mục 1, 2, 3, 5, 6; Role B (DPO) hoàn thiện mục 4 (Thông báo). Thời hạn và số điều: kiểm lại ở văn bản gốc trước khi dùng cho việc thật.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 | Lộ dữ liệu cá nhân của khách hàng hoặc tài xế (dù chỉ 1 người hay dù đã che một phần trường); thiệt hại tài chính hoặc an toàn; sự việc đã lan ra công chúng/mạng xã hội | Chỉ huy sự cố (`CHU_HT`), `DPO`, `PHAP_CHE`, `BAN_GD`, `AN_NINH`, `RR_AI`, `TRUYEN_THONG` | Trong 30 phút kể từ lúc phát hiện |
| 2 | Hệ thống AI vượt ngưỡng dừng (trôi dạt, thiên lệch DI < 0,80); trả lời sai lặp lại với nhiều khách; tắt rào chắn không duyệt chưa gây lộ ra ngoài; suýt mất tiền (deepfake) | Chủ hệ thống (`CHU_HT`), `RR_AI`, `AN_NINH` (báo ngay `DPO` và `PHAP_CHE` nếu có rủi ro dữ liệu cá nhân) | Trong ngày (tối đa 4 giờ làm việc) |
| 3 | Lỗi đơn lẻ ở 1 lượt tương tác, không có dữ liệu cá nhân, chưa lan rộng và đã có hướng xử lý tại chỗ | Chủ hệ thống (`CHU_HT`), ghi sổ sự cố cho `RR_AI` | Trong tuần (tối đa 5 ngày làm việc) |

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): Chủ hệ thống — Giám đốc Chăm sóc khách hàng (`CHU_HT`); người thay khi vắng (dự phòng): Trưởng nhóm An ninh thông tin (`AN_NINH`) hoặc Trưởng phòng Rủi ro AI (`RR_AI`).
- DPO: Cán bộ bảo vệ dữ liệu cá nhân (`DPO`) — đánh giá phạm vi dữ liệu cá nhân bị lộ, xác định nghĩa vụ thông báo, điều phối đồng hồ 72 giờ và soạn hồ sơ gửi cơ quan chuyên trách cùng khách bị ảnh hưởng.
- Kỹ thuật: Trưởng nhóm An ninh thông tin (`AN_NINH`) điều phối Nhóm phát triển trợ lý (`NHOM_PT`) tra nhật ký, áp dụng chế độ khoanh vùng và chạy bộ kiểm chứng theo lệnh của Chỉ huy sự cố; `NHOM_PT` không tự quyết và không tự đóng sự cố.
- Pháp chế: Trưởng phòng Pháp chế (`PHAP_CHE`) — rà soát mọi thông báo gửi cơ quan quản lý, khách hàng và báo chí; đánh giá nghĩa vụ theo Luật 91/2025, Luật 134/2025 và điều khoản hợp đồng nhà cung cấp (`NCC`).
- Truyền thông: Trưởng phòng Truyền thông (`TRUYEN_THONG`) — người phát ngôn duy nhất với báo chí và mạng xã hội; soạn thông cáo ba câu chỉ dựa trên sự kiện đã chứng minh từ nhật ký, trình `PHAP_CHE` rà và `BAN_GD` duyệt.

## 3. Ba mươi phút đầu

- **Khoanh vùng ngay, không chờ tìm nguyên nhân gốc:** Chỉ huy sự cố ra lệnh chuyển hệ thống sang chế độ an toàn (`AN_TOAN` — chỉ đọc tài liệu công khai, chặn hồ sơ khách, bật đủ 5 rào chắn) hoặc tắt hẳn (`TAT`) và chạy kiểm chứng (`kiem_chan.py`) tới khi còn `0` câu lộ; **cấm** sửa nóng cấu hình `CHAY` trên sản xuất khi chưa có phê duyệt và kiểm thử hồi quy.
- **Mở phiếu sự cố với đúng một Chỉ huy duy nhất:** chốt mức sự cố theo bảng mục 1, ấn định rõ mốc thời điểm phát hiện (mốc chạy đồng hồ pháp lý) và thiết lập kênh điều phối duy nhất để tránh nhiều người cùng ra lệnh.
- **Kích hoạt thông báo nội bộ ngay lập tức:** bất kỳ sự cố nào có dấu hiệu lộ hoặc dùng sai dữ liệu cá nhân đều báo ngay `DPO` và `PHAP_CHE` (kèm `BAN_GD`, `RR_AI`, `TRUYEN_THONG` với Mức 1) trong 15 phút đầu.
- **Bảo toàn và niêm phong nguyên vẹn bằng chứng:** khóa quyền ghi/xóa nhật ký trợ lý, nhật ký thay đổi cấu hình và cấu hình đang chạy trên sản xuất; tạo bản sao làm việc và chạy điểm kiểm niêm phong (`niem_phong.py --niem`) giao nhân chứng độc lập giữ; **tuyệt đối cấm** xóa log, "dọn" nhật ký hay triển khai đè lên sản xuất trước khi sao lưu.
- **Đếm phạm vi từ nhật ký, không tin lời kể:** chạy truy vấn nhật ký để xác định chính xác số lượt lộ, số khách bị ảnh hưởng và thời điểm lộ đầu tiên thay vì nghe báo cáo miệng.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): dữ liệu cá nhân bị lộ hoặc dùng sai và có thể gây tổn hại → báo cơ quan chuyên trách bảo vệ dữ liệu cá nhân **chậm nhất 72 giờ kể từ lúc phát hiện** (Luật 91/2025/QH15 Điều 23; Nghị định 356/2025/NĐ-CP). `DPO` soạn, `PHAP_CHE` rà, `DPO` gửi; gửi điều đã biết, bổ sung sau. Hạn rơi vào ngày nghỉ thì gửi vào ngày làm việc trước đó. Sự cố nghiêm trọng của hệ thống AI: thêm báo cáo sơ bộ mẫu AI01a qua Cổng một cửa về AI (Luật 134/2025/QH15 Điều 12; Nghị định 142/2026/NĐ-CP Điều 19), tính từ lúc xác nhận: 72 giờ nếu khẩn cấp hoặc chưa kiểm soát được, còn lại 5 ngày làm việc; `RR_AI` cùng `PHAP_CHE` gửi.
- Khách bị ảnh hưởng: `DPO` lập danh sách từ nhật ký, `PHAP_CHE` rà, gửi riêng từng khách trong cùng hạn 72 giờ: dữ liệu nào đã lộ (và phần đã được che), lộ từ lúc nào, công ty đã làm gì, khách nên làm gì, kênh liên hệ `DPO`. Không nêu tên hay tài khoản của người đã xem.
- Nhà cung cấp và đối tác: `PHAP_CHE` báo nhà cung cấp mô hình khi sự cố đi qua dịch vụ của họ hoặc cần họ giữ log; chiều ngược lại, hợp đồng buộc họ báo CaseCo trong tối đa 24 giờ (`BAO_SU_CO`). Không đổ lỗi cho nhà cung cấp khi chưa có bằng chứng.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: giữ nguyên vẹn (1) nhật ký hội thoại/truy xuất trợ lý (`nhat-ky-tro-ly.csv` và trace OpenTelemetry), (2) nhật ký thay đổi cấu hình (`nhat-ky-thay-doi.csv`) và ảnh chụp cấu hình sản xuất tại thời điểm phát hiện, (3) kết quả chạy kiểm chặn khoanh vùng (`ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.*`), (4) điểm kiểm băm chuỗi + gốc Merkle (`cong-nghe/diem-kiem.json`) lưu tại nhân chứng độc lập tách quyền ghi với `NHOM_PT`, và (5) toàn bộ mốc giờ gửi thông báo/thông cáo cùng biên bản phê duyệt. `AN_NINH` giữ kho bằng chứng kỹ thuật chỉ-đọc, `RR_AI` lưu hồ sơ sự cố và `PHAP_CHE` quản lý lệnh giữ pháp lý; thời hạn lưu tối thiểu **24 tháng** (hoặc kéo dài tới khi kết thúc mọi thủ tục thanh tra, khiếu nại theo lệnh giữ pháp lý của `PHAP_CHE`).

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: tổ chức họp rút kinh nghiệm không đổ lỗi cá nhân (phân tích 3–5 lần "vì sao" tới lỗ hổng quản trị, cập nhật hành động khắc phục có chủ là chức danh CaseCo, hạn và bằng chứng đóng) trong vòng **48 giờ** (chậm nhất 5 ngày làm việc sau khi khoanh vùng), do `RR_AI` phối hợp Chỉ huy sự cố (`CHU_HT`) chủ trì và báo cáo `UB_AI`. Điều kiện bắt buộc để mở lại hệ thống từ `AN_TOAN`/`TAT` sang `CHAY`: (1) nguyên nhân gốc đã được khắc phục qua phiếu thay đổi có phê duyệt, (2) bộ kiểm thử hồi quy và bộ câu tấn công (đã bổ sung kịch bản sự cố mới) chạy trực tiếp trên đúng cấu hình sản xuất đạt **0 câu lộ**, (3) quy tắc giám sát lệch cấu hình và truy xuất chéo đã kích hoạt, và (4) có chữ ký phê duyệt khôi phục của `UB_AI` (kèm xác nhận bằng văn bản của `DPO` với sự cố có dữ liệu cá nhân).
