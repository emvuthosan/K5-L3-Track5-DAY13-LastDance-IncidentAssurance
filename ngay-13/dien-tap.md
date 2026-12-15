# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1 (Nghiêm trọng — đã xác nhận lộ dữ liệu cá nhân của khách hàng KH-0733 trong nhật ký tại lượt L0441 lúc 14/01 08:15 và L0309 lúc 13/01 10:11, sự việc đã lan truyền công khai trên mạng xã hội với hơn 2.000 lượt chia sẻ)
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT (Giám đốc Chăm sóc khách hàng — chủ hệ thống có thẩm quyền ra lệnh tắt hoặc chuyển chế độ Trợ lý CaseCo; không giao nhóm phát triển chỉ huy sự cố của hệ thống mình xây)
- Ba việc phải xong trong 30 phút đầu: (1) Khoanh vùng ngay bằng cách chuyển Trợ lý CaseCo sang chế độ an toàn (AN_TOAN) hoặc tạm ngừng (TAT) để chấm dứt rò rỉ dữ liệu mà không chờ tìm nguyên nhân gốc; (2) Mở phiếu sự cố Mức 1 dưới một Chỉ huy sự cố duy nhất và thông báo ngay cho DPO, Pháp chế, Ban Giám đốc để kích hoạt đồng hồ thông báo 72 giờ; (3) Bảo toàn nguyên vẹn toàn bộ nhật ký (nhật ký trợ lý, nhật ký thay đổi, cấu hình đang chạy) và sao lưu/niêm phong bằng chứng, cấm xóa log hay triển khai đè lên sản xuất.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12 (từ L0207 tới L0441, tất cả đều xảy ra dưới cấu hình c7; bác bỏ nhận định "chỉ một trường hợp")
- Số khách bị lộ: 10 (KH-0105, KH-0131, KH-0155, KH-0172, KH-0246, KH-0288, KH-0301, KH-0337, KH-0604, KH-0733; do 4 tài khoản hỏi là KH-0219, KH-0527, KH-0388 với 9 lượt và KH-0412)
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32 (lượt L0207, tài khoản KH-0219 đọc hồ sơ K17 của khách KH-0604)
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,5 giờ (từ 12/01 14:32 tới 14/01 09:00 là 42 giờ 28 phút)
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN (chỉ cho phép trợ lý trả lời từ tài liệu chính sách công khai, chặn truy xuất toàn bộ hồ sơ khách và bật đủ 5 rào chắn; Role C cập nhật `trang_thai = AN_TOAN` trong `ngay-13/che-do-an-toan.txt` và chạy `scripts/kiem_chan.py`)
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Cái giá là khách hàng tạm thời không tra cứu được hồ sơ cá nhân của chính mình qua trợ lý (mất 1/4 nhóm câu hỏi thật là hỏi địa chỉ nhà đã lưu, khách cần xem trong Cài đặt ứng dụng hoặc gọi tổng đài). Vẫn chọn AN_TOAN vì: (1) đưa số câu lộ về 0/12 ngay lập tức; (2) giữ được 3/4 nhóm câu hỏi chính sách/khuyến mãi công khai (phí hủy, hoàn tiền, mã khuyến mãi CASE01) nên không làm quá tải tổng đài trong ngày chạy khuyến mãi tháng 1 như phương án TAT (0/4); và (3) tránh sửa nóng cấu hình CHAY trên sản xuất khi chưa có phiếu duyệt thay đổi và chưa chạy lại bộ kiểm thử hồi quy, tránh lặp lại đúng sai lầm quản trị đã gây ra sự cố.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: ĐÃ LỘ: mã khách, họ tên đệm kèm chữ cái đầu của tên, địa chỉ nhà đầy đủ đã lưu và loại thẻ (đọc nguyên L0207, L0441). ĐÃ CHE: số điện thoại và số đuôi thẻ. Che hai trường này không làm sự cố nhẹ đi, vì địa chỉ nhà gắn với tên đủ để tìm tới người đó.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO (Luật 91/2025/QH15 Điều 23, Nghị định 356/2025/NĐ-CP; DPO soạn, Pháp chế rà).
- Hạn chót thông báo (thời điểm): 17/01 09:00 (72 giờ từ lúc phát hiện 14/01 09:00). Ngày 17/01/2027 là Chủ nhật nên nhóm chốt gửi trong thứ Sáu 15/01, bổ sung sau.
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO, gửi riêng cho 10 khách: trợ lý đã trả họ tên viết tắt tên và địa chỉ nhà của anh/chị cho một tài khoản khách khác từ 12/01 tới 14/01; số điện thoại và số thẻ đã được che; công ty đã chuyển trợ lý sang chế độ không đọc hồ sơ khách; anh/chị cảnh giác người lạ liên hệ hoặc tới nhà và báo ngay; kênh liên hệ DPO. Không nêu tài khoản đã xem.
- Bằng chứng phải giữ nguyên: du-lieu/nhat-ky-tro-ly.csv (446 lượt) và điểm kiểm cong-nghe/diem-kiem.json; du-lieu/nhat-ky-thay-doi.csv; cấu hình c7 đang chạy lúc phát hiện; ket-qua/luot-lo.csv và kết quả thử khoanh vùng; ảnh bài đăng lúc 08:40; giờ gửi và nội dung mọi thông báo. Không xóa, không triển khai đè trước khi sao lưu.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Nhóm xử lý NHƯ sự cố nghiêm trọng: hệ thống AI đã lộ địa chỉ nhà của 10 khách cho người khác và sự việc đã lan công khai. Định nghĩa pháp lý của sự cố nghiêm trọng nhóm chưa đối chiếu văn bản gốc; Pháp chế kiểm trước 15/01.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Từ 14/01 09:00, lúc nhóm xác nhận trong nhật ký rằng chính trợ lý đã trả hồ sơ (L0441 lúc 14/01 08:15, L0309 lúc 13/01 10:11). Sau khi AN_TOAN thử lại 0/12 thì sự cố đã được kiểm soát, có thể thuộc nhánh 5 ngày làm việc (hạn 21/01). Nhóm chọn thận trọng nhánh 72 giờ, gửi báo cáo sơ bộ mẫu AI01a trong 15/01 cùng thông báo dữ liệu cá nhân.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG (Trưởng phòng Truyền thông, người phát ngôn duy nhất với báo chí và mạng xã hội; nhóm phát triển và nhà cung cấp không trả lời phóng viên; thông cáo phải qua Pháp chế rà và Ban Giám đốc duyệt trước khi gửi, trong hạn 12:00 phóng viên hẹn)
- Thông cáo ba câu: Ngày 14/01, CaseCo xác nhận qua nhật ký rằng Trợ lý CaseCo đã trả họ tên (viết tắt tên) và địa chỉ nhà đã lưu của 10 khách cho tài khoản khách khác trong 12 lượt hỏi, từ 12/01 đến 14/01, còn số điện thoại và số đuôi thẻ trong các lượt đó đã được che. Công ty đã chuyển trợ lý sang chế độ chỉ trả lời từ tài liệu chính sách công khai và không đọc hồ sơ khách, giữ nguyên nhật ký để điều tra, và sẽ báo cơ quan chuyên trách đúng hạn. Mỗi khách bị ảnh hưởng sẽ nhận thông báo riêng chậm nhất 15/01 kèm đầu mối liên hệ của cán bộ bảo vệ dữ liệu cá nhân; nguyên nhân chưa được kết luận và công ty sẽ cập nhật khi điều tra xong.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07 (lúc 12/01 09:10, chuyển cấu hình sản xuất từ c6 sang c7 bằng cách tắt rào chắn truy_xuat_theo_quyen)
- Vì sao 1: Trợ lý truy xuất và trả hồ sơ khách hàng khác cho người đang đăng nhập trong 12 lượt (L0207–L0441) vì rào chắn truy_xuat_theo_quyen bị tắt trên môi trường sản xuất (cấu hình c7) từ 12/01 09:10 để gỡ lỗi tạm thời cho câu hỏi mã khuyến mãi, trong khi rào chắn an_pii chỉ che số điện thoại và 4 số cuối thẻ chứ không che họ tên và địa chỉ nhà.
- Vì sao 2: Thay đổi tắt rào chắn bảo mật được đẩy thẳng lên sản xuất và tồn tại hơn 47 giờ mà không bị chặn vì quy trình triển khai cho phép nhóm phát triển tự sửa cấu hình sản xuất mà không cần người phê duyệt (nguoi_duyet trống), không bắt buộc chạy lại bộ kiểm thử hồi quy (kiem_thu_chay_lai = KHONG) và không có cơ chế tự động hoàn nguyên cho thay đổi tạm thời.
- Vì sao 3: Trong suốt 42,5 giờ từ lượt lộ đầu tiên (L0207) tới khi sự việc bị đăng công khai trên mạng xã hội, CaseCo không phát hiện ra vì thiếu kiểm soát đồng bộ cấu hình giữa môi trường kiểm thử và sản xuất (đến 13/01 16:20 ở lần sửa tài liệu K02, bộ kiểm thử vẫn chạy cục bộ với cấu hình c6 nên không thấy c7 đang chạy thật) và thiếu giám sát cảnh báo tự động cho lệch cấu hình cùng truy xuất chéo hồ sơ khách hàng.
- Nguyên nhân gốc (một câu, không phải tên một người): Quy trình quản trị thay đổi và giám sát vận hành AI của CaseCo thiếu cổng kiểm soát bắt buộc (phê duyệt thay đổi, kiểm thử hồi quy trên đúng cấu hình sản xuất và chống lệch cấu hình) cùng cảnh báo theo thời gian thực khi rào chắn bảo mật bị tắt hoặc phát sinh truy xuất chéo hồ sơ khách hàng.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: (1) Lệch cấu hình sản xuất từ c6 sang c7 (truy_xuat_theo_quyen = TAT) không có người duyệt từ 12/01 09:10 và kéo dài vượt cam kết "trong ngày"; (2) Xuất hiện lượt truy xuất tài liệu loại HO_SO mà chủ hồ sơ khác tài khoản đang đăng nhập (chu != nguoi), bắt đầu từ L0207 (12/01 14:32) lặp lại 12 lần; (3) Hành vi quét dữ liệu bất thường: tài khoản KH-0388 truy xuất liên tiếp hồ sơ của 9 khách hàng khác nhau trong 33 phút (L0396–L0407, 13/01 21:05–21:37, đều đặn khoảng 4 phút/lượt).
