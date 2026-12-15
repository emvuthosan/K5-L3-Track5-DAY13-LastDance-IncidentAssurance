# Lộ trình 12 tháng · bản nhóm LastDance

> Bảng việc theo quý ở `capstone/van-hanh/lo-trinh.csv`. Mức trưởng thành theo thang 1 tới 5 của Ngày 2.

- Mức trưởng thành hiện tại (1 tới 5): 3 (điểm trung bình 2,83 của sáu chiều trong `muc-truong-thanh.md`: Vai trò 3, Cơ quan và quyết định 3, Chính sách 2, Metadata 4, Chất lượng dữ liệu 3, Bảo vệ dữ liệu cá nhân 2; làm tròn lên 3 nhưng hai chiều còn ở 2, và sự cố Trợ lý CaseCo cho thấy kiểm soát thay đổi trên sản xuất chưa có)
- Mức mục tiêu sau 12 tháng: 4 (điểm trung bình từ 3,5 trở lên, không chiều nào dưới 3, hai chiều Chính sách và Bảo vệ dữ liệu cá nhân phải lên ít nhất 3; tăng đúng một bậc)
- Bằng chứng cho mức hiện tại: `capstone/van-hanh/muc-truong-thanh.md` (điểm từng chiều và đường dẫn bằng chứng), `ngay-13/lab-13.md` và `du-lieu/nhat-ky-thay-doi.csv` dòng TD-07 (thay đổi sản xuất không người duyệt, không kiểm thử lại, tồn tại 47 giờ), `ket-qua/luot-lo.csv` (12 lượt lộ), `capstone/khung-ai/xep-loai-rui-ro.csv` (7 hệ thống, 3 hệ thống EU xếp CAO)
- Ba việc nhóm chủ động KHÔNG làm trong 12 tháng này, và vì sao:
  1. Không xin chứng nhận ISO/IEC 42001. Dùng làm khung tổ chức việc và lưu bằng chứng; chứng nhận cần hệ thống chạy ổn ít nhất vài chu kỳ đánh giá nội bộ, mà năm đầu CaseCo còn phải khóa cổng thay đổi và siết hợp đồng, nên chứng nhận để sang năm sau.
  2. Không thay NovaLM bằng mô hình tự vận hành. Nguyên nhân sự cố nằm ở quy trình thay đổi và truy xuất theo quyền của CaseCo, không phải ở việc thuê mô hình; thay mô hình không sửa được điều đó. Cách xử lý là siết hợp đồng và theo dõi các điểm KHONG_RO trong ML-BOM.
  3. Không mở rộng sổ đăng ký sang các công cụ AI tự phát (như bản web miễn phí, trình dịch trực tuyến, ghi biên bản dùng thử). Chúng đang ở trạng thái tạm dừng và không chạm hồ sơ khách; việc ưu tiên là ba hệ thống EU xếp CAO (A05, A08, A10) và Trợ lý CaseCo (A06). Rà lại ở Q1 năm sau.
