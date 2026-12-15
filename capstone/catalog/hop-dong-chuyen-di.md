# Data contract · Bảng dữ liệu chuyến đi (`chuyen_di`)

> Ví dụ hư cấu ở CaseCo. Hợp đồng giữa bên tạo dữ liệu và các bên dùng. Thay đổi hợp đồng là một quyết định: ghi vào `capstone/quyet-dinh/`.

**Bên tạo (owner):** Giám đốc vận hành
**Custodian:** Data Engineering
**Phiên bản:** 1.0
**Ngày hiệu lực:** 2026-12-02

## Schema và ý nghĩa

| Trường | Kiểu | Bắt buộc | Ý nghĩa |
| --- | --- | --- | --- |
| chuyen_id | văn bản | Có | Mã chuyến, duy nhất |
| hanh_khach_id | văn bản | Có | Mã hành khách |
| tai_xe_id | văn bản | | Mã tài xế; trống nếu hủy trước khi có tài xế nhận |
| kenh | văn bản | Có | ung_dung, doi_tac hoặc doanh_nghiep |
| doi_tac_id | văn bản | | Mã đối tác khi kenh là doi_tac |
| trang_thai | văn bản | Có | hoan_thanh hoặc huy |
| dat_luc | thời điểm | Có | Lúc khách đặt, giờ Việt Nam |
| ket_thuc_luc | thời điểm | | Lúc tài xế bấm kết thúc chuyến |
| gia_cuoc_vnd | số nguyên | Có khi chuyến hoàn thành | Giá cước của chuyến, đơn vị đồng Việt Nam (VND); tham chiếu thuật ngữ Giá cước trong glossary. |

## Chất lượng

| Quy tắc | Ngưỡng | Đo bằng |
| --- | --- | --- |
| Chuyến hoàn thành có mã chuyến và thời điểm kết thúc | Ít nhất 99,5% mỗi ngày | Đếm số dòng `trang_thai = 'hoan_thanh'` có `chuyen_id` và `ket_thuc_luc` không rỗng, chia tổng số dòng hoàn thành cùng ngày; báo cáo tỷ lệ phần trăm. |
| Chuyến hoàn thành có giá cước | Ít nhất 99,5% mỗi ngày | Đếm số dòng hoàn thành có `gia_cuoc_vnd` không rỗng, chia tổng số dòng hoàn thành cùng ngày; báo cáo tỷ lệ phần trăm. |
| Mã chuyến không trùng | 100% mã chuyến không rỗng và duy nhất mỗi lần kiểm | So sánh số dòng với số `chuyen_id` khác nhau và đếm mã rỗng. |

## Thay đổi

**Báo trước (ngày):** 14
**Báo qua:** Kênh thông báo dữ liệu của nhóm và email tới người nhận được chỉ định
**Ai duyệt thay đổi:** Giám đốc vận hành

## Bên dùng

| Bên dùng | Dùng vào việc gì | Người nhận thông báo |
| --- | --- | --- |
| Khối Tài chính | Đối soát và phân tích doanh thu chuyến đi | Chuyên viên dữ liệu Tài chính |
| Khối Vận hành | Theo dõi tình trạng và số chuyến | Chuyên viên dữ liệu Vận hành |
| Marketing | Phân tích kênh và nhu cầu đặt xe | Chuyên viên dữ liệu Marketing |
| Nhóm Phân tích kinh doanh | Tổng hợp và duy trì báo cáo | Trưởng nhóm Phân tích kinh doanh |
