# Lineage · Doanh thu theo kênh

> Ví dụ hư cấu ở CaseCo. Owner của lineage này là owner của bảng doanh thu theo kênh (ghi trong `README.md`). Vẽ tay ở Lab 3, rồi so với `lineage-tu-dong.md` do `scripts/lineage.py --ghi` sinh ra.

Mọi tên trong sơ đồ phải có một dòng trong catalog (`README.md`).

```mermaid
flowchart LR
  su_kien_ung_dung --> chuyen_di
  chuyen_di --> stg_chuyen_di
  thanh_toan --> stg_thanh_toan
  stg_chuyen_di --> doanh_thu_theo_kenh
  stg_thanh_toan --> doanh_thu_theo_kenh
  doanh_thu_theo_kenh --> dashboard_doanh_thu
  dashboard_doanh_thu --> phan_bo_ngan_sach
```

| Bước | Bộ dữ liệu | Phép biến đổi | Có thể làm đổi con số? | Đổi thì ai phải được báo |
| --- | --- | --- | --- | --- |
| 1 | `chuyen_di` | Ghi nhận chuyến đã đặt/kết thúc từ nhật ký sự kiện ứng dụng | Không | Không cần báo |
| 2 | `stg_chuyen_di` | Lọc chỉ giữ chuyến đã kết thúc | Không | Không cần báo |
| 3 | `stg_thanh_toan` | Lọc chỉ giữ thanh toán thành công, giữ nguyên cột `don_vi` từ bảng gốc | Có | Trưởng Data Engineering |
| 4 | `doanh_thu_theo_kenh` | Cộng `so_tien` theo ngày và kênh; **không đổi đơn vị** khi `don_vi = nghin_VND`, nên cộng nhầm thành VND và làm doanh thu bị thiếu | **Có — đây là bước gây lỗi 18,9% ở kênh đối tác** | Trưởng Data Engineering, Steward dữ liệu doanh thu |
| 5 | `dashboard_doanh_thu` | Tổng theo tuần và tính % so với tuần trước | Không, chỉ hiển thị lại số đã sai từ bước trước | Không cần báo |
| 6 | `phan_bo_ngan_sach` | Chia % ngân sách Marketing tuần tới theo doanh thu tuần hiện tại | Có, vì kế thừa số sai | Trưởng Marketing, Trưởng khối Tài chính |

## Phân tích tác động

Nếu `thanh_toan` đổi, theo lineage của nhóm, các bộ dữ liệu bị ảnh hưởng (kết quả `python3 scripts/lineage.py --tac-dong thanh_toan`): `stg_thanh_toan`, `doanh_thu_theo_kenh`, `dashboard_doanh_thu`, `phan_bo_ngan_sach`.

Người phải được báo trước: Trưởng Marketing (dùng `phan_bo_ngan_sach` để chia ngân sách), Trưởng nhóm Phân tích kinh doanh, Trưởng khối Tài chính.

## Kết quả của mảng kỹ thuật

- Chạy `tao_du_lieu.py` → `chay_pipeline.py` → `lineage.py --tac-dong thanh_toan` (xem `ngay-03/lab-catalog.md` mục Câu hỏi kỹ thuật để có số liệu đầy đủ).
- Hai kênh có một tuần giảm khoảng 18%: `doanh_nghiep` (−18,4%, tuần 2026-11-16) và `doi_tac` (−18,9%, tuần cuối tháng 11 2026-11-23).
- Mức giảm của `doi_tac` là **lỗi dữ liệu**: 67 dòng trong `thanh_toan.csv` ghi `don_vi = nghin_VND` (toàn bộ thuộc kênh `doi_tac`, 23–29/11/2026) nhưng pipeline cộng `so_tien` như thể là VND, làm thiếu 9.015.975đ doanh thu tuần đó. Nếu sửa đơn vị, doanh thu tuần đó là 43.535.000đ, tức **tăng** 2,3% so với tuần trước, không phải giảm.
- Mức giảm của `doanh_nghiep` là **dao động thật**: không có dòng `don_vi` sai nào trong 717 thanh toán của kênh này.

## So với lineage tự động

> Sau khi chạy `python3 scripts/lineage.py --ghi`, ghi ít nhất một điểm khác giữa sơ đồ vẽ tay ở trên
> và `lineage-tu-dong.md`, và vì sao công cụ không thấy (hoặc vì sao nhóm vẽ sai).

- `lineage.py --ghi` chỉ đọc 5 file SQL trong `du-lieu/sql/`, nên không thấy cạnh `su_kien_ung_dung --> chuyen_di`: bước này nằm ở script `scripts/tao_du_lieu.py`/tầng ứng dụng, không phải một phép biến đổi SQL, nên công cụ không quét ra. Nhóm vẽ thêm cạnh này vì nó vẫn là một bước thật trên đường đi của doanh thu.
- Công cụ cũng không thấy được lỗi đơn vị `don_vi = nghin_VND` ở bước `doanh_thu_theo_kenh`, vì nó chỉ đọc cấu trúc câu lệnh SQL (`SUM(t.so_tien)`) chứ không chạy dữ liệu thật để phát hiện giá trị sai; lỗi này chỉ lộ ra khi chạy pipeline và kiểm tra dữ liệu ở `du-lieu/raw/thanh_toan.csv`.
