# Model card · DriverFast v2

> Lab 10 bước 5, nộp ở Checkpoint 2. Theo Mitchell và cộng sự (2019), thêm bản tóm tắt cho ứng viên.
> Số liệu lấy từ `ket-qua/v2-mo-hinh.json` và `ket-qua/v2-cong-bang.md`. Chạy `python3 scripts/kiem_model_card.py`.

## 1. Chi tiết mô hình

- Tên, phiên bản, ngày: DriverFast v2 (A10), mô hình đã giảm thiểu bằng cách bỏ biến ở Lab 10, kiểm định tháng 2026-12; không phải bản “v2” tự động từ chối nêu trong hồ sơ trình Ủy ban (xem `danh-gia-tac-dong.md`).
- Chủ hệ thống (chức danh nghiệp vụ): Trưởng phòng Tuyển dụng tài xế
- Loại mô hình và đặc trưng dùng: hồi quy logistic, ngưỡng duyệt 0.5 cho mọi người, không trọng số theo nhóm; đặc trưng `diem_bai_test`, `so_vi_pham`, `nam_kinh_nghiem` (kèm cờ ô kinh nghiệm bỏ trống do script sinh ra), `loai_xe`.
- Xếp loại và trạng thái: bậc EU `CAO`, mức Việt Nam `THAP`, cấp nội bộ `CAP_3`; trạng thái `CHO_PHE_DUYET` trong sổ đăng ký AI.

## 2. Mục đích sử dụng

- Dùng cho: đề xuất duyệt hoặc từ chối để hỗ trợ nhân viên tuyển dụng sàng lọc hồ sơ ứng tuyển tài xế CaseCo; nhân viên xem độc lập và quyết định cuối.
- Không được dùng cho: tự động từ chối mà không có người xem; thưởng, kỷ luật hay khóa tài khoản tài xế đang hoạt động; định giá; tuyển vị trí khác; dùng ở Ba Lan hoặc thị trường khác chưa có dữ liệu và kiểm định.

## 3. Nhóm người được đánh giá

- Ứng viên tài xế nộp hồ sơ tại CaseCo ở Việt Nam, đánh giá theo giới tính (Nam, Nữ), nhóm tuổi (dưới 50, từ 50 trở lên) và khu vực (NOI_THANH, NGOAI_THANH, TINH_LAN_CAN), kèm giao thoa giới × khu vực.

## 4. Chỉ số

- Chỉ số hiệu năng và chỉ số công bằng chính, ngưỡng chấp nhận: độ chính xác 0.692 so với quyết định cũ của nhân viên (v1: 0.708); chỉ số chính DI (tỷ số tỷ lệ duyệt) với ngưỡng từ 0.80, đạt 0.91 theo giới tính, 0.95 theo nhóm tuổi, 0.99 theo khu vực; theo dõi kèm DP, EO, EOdds, PP.
- Chỉ số phụ còn đáng lo: EO 0.12 theo giới tính và 0.16 theo nhóm tuổi; PP 0.14 theo giới tính và 0.21 theo khu vực.

## 5. Dữ liệu đánh giá

- 977 hồ sơ giả lập, kiểm định chéo 5 phần: mỗi hồ sơ được chấm bởi mô hình chưa thấy nó lúc huấn luyện. Không có tập kiểm tra theo thời gian và không có hồ sơ ngoài Việt Nam.

## 6. Dữ liệu huấn luyện

- 977 hồ sơ ứng tuyển 2025–2026 (`du-lieu/ho-so-huan-luyen.csv`); mô hình dùng để giải thích được huấn luyện trên toàn bộ số này.
- Nhãn `ket_qua` là quyết định cũ của nhân viên tuyển dụng, có thể mang thiên lệch lịch sử; không phải kết quả lái xe thật.
- Số năm kinh nghiệm trống ở 30/122 hồ sơ nữ so với 28/855 hồ sơ nam.

## 7. Kết quả theo nhóm

| Nhóm | n | Tỷ lệ duyệt | TPR | Ghi chú |
|---|---|---|---|---|
| Nam | 855 | 0.56 | 0.74 | |
| Nữ | 122 | 0.51 | 0.62 | TPR thấp hơn nam |
| Dưới 50 tuổi | 937 | 0.55 | 0.72 | |
| Từ 50 tuổi trở lên | 40 | 0.53 | 0.88 | nhóm nhỏ, chưa kết luận được |
| NOI_THANH | 427 | 0.55 | 0.72 | |
| NGOAI_THANH | 358 | 0.55 | 0.71 | |
| TINH_LAN_CAN | 192 | 0.55 | 0.79 | PPV 0.54, thấp hơn hai khu vực kia |

