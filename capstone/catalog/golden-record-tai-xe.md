# Golden record · Tài xế

> Ví dụ hư cấu ở CaseCo. Ba hệ thống cùng giữ thông tin tài xế: `tai_xe_ung_dung`, `tai_xe_ho_so`, `tai_xe_thanh_toan`. File này ghi quy tắc chọn nguồn (survivorship) cho từng trường.
>
> Nhóm đã xác nhận các quy tắc dưới đây. Ba nguồn hiện có chỉ một nguồn chứa tài khoản nhận tiền; nguồn đối chiếu danh tính không phải nguồn thứ hai chứa giá trị tài khoản.

**Owner của dữ liệu tài xế:** Giám đốc vận hành
**Steward:** Chuyên viên dữ liệu Vận hành

| Trường | Nguồn ưu tiên 1 | Nguồn ưu tiên 2 | Khi hai nguồn mâu thuẫn |
| --- | --- | --- | --- |
| Họ tên | `tai_xe_ho_so` — hồ sơ được kiểm giấy tờ | `tai_xe_ung_dung` — tài xế tự cập nhật | Đối chiếu mã tài xế và chuẩn hóa khác biệt chữ hoa, chữ thường, dấu trước khi so sánh. Nếu vẫn khác, steward đối chiếu giấy tờ và xác nhận với tài xế; giữ giá trị hồ sơ đã xác minh, không tự động ghi đè cho tới khi xác minh xong. |
| Số điện thoại liên lạc | `tai_xe_ung_dung` — tài xế tự cập nhật | `tai_xe_ho_so` — hồ sơ liên hệ | Khi khác nhau, steward xác minh qua kênh liên hệ đã được xác thực và cập nhật sau xác nhận; nếu chưa xác minh được thì giữ trạng thái cần xác minh, không tự động chọn theo ngày cập nhật. |
| Biển số xe | `tai_xe_ho_so` — hồ sơ đã kiểm giấy tờ | `tai_xe_ung_dung` — thông tin tài xế cập nhật | Chuẩn hóa khoảng trắng và chữ hoa trước khi so sánh. Nếu vẫn khác, steward kiểm giấy tờ xe và xác nhận thay đổi; giữ giá trị hồ sơ đã xác minh cho tới khi có bằng chứng cập nhật. |
| Tài khoản nhận tiền | `tai_xe_thanh_toan` — nguồn duy nhất có trường tài khoản | `tai_xe_ho_so` — chỉ đối chiếu danh tính, không có trường tài khoản | Không thể so hai giá trị tài khoản từ các file hiện có. Nếu tài khoản thiếu, thay đổi hoặc có nghi vấn, tạm dừng sử dụng để chi trả và yêu cầu xác minh danh tính, tài khoản qua quy trình được phê duyệt; không tự động suy ra hoặc thay bằng dữ liệu hồ sơ. |

## Bản ghi trùng

Ứng dụng tài xế có các mã kết thúc bằng `-B`: cùng một người đăng ký hai lần. Quy tắc gộp của nhóm:

- Phát hiện ứng viên trùng: mã ứng dụng kết thúc bằng `-B` và có mã gốc sau khi bỏ hậu tố; đối chiếu mã, họ tên, số điện thoại và biển số sau chuẩn hóa. Hậu tố hoặc một trường trùng riêng lẻ không đủ để tự động gộp.
- Steward đối chiếu với hồ sơ đã xác minh và tài xế khi cần. Nếu chưa xác nhận là cùng người, giữ hai bản ghi và ghi nhận để xử lý; không gộp tự động.
- Sau khi Giám đốc vận hành duyệt, giữ mã gốc làm mã chính, lưu ánh xạ từ mã `-B` sang mã chính và nhật ký quyết định; đánh dấu mã `-B` đã gộp thay vì xóa lịch sử.
- Các chuyến cũ tiếp tục giữ mã đã ghi ban đầu và được liên kết với mã chính qua bảng ánh xạ khi tra cứu hoặc báo cáo; kiểm tra tổng số chuyến trước và sau khi áp dụng ánh xạ.

## Bằng chứng và giới hạn

- Trong dữ liệu giả lập hiện có, cả 5 mã `-B` trong ứng dụng đều có mã gốc tương ứng; họ tên, số điện thoại và biển số trùng với bản ghi gốc tương ứng. Đây là kết quả đối chiếu dữ liệu, không thay thế phê duyệt quy tắc gộp.
- Với `TX0023`, các nguồn có khác biệt ở họ tên, số điện thoại và biển số; cần phân biệt khác biệt định dạng với khác biệt giá trị khi steward kiểm tra.
- Đối với tài khoản nhận tiền, nhóm sử dụng nguồn tài khoản hiện có và đối chiếu danh tính; không coi hồ sơ danh tính là một bản sao tài khoản.
