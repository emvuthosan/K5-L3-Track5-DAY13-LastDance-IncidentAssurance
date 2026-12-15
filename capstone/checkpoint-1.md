# Checkpoint 1 · Data Governance Charter · Nhóm FTS4

> Phiếu tự kiểm trước khi nộp Checkpoint 1 (20% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng trong fork của nhóm
> (fork Ngày 2, 3, 4 hoặc 5) và một câu nhóm tự đánh giá. Không còn ô "…" trước khi chạy `python3 -m labkit --checkpoint-1`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Vai trò và RACI (Ngày 2) | [Lab Ngày 2 — lab-hoi-dong.md](https://github.com/aialphaproduct/K5-L3-Track5-DAY02-MRX-GovernanceCouncil/blob/main/ngay-02/lab-hoi-dong.md), chép vào `capstone/van-hanh/charter-v0.md` mục Vai trò | Đủ 5 quyết định, mỗi quyết định một A là chức danh, nhưng nguồn ghi tên "Nhóm 3" nên nhóm chưa xác nhận đây có phải bản chính thức dùng cho bài Checkpoint 1 của nhóm mình không. |
| Glossary và catalog (Ngày 3) | [Charter Ngày 3](https://github.com/emvuthosan/K5-L3-Track5-DAY03-FTS4-MetadataCatalog/blob/main/capstone/van-hanh/charter-v0.md), [Catalog README](https://github.com/emvuthosan/K5-L3-Track5-DAY03-FTS4-MetadataCatalog/blob/main/capstone/catalog/README.md) | Catalog đủ 11/11 dòng có owner, mô tả đã duyệt và cột dữ liệu cá nhân; owner là chức danh nghiệp vụ, tách bạch với steward/custodian. |
| Quy tắc chất lượng, SLA, lineage cột (Ngày 4) | [Charter Ngày 4](https://github.com/kienHD03/K5-L3-Track5-DAY04-2A202603636-HoangDangKien-DataQuality/blob/main/capstone/van-hanh/charter-v0.md) | Đủ 15 quy tắc theo CDE, SLA ba mức, lineage cột chỉ rõ cạnh nguy hiểm nhất; nguồn ghi "Cá nhân (kế thừa FTS4)" nên nhóm cũng cần xác nhận như mục RACI ở trên. |
| Phân loại trường (Ngày 5) | [ngay-05/phan-loai-truong.csv](../../ngay-05/phan-loai-truong.csv) | Đủ 20 trường, mọi trường nhạy cảm có căn cứ điều khoản cụ thể; một số căn cứ còn ghi "chờ Pháp chế xác nhận" (xem cột `can_cu`). |
| Ma trận truy cập (Ngày 5) | [ngay-05/ma-tran-truy-cap.csv](../../ngay-05/ma-tran-truy-cap.csv), kết quả tại [ngay-05/lab-5.md](../../ngay-05/lab-5.md) Chặng 3 | Mặc định từ chối, có điều kiện ABAC (`co_ticket;trong_ca`) cho lớp Hạn chế, cả 10 yêu cầu được nhóm xem lại và đồng ý với kết quả máy in. |
| Lịch lưu giữ (Ngày 5) | [ngay-05/lich-luu-giu.csv](../../ngay-05/lich-luu-giu.csv), kết quả tại [ngay-05/lab-5.md](../../ngay-05/lab-5.md) Chặng 4 | Đủ 10 tập, ba tập có sàn luật vận tải không ngắn hơn sàn, giữ pháp lý được tôn trọng; nhiều tập không có sàn luật vẫn đang chờ Pháp chế xác nhận thời hạn. |

## Soát chéo owner

Cùng một CDE phải có cùng owner ở mọi nơi. Ghi owner nhóm dùng cho ba CDE ở từng file.

| CDE | RACI (Ngày 2) | Catalog (Ngày 3) | owners.md (Ngày 4) | phan-loai-truong.csv (Ngày 5) | Khớp? |
|---|---|---|---|---|---|
| gia_cuoc_vnd | Không có dòng RACI nêu đích danh trường này; quyết định gần nhất là "Đổi hệ số cước theo tuyến", A = Trưởng khối Vận hành | Giám đốc vận hành (CDE của bảng `chuyen_di`) | Giám đốc vận hành (owner nhóm CDE `chuyen_di`, gồm `gia_cuoc_vnd`) | Giám đốc vận hành (`chuyen_di,gia_cuoc_vnd`) | Một phần — Catalog/owners.md/Day5 khớp (Giám đốc vận hành); RACI chỉ có quyết định liên quan gần đúng (Trưởng khối Vận hành), nhóm cần xác nhận đây có cùng một chức danh không. |
| trang_thai | Không có dòng RACI nêu đích danh trường này | Giám đốc vận hành (CDE của bảng `chuyen_di`) | Giám đốc vận hành (owner nhóm CDE `chuyen_di`, gồm `trang_thai`) | Không xuất hiện — Ngày 5 chỉ phân loại trường mang dữ liệu cá nhân, `trang_thai` (trạng thái chuyến) không phải dữ liệu cá nhân nên không có dòng | Một phần — Catalog và owners.md khớp (Giám đốc vận hành); RACI và Day5 không có dòng để đối chiếu trực tiếp. |
| tai_xe_id / hồ sơ tài xế | Không có dòng RACI nêu đích danh trường này | Giám đốc vận hành (ba bảng `tai_xe_ung_dung`, `tai_xe_ho_so`, `tai_xe_thanh_toan`) | Giám đốc vận hành (owner nhóm CDE `chuyen_di.tai_xe_id`) | Giám đốc vận hành (mọi dòng bảng `tai_xe` trong `phan-loai-truong.csv`: `so_cccd`, `anh_cccd`, `anh_khuon_mat`, `bien_so_xe`, `so_tai_khoan_ngan_hang`, `khai_bao_suc_khoe`, `diem_danh_gia`) | Một phần — Catalog/owners.md/Day5 khớp (Giám đốc vận hành); RACI không có dòng tương ứng. |

## Điểm yếu nhất nhóm tự thấy

Mục Vai trò và mục Lineage/chất lượng dữ liệu được chép từ hai fork cá nhân/nhóm khác (Ngày 2 ghi "Nhóm 3", Ngày 4 ghi "Cá nhân, kế thừa FTS4") theo đúng đường dẫn trong kế hoạch phân công, nhưng cả nhóm chưa họp để xác nhận đây có phải nguồn chính thức dùng cho Charter của nhóm mình không — đây là lỗ hổng lớn nhất về tính nhất quán owner, vì không có quyết định RACI nào của Ngày 2 nêu đích danh ba CDE `gia_cuoc_vnd`, `trang_thai`, `tai_xe_id`, nên phần "soát chéo owner" ở trên chỉ khớp được ba trên bốn nguồn. Cách sửa: nhóm xác nhận lại nguồn Ngày 2/4 trong buổi học tiếp theo (hoặc tự làm lại RACI Ngày 12), đồng thời bổ sung các quyết định RACI nêu rõ từng CDE `chuyen_di` để đối chiếu đầy đủ bốn nguồn.
