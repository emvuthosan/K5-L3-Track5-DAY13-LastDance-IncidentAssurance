# Catalog dữ liệu CaseCo

> Ví dụ hư cấu ở CaseCo. Owner của file này: steward dữ liệu. Bắt đầu ở Lab 3 (Ngày 3), cập nhật suốt khóa.

Catalog trả lời: có dữ liệu gì, ở đâu, của ai, nghĩa là gì. Lineage nằm ở các file `lineage-*.md` cùng thư mục.

Quy tắc, kiểm tra tự động sẽ báo lỗi nếu sai:

- Owner là **một chức danh**, không phải một đơn vị. IT và Data Engineering là custodian, không làm owner.
- Cột “Dữ liệu cá nhân” ghi **Có** hoặc **Không**.
- Mỗi bộ dữ liệu xuất hiện trong một sơ đồ lineage phải có một dòng ở đây.
- Mô tả do AI viết mà chưa ai duyệt: mở đầu bằng `[AI, chưa duyệt]`. Dòng đó chưa được tính là đã có mô tả.

| Bộ dữ liệu | Mô tả | Owner | Steward | Custodian | Dữ liệu cá nhân | CDE | Nguồn tạo ra |
| --- | --- | --- | --- | --- | --- | --- | --- |
| su_kien_ung_dung | Ghi lại các sự kiện của chuyến đi trên ứng dụng; mỗi bản ghi gồm mã chuyến, mã sự kiện, loại sự kiện và thời điểm xảy ra. Khi có cả sự kiện đặt và kết thúc của cùng chuyen_id, có thể tính thời gian từ lúc đặt đến lúc kết thúc. | Giám đốc vận hành | Chuyên viên dữ liệu Vận hành | IT | Có | chuyen_id | Ứng dụng đặt xe |
| chuyen_di | Bảng chuyến đi từ ứng dụng, gồm mã chuyến, mã hành khách, mã tài xế, kênh, trạng thái, thời gian và giá cước. | Giám đốc vận hành | Chuyên viên dữ liệu Vận hành | Data Engineering | Có | chuyen_id, trang_thai, kenh, ket_thuc_luc, gia_cuoc_vnd | Ứng dụng đặt xe |
| thanh_toan | Bảng thanh toán gồm mã thanh toán, mã chuyến, đối tác, số tiền, đơn vị, trạng thái và thời điểm thanh toán hoặc hoàn tiền. | Giám đốc tài chính | Chuyên viên dữ liệu Tài chính | IT | Có | thanh_toan_id, chuyen_id, so_tien, don_vi, trang_thai | Hệ thống thanh toán |
| stg_chuyen_di | Bảng trung gian lấy các chuyến có trạng thái hoàn thành từ chuyen_di, giữ các trường phục vụ xử lý tiếp theo. | Giám đốc vận hành | Chuyên viên dữ liệu Vận hành | Data Engineering | Có | chuyen_id, kenh, ket_thuc_luc, gia_cuoc_vnd | du-lieu/sql/01_stg_chuyen_di.sql |
| stg_thanh_toan | Bảng trung gian lấy các thanh toán có trạng thái thành công từ thanh_toan, giữ các trường phục vụ xử lý tiếp theo. | Giám đốc tài chính | Chuyên viên dữ liệu Tài chính | Data Engineering | Có | thanh_toan_id, chuyen_id, so_tien, don_vi | du-lieu/sql/02_stg_thanh_toan.sql |
| doanh_thu_theo_kenh | Bảng tổng hợp theo ngày kết thúc và kênh, tính số chuyến và tổng số tiền từ dữ liệu chuyến đi và thanh toán trung gian. | Giám đốc tài chính | Chuyên viên dữ liệu Tài chính | Data Engineering | Không | ngay, kenh, so_chuyen, doanh_thu_vnd | du-lieu/sql/03_doanh_thu_theo_kenh.sql |
| dashboard_doanh_thu | Bảng dashboard tổng hợp số chuyến và doanh thu theo tuần, kênh và tỷ lệ thay đổi so với tuần trước. | Giám đốc tài chính | Chuyên viên dữ liệu Tài chính | Nhóm Phân tích kinh doanh | Không | tuan_bat_dau, kenh, doanh_thu_vnd, thay_doi_pct | du-lieu/sql/04_dashboard_doanh_thu.sql |
| phan_bo_ngan_sach | Bảng tính tỷ lệ phân bổ ngân sách theo doanh thu từng kênh trong tuần gần nhất của dashboard. | Giám đốc marketing | Chuyên viên dữ liệu Marketing | Data Engineering | Không | tuan_bat_dau, kenh, doanh_thu_vnd, ty_le_ngan_sach_pct | du-lieu/sql/05_phan_bo_ngan_sach.sql |
| tai_xe_ung_dung | Thông tin tài xế do tài xế cập nhật trên ứng dụng, gồm mã tài xế, họ tên, số điện thoại, biển số và thời điểm cập nhật. | Giám đốc vận hành | Chuyên viên dữ liệu Vận hành | IT | Có | tai_xe_id, ho_ten, sdt, bien_so, cap_nhat | Ứng dụng tài xế |
| tai_xe_ho_so | Hồ sơ tài xế do nhóm Quản lý tài xế cập nhật sau khi kiểm giấy tờ, gồm mã tài xế, họ tên, số điện thoại, biển số và thời điểm cập nhật. | Giám đốc vận hành | Chuyên viên dữ liệu Vận hành | IT | Có | tai_xe_id, ho_ten, sdt, bien_so, cap_nhat | Nhóm Quản lý tài xế |
| tai_xe_thanh_toan | Thông tin tài xế trong hệ thống thanh toán, gồm mã tài xế, họ tên, số điện thoại, tài khoản nhận tiền và thời điểm cập nhật. | Giám đốc vận hành | Chuyên viên dữ liệu Vận hành | IT | Có | tai_xe_id, ho_ten, tai_khoan_nhan_tien, cap_nhat | Hệ thống thanh toán |

Cột CDE: ghi tên các cột là phần tử dữ liệu trọng yếu (sai thì ảnh hưởng lớn, hoặc vào báo cáo quan trọng), ví dụ `gia_cuoc_vnd`.

> Nhóm xác nhận tám dòng doanh thu; khi cập nhật RACI hoặc bối cảnh sử dụng, cần rà soát lại vai trò, phân loại dữ liệu cá nhân và CDE, bao gồm khả năng nhận diện lại từ dữ liệu tổng hợp.

> Đối chiếu [thuật ngữ nghiệp vụ](../thuat-ngu.md): định nghĩa doanh thu và tỷ lệ ngân sách là quy tắc nghiệp vụ của nhóm; cần đối chiếu với SQL thực tế trước khi dùng kết quả, nhất là các điều kiện xử lý và loại trừ. Chức danh steward ở đây dùng cùng cách gọi với glossary; nhóm xác nhận phạm vi phụ trách từng bộ dữ liệu.

> Ba dòng tài xế: phân công owner, steward, custodian và CDE là phương án theo phạm vi vận hành, cần đối chiếu với RACI và quy tắc golden record khi nhóm hoàn thành.
