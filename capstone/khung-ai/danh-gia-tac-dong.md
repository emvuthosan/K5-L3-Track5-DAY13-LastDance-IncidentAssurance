# Đánh giá tác động · A10 DriverFast v2 · capstone

> Bản rút gọn theo cấu trúc trong `du-lieu/tom-tat-danh-gia-tac-dong.md`. Thay mọi “…” bằng nội dung của nhóm.
> Mức nghiêm trọng và khả năng: 1 thấp, 2 vừa, 3 cao. Đảo ngược được: `CO`, `KHONG` hoặc `MOT_PHAN`.
> Nộp trước Checkpoint 2 (Ngày 10). Chạy `python3 scripts/kiem_danh_gia.py capstone/khung-ai/danh-gia-tac-dong.md`.

## 1. Hệ thống và bối cảnh

- Mục đích và quyết định hệ thống đưa ra: hỗ trợ tuyển dụng tài xế bằng điểm hồ sơ. Hồ sơ DriverFast v2 đề xuất tự động từ chối hồ sơ dưới 0,2, khoảng 18% hồ sơ; v2 còn dự kiến mở sang Ba Lan từ 2027-03. Đây là thay đổi đáng kể so với v1, nơi nhân viên tuyển dụng quyết định cuối.
- Mức rủi ro đang dùng: bậc EU `CAO`, mức Việt Nam `THAP`, cấp nội bộ `CAP_3` (theo `xep-loai-rui-ro.csv` và `so-dang-ky-ai.csv`).
- Lưu ý tên phiên bản (cập nhật Ngày 10): “v2” trong đánh giá này là bản đề xuất trong hồ sơ trình Ủy ban (tự động từ chối, mở sang Ba Lan); `ket-qua/v2-*` và model card là mô hình đã bỏ biến của Lab 10, không tự động từ chối. Kết quả Lab 10 không phải bằng chứng cho bản đề xuất.
- Ai dùng kết quả, có người duyệt trước không: v1 đưa khuyến nghị cho nhân viên tuyển dụng. Trong v2, nhóm điểm thấp bị từ chối tự động, không có người duyệt trước theo hồ sơ trình Ủy ban; hồ sơ cũng chưa nêu kênh khiếu nại cho nhóm này.
- Ai bị ảnh hưởng, bao nhiêu người, ở đâu: ứng viên tài xế ở Việt Nam và, nếu mở rộng, Ba Lan. Datasheet hiện có 977 hồ sơ Việt Nam giai đoạn 2025–2026 và không có hồ sơ Ba Lan; khoảng 18% là tỷ lệ dự kiến bị tự động từ chối, không phải số sai từ chối đã đo.

## 2. Dùng lại từ DPIA

- Phần lấy từ DPIA Ngày 6 (luồng dữ liệu, cơ sở pháp lý, biện pháp bảo vệ dữ liệu): DPIA Ngày 6 của nhóm viết cho FaceCheck/SafeScore, không phải DriverFast, nên chỉ dùng lại cách làm. Phần dữ liệu dựa trên hồ sơ trình Ủy ban: dossier nêu EV-DPIA bản 6/2026 cho DriverFast v1 tại Việt Nam, nhưng chưa cập nhật cho tự động từ chối hoặc Ba Lan. Chỉ tái sử dụng luồng dữ liệu, căn cứ xử lý và biện pháp bảo vệ nào DPO xác nhận còn đúng; hiện hồ sơ này không cung cấp đủ chi tiết để xác nhận lại căn cứ pháp lý hay kiểm soát dữ liệu. Cần cập nhật DPIA trước khi thay đổi mục đích/phạm vi.
- Phần DPIA không trả lời được, nên phải đánh giá thêm ở đây: độ đại diện của dữ liệu Ba Lan; sai từ chối và khác biệt giữa nhóm; ảnh hưởng tới cơ hội việc làm; mức giải thích, xem xét của con người và khiếu nại; độ tin cậy của kiểm định độc lập; cách giám sát và dừng sau triển khai.

## 3. Tác hại