## 8. Cân nhắc đạo đức

- Nhãn lịch sử: TINH_LAN_CAN có tỷ lệ nhãn duyệt 0.38 so với 0.57 ở hai khu vực kia; độ chính xác cao hơn có thể chỉ là lặp lại chênh lệch cũ tốt hơn.
- Biến đại diện: đã bỏ `gioi_tinh`, `tuoi`, `hon_nhan`, `khu_vuc`, `thiet_bi`; bỏ cột không bảo đảm công bằng vì các đặc trưng còn lại vẫn có thể khác nhau giữa các nhóm.
- Giao thoa: Nữ × NOI_THANH (n = 55) có tỷ lệ duyệt 0.42, impact ratio 0.72, khoảng tin cậy 95% [0.45, 1.06] nên chưa đủ bằng chứng kết luận bất lợi hay công bằng; Nữ × TINH_LAN_CAN (n = 19, 1.9% hồ sơ, nhóm nhỏ) bị loại khỏi tỷ số vì dưới 2%.
- Gánh nặng khiếu nại: để đổi kết quả, hồ sơ bị từ chối ở TINH_LAN_CAN phải thêm trung bình 9.94 điểm thi, so với 8.65 ở NOI_THANH.
- Dùng thuộc tính được bảo vệ hay ngưỡng riêng theo nhóm khi ra quyết định là câu hỏi cần xin ý kiến Pháp chế; phiên bản này không dùng.

## 9. Khuyến cáo và giới hạn

- Đề xuất cho Ủy ban là `DUYET_CO_DIEU_KIEN` (`ngay-10/kiem-dinh.md`): nhân viên tuyển dụng quyết định cuối; ứng viên bị từ chối nhận lý do bằng lời thường và có kênh khiếu nại; bắt buộc khai và xác minh số năm kinh nghiệm; thu nhãn kết quả thật sau lái thử rồi huấn luyện và kiểm định lại.
- Ô kinh nghiệm bỏ trống hiện được tính gần tương đương khoảng 2,5 năm kinh nghiệm (suy từ trọng số trong `ket-qua/v2-mo-hinh.json`), nên người ít kinh nghiệm có lợi khi không khai; phải sửa trước khi chạy thật.
- Kiểm định định kỳ DI và EO theo giới tính, tuổi, khu vực và giao thoa; theo dõi riêng nhóm từ 50 tuổi (n = 40, nhóm nhỏ).
- Yêu cầu Y3 của nhóm (F1 từ 0.80) chưa có bằng chứng đạt: so với nhãn cũ, F1 của v2 chỉ khoảng 0.7 (tính từ `ket-qua/v2-du-doan.csv`), và phép đo trên 100 hồ sơ chấm lại chưa làm.
- Kiểm định Lab 10 do cùng nhóm huấn luyện thực hiện nên chưa thay được báo cáo kiểm định độc lập (EV-KD).
- Không thay bằng LLM lọc CV tự động: thử nghiệm Phần B có 2/40 CV đổi kết quả chỉ vì gọi lại.

## 10. Tóm tắt cho ứng viên

Khi bạn nộp hồ sơ lái xe cho CaseCo, một công cụ máy tính hỗ trợ xem hồ sơ của bạn. Công cụ chỉ dùng điểm bài kiểm tra lái xe và luật, số lần vi phạm giao thông, số năm kinh nghiệm lái xe (kể cả việc bạn có khai hay không) và loại xe bạn đăng ký.

Công cụ chỉ đưa ra gợi ý. Nhân viên tuyển dụng mới là người quyết định cuối cùng. Công cụ được học từ các quyết định tuyển dụng trước đây nên có thể sai.

Nếu bạn bị từ chối, bạn được cho biết lý do chính và điều có thể thay đổi kết quả. Bạn có quyền yêu cầu xem xét lại: trả lời thư thông báo hoặc liên hệ Phòng Tuyển dụng tài xế, nói rõ điều bạn cho là chưa đúng và gửi kèm giấy tờ nếu có. CaseCo phản hồi trong 3 ngày làm việc, và một người không tham gia quyết định ban đầu sẽ xem lại hồ sơ trong 5 ngày làm việc.
