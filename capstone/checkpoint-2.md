# Checkpoint 2 · Khung quản trị AI v1 · Nhóm FTS4

> Phiếu tự kiểm trước khi nộp Checkpoint 2 (25% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng (trong fork này, hoặc ghi rõ fork Ngày nào)
> và một câu nhóm tự đánh giá. Chạy `python3 -m labkit --checkpoint-2`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Danh mục AI (Ngày 7) | capstone/khung-ai/danh-muc-ai.csv | Đủ 10 hệ thống AI và 4 quy tắc viết tay với chủ nghiệp vụ, nhưng nhiều dòng còn giả định chờ chủ hệ thống xác nhận. |
| Xếp loại rủi ro theo hai luật (Ngày 8) | capstone/khung-ai/xep-loai-rui-ro.csv | Mỗi hệ thống AI có bậc EU, mức Việt Nam và căn cứ, nhưng phần EU dựa trên giả định về thị trường Ba Lan và chưa được Pháp chế xác nhận. |
| Sổ đăng ký AI và chính sách AI (Ngày 9) | capstone/khung-ai/so-dang-ky-ai.csv, capstone/khung-ai/chinh-sach-ai.md | Cấp, người phê duyệt và ba sử dụng bị cấm đã đủ, còn A05 ghi chủ hệ thống khác danh mục và A03, A08 đã quá tháng thẩm định lại. |
| DPIA (Ngày 6) | capstone/dpia-nhap.md, fork Ngày 6: https://github.com/LETHESHIYING/K5-L3-Track5-DAY06-VuonSaoBangF4-PrivacyLaw/blob/main/ngay-06/dpia.md | Có DPIA cho Gợi ý điểm đến và cho FaceCheck, SafeScore (nhóm Ngày 6 mang tên Vườn Sao Băng F4), nhưng chưa có DPIA của chính nhóm cho DriverFast và chưa có chữ ký thật. |
| Đánh giá tác động AI (Ngày 9) | capstone/khung-ai/danh-gia-tac-dong.md | Tác hại có biện pháp và người chịu, đã nối số đo Ngày 10, nhưng đánh giá viết cho bản đề xuất tự động từ chối chứ không riêng cho mô hình đã kiểm định. |
| Kiểm định công bằng (Ngày 10) | ngay-10/kiem-dinh.md | DI đạt ngưỡng ở ba thuộc tính, nhưng EO, PP và ô giao thoa Nữ × NOI_THANH còn đáng lo và kiểm định chưa độc lập với người huấn luyện. |
| Model card (Ngày 10) | capstone/khung-ai/model-card.md | Đủ mười mục, số liệu khớp ket-qua/v2 và có bản cho ứng viên; kênh khiếu nại trong đó là đề xuất chưa được vận hành. |

## Soát chéo DriverFast (A10)

Cùng một hệ thống phải mang cùng thông tin ở mọi nơi. Ghi giá trị nhóm dùng ở từng file; cột cuối là `CO` hoặc `KHONG`.

| Thông tin | danh-muc-ai.csv | xep-loai-rui-ro.csv | so-dang-ky-ai.csv | danh-gia-tac-dong.md | model-card.md | Khớp? |
|---|---|---|---|---|---|---|
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | Trưởng phòng Tuyển dụng tài xế | CO |
| Mức rủi ro (bậc EU, mức Việt Nam, cấp nội bộ) | VN THAP; tác động nội bộ CAO (không có cột EU, cấp) | EU CAO, VN THAP (không có cột cấp) | EU CAO, VN THAP, CAP_3 | EU CAO, VN THAP, CAP_3 | EU CAO, VN THAP, CAP_3 | CO |
| Tác hại hay chỉ số công bằng chính | Ảnh hưởng cơ hội việc làm của ứng viên (không có cột chỉ số) | Sàng lọc ứng viên, Phụ lục III 4(a) (không có cột chỉ số) | Hỗ trợ quyết định việc làm, quy tắc R3b (không có cột chỉ số) | Từ chối nhầm, chênh lệch cơ hội giữa nhóm; DI từ 0.80 | Chênh lệch cơ hội giữa nhóm; DI từ 0.80 | CO |

## Điểm yếu nhất nhóm tự thấy

1. Bằng chứng công bằng của DriverFast còn yếu: nhãn là quyết định tuyển dụng cũ; ô kinh nghiệm trống không đều (30/122 nữ, 28/855 nam) và đang được mô hình tính như khoảng 2,5 năm kinh nghiệm; nhóm từ 50 tuổi chỉ có n = 40; ô Nữ × NOI_THANH có impact ratio 0.72 với khoảng tin cậy còn rộng; khi giấu giới tính một phần hồ sơ, DI chỉ xác định được trong khoảng 0.82–1.00.
2. Chưa có tách nhiệm vụ và hồ sơ đủ để trình Ủy ban: kiểm định Lab 10 do chính nhóm huấn luyện thực hiện (chưa phải EV-KD), chưa có DPIA cho DriverFast trong gói này, và hai khái niệm “v2” (mô hình Lab 10, bản đề xuất tự động từ chối) dễ bị dùng lẫn bằng chứng.
3. Khung v1 chưa nhất quán và chưa vận hành ngoài giấy: A05 ghi chủ là Giám đốc Vận hành tài xế trong sổ nhưng là Trưởng phòng Quản lý rủi ro ở danh mục và xếp loại; A03 (2026-10) và A08 (2026-08) quá tháng thẩm định lại, đang tạm dừng; yêu cầu F1 từ 0.80 của DriverFast chưa có bằng chứng đạt.