| Tác hại | Ai chịu | Nghiêm trọng (1–3) | Khả năng (1–3) | Đảo ngược được |
|---|---|---|---|---|
| Ứng viên đủ điều kiện bị từ chối nhầm, mất cơ hội việc làm và thu nhập | Ứng viên tài xế và gia đình họ | 3 | 2 | MOT_PHAN |
| Dữ liệu 977 hồ sơ Việt Nam không đại diện ứng viên Ba Lan hoặc một số nhóm tuổi; sai số có thể tạo chênh lệch cơ hội tuyển dụng | Ứng viên tại Ba Lan và nhóm ít đại diện | 3 | 2 | MOT_PHAN |
| Không có người xem lại hoặc kênh khiếu nại khiến quyết định sai khó được sửa và ứng viên khó biết lý do | Ứng viên bị từ chối tự động | 3 | 2 | MOT_PHAN |
| Dữ liệu hồ sơ ứng tuyển bị dùng ngoài mục đích hoặc lộ khi mở rộng thị trường; hồ sơ hiện chưa xác nhận căn cứ và biện pháp cho phạm vi mới | Ứng viên; CaseCo | 2 | 2 | MOT_PHAN |

## 4. Quyền và lợi ích bị chạm tới

- Cơ hội việc làm và đối xử công bằng giữa ứng viên; quyền được xem xét bởi người có thẩm quyền, biết lý do chính và khiếu nại; quyền riêng tư của ứng viên. Các mức nghiêm trọng/khả năng ở trên là ước tính sơ bộ từ hồ sơ hiện có, không phải thống kê lỗi thực tế.

## 5. Biện pháp

| Cho tác hại | Biện pháp | Người chịu trách nhiệm |
|---|---|---|
| Từ chối nhầm ứng viên đủ điều kiện | Không bật tự động từ chối; một nhân viên tuyển dụng phải xem lại mọi hồ sơ dưới ngưỡng, ghi lý do và có quyền đảo đề xuất trước quyết định cuối | Trưởng phòng Tuyển dụng tài xế |
| Sai lệch theo nhóm hoặc dữ liệu thiếu đại diện | Bổ sung dữ liệu phù hợp cho thị trường dự kiến; kiểm định độc lập và kiểm tra công bằng theo giới tính, tuổi và nhóm liên quan trước mỗi phiên bản; nếu thiếu dữ liệu thì không mở Ba Lan | Trưởng phòng Tuyển dụng tài xế; Nhóm Kiểm định mô hình |
| Không giải thích/khiếu nại được | Thông báo ứng viên có dùng AI, nêu lý do chính và kênh yêu cầu người xem lại; ghi nhận, xử lý khiếu nại và sửa quyết định sai | Trưởng phòng Tuyển dụng tài xế |
| Dữ liệu xử lý sai phạm vi | DPO cập nhật DPIA và xác nhận luồng, mục đích, căn cứ và biện pháp bảo vệ; Pháp chế xác nhận nghĩa vụ tại Ba Lan trước khi chuyển dữ liệu hoặc vận hành ở đó | Trưởng phòng Tuyển dụng tài xế; DPO; Pháp chế |

## 6. Rủi ro còn lại và đề xuất

- Rủi ro còn lại sau biện pháp: người duyệt vẫn có thể phụ thuộc điểm số; bộ dữ liệu nhỏ hoặc thiếu nhóm đại diện có thể che khuất sai lệch; quyết định tuyển dụng sai gây mất cơ hội mà tiền bù không khôi phục đầy đủ. Chưa có kiểm định độc lập đã ký cho bản đề xuất nên hiện chưa thể định lượng rủi ro còn lại của bản đó.
- Số đo Ngày 10 trên mô hình Lab 10 (`ngay-10/kiem-dinh.md`, sổ đăng ký ghi 2026-12): chỉ số chính DI, ngưỡng 0.80; theo khu vực 0.99, giới tính 0.91, nhóm tuổi 0.95. Còn lại: EO theo giới tính 0.12, theo nhóm tuổi 0.16 (nhóm từ 50 tuổi n = 40, nhóm nhỏ); ô giao thoa Nữ × NOI_THANH (n = 55) có impact ratio 0.72, khoảng tin cậy 95% [0.45, 1.06] nên chưa kết luận được. Đây là kiểm định trong lớp học, chưa phải EV-KD.
- Đề xuất: CHAP_NHAN_CO_DIEU_KIEN
- Điều kiện hoặc lý do: chỉ xem xét thử nghiệm có giới hạn sau khi có EV-KD độc lập, EV-AIIA, EV-CB mở rộng, EV-MC hoàn chỉnh, EV-GS, thiết kế EV-CN có người quyết định cuối và kênh khiếu nại, DPIA cập nhật và ý kiến Pháp chế. Không tự động từ chối hồ sơ; chưa triển khai ở Ba Lan cho tới khi dữ liệu phù hợp và nghĩa vụ pháp lý được xác nhận. Ủy ban phải xem lại bằng chứng trước khi cho chạy hoặc mở rộng.
