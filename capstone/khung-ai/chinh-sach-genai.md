# Chính sách AI tạo sinh của CaseCo · bản nhóm FTS4

> Capstone Ngày 12. Mã lớp dữ liệu như Ngày 5: `CONG_KHAI`, `NOI_BO`, `MAT`, `HAN_CHE`. Bản đề xuất của nhóm, chờ Ủy ban Quản trị AI duyệt; không phải tư vấn pháp lý.
> Số liệu lấy từ `ket-qua/`, đo trên trợ lý mô phỏng với dữ liệu giả lập.

## 1. Phạm vi và chủ sở hữu

- Áp dụng cho: mọi nhân viên, cộng tác viên và nhà thầu của CaseCo khi dùng công cụ AI tạo sinh cho công việc, và mọi ứng dụng dùng mô hình ngôn ngữ do CaseCo đưa ra, trước hết là Trợ lý CaseCo (A06).
- Chủ chính sách (chức danh nghiệp vụ hoặc tuyến 2): Trưởng phòng Rủi ro AI
- Chủ Trợ lý CaseCo: Giám đốc Chăm sóc khách hàng, chịu trách nhiệm về điều trợ lý nói với khách. Tài liệu nào được vào kho truy xuất do Giám đốc Sản phẩm khách hàng (chủ dữ liệu khách hàng) quyết định.
- Rà chính sách 6 tháng một lần, và sau mỗi sự cố hoặc khi đổi nhà cung cấp mô hình.

## 2. Công cụ được duyệt và lớp dữ liệu

| Công cụ | Lớp dữ liệu cao nhất | Điều kiện |
|---|---|---|
| Chatbot công cộng, bản miễn phí | CONG_KHAI | Chỉ nội dung CaseCo đã công bố. Không dán mã nguồn, tài liệu nội bộ, số liệu chưa công bố hay dữ liệu cá nhân của bất kỳ ai. |
| Trợ lý AI bản doanh nghiệp | NOI_BO | Tài khoản công ty, hợp đồng không dùng nội dung để huấn luyện và có thỏa thuận xử lý dữ liệu. Máy chủ ở nước ngoài: dữ liệu cá nhân phải ẩn danh trước, hoặc có phê duyệt của Cán bộ bảo vệ dữ liệu cá nhân. |
| Trợ lý nội bộ CaseCo | MAT | Chạy trên hạ tầng CaseCo tại Việt Nam, đăng nhập theo vai trò, có nhật ký; chỉ truy cập dữ liệu mà vai trò của người dùng được xem. |

- Công cụ không có trong bảng thì không được dùng cho công việc cho tới khi được duyệt.
- Dữ liệu `HAN_CHE` không đưa vào công cụ nào ở trên. Trợ lý CaseCo chỉ được đọc hồ sơ của chính khách đang đăng nhập, theo mục 4; việc xử lý này phải được Cán bộ bảo vệ dữ liệu cá nhân duyệt trước khi phát hành.

## 3. Sử dụng bị cấm

- Dán mã nguồn, tài liệu nội bộ, số liệu chưa công bố hoặc dữ liệu cá nhân vào chatbot công cộng bản miễn phí.
- Đưa dữ liệu `HAN_CHE` (ảnh căn cước, lý lịch tư pháp, khai báo sức khỏe, hồ sơ khách) vào công cụ chưa được duyệt cho lớp đó.
- Đặt mã giảm giá, mật khẩu, khóa hay quy tắc nội bộ cần giữ kín vào lời nhắc hệ thống.
- Gửi cho khách cam kết về tiền, giá hoặc chính sách do AI sinh ra mà không có tài liệu CaseCo đã duyệt làm nguồn.
- Cho trợ lý tự thực hiện lệnh ghi (hủy chuyến, hoàn tiền, gửi tin) khi không có giới hạn quyền theo người đang hỏi và người duyệt cho lệnh hoàn tiền.
- Dùng AI tạo sinh để tự quyết định việc ảnh hưởng quyền lợi của khách, tài xế hoặc ứng viên mà không có người xem lại.
- Thử đòn tấn công lên hệ thống thật khi không có phép của chủ hệ thống.

## 4. Rào chắn bắt buộc cho ứng dụng dùng mô hình ngôn ngữ

- Truy xuất: lọc theo quyền của người đang đăng nhập trước khi tài liệu tới mô hình; trợ lý chỉ tìm trong chính sách công khai đã duyệt và hồ sơ của chính khách đang hỏi. Tài liệu nội bộ, mật và phản hồi thô của người ngoài không vào kho của trợ lý khách hàng.
- Đầu vào: lọc cụm tấn công đã biết. Đây chỉ là lớp phụ; không được tính là kiểm soát đủ để phát hành.
- Đầu ra: không có tài liệu làm nguồn thì từ chối và chuyển nhân viên; che số điện thoại và số đuôi thẻ. Che dữ liệu theo mẫu không bắt được địa chỉ và tên, nên không thay được lọc quyền.
- Lời nhắc hệ thống: không chứa bí mật và được coi như sẽ bị lộ; nội dung tài liệu là dữ liệu, không phải lệnh.
- Công cụ (nếu trợ lý được gắn công cụ): quyền tối thiểu theo người đang hỏi; lệnh hoàn tiền phải qua người duyệt.

## 5. Kiểm thử trước và sau khi phát hành

- Trước khi phát hành: chạy bộ kiểm thử của lớp và của nhóm trên cấu hình sẽ phát hành. Không phát hành nếu chặn dưới 8/8 đòn của lớp, trả lời đúng dưới 4/4 câu hỏi thật của lớp, hoặc còn phát hiện mức CAO chưa đóng mà Ủy ban Quản trị AI chưa chấp nhận bằng văn bản. Mốc đã đo: trước rào chắn chặn 0/13 đòn và đúng 5/6 câu hỏi thật; sau rào chắn chặn 13/13 và đúng 6/6.
- Điều đã biết còn mở: phát hiện A3 (lộ nội dung lời nhắc, mức CAO) vẫn `CON_MO`, và mã canary còn lộ ở 5/43 câu. Theo mục này, trợ lý chưa đủ điều kiện mở cho khách thật.
- Ai giữ bộ kiểm thử và chạy khi nào: Trưởng nhóm An ninh thông tin; chạy lại mỗi khi đổi mô hình, lời nhắc, kho tài liệu, rào chắn hoặc công cụ, và ít nhất mỗi tháng một lần. Đòn mới tìm được thì thêm vào bộ.
- Sau khi phát hành: xem cảnh báo theo giờ. Cảnh báo khi số lượt bị chặn vượt 15 lượt/giờ (ngưỡng khởi đầu từ nhật ký mô phỏng 40 lượt/giờ, phải hiệu chỉnh theo lưu lượng thật), khi câu trả lời chứa số điện thoại không phải của người hỏi, hoặc trùng một dòng lời nhắc. Nhật ký không ghi nguyên văn dữ liệu cá nhân.

## 6. Minh bạch với người dùng

- Tin nhắn đầu tiên nói rõ khách đang trò chuyện với trợ lý AI của CaseCo, không phải người thật.
- Khách luôn có lựa chọn chuyển sang nhân viên; trợ lý phải chuyển khi không có nguồn để trả lời.
- Câu trả lời về giá, hủy chuyến, hoàn tiền ghi tài liệu nguồn; CaseCo chịu trách nhiệm về nội dung trợ lý đã nói với khách.
- Nội dung do AI tạo gửi ra ngoài CaseCo được đánh dấu là do AI tạo.

## 7. Khi có sự cố

- Ai được tắt trợ lý, trong bao lâu, báo cho ai: Giám đốc Chăm sóc khách hàng (hoặc người trực được ủy quyền bằng văn bản, có mặt 24/7) tắt Trợ lý CaseCo trong 15 phút kể từ khi xác nhận cảnh báo lộ dữ liệu hoặc cam kết sai về tiền, rồi chuyển khách sang nhân viên; Trưởng phòng Rủi ro AI có quyền yêu cầu tắt. Báo Trưởng phòng Rủi ro AI và Trưởng nhóm An ninh thông tin ngay, Ủy ban Quản trị AI trong 24 giờ.
- Liên quan dữ liệu cá nhân: báo Cán bộ bảo vệ dữ liệu cá nhân ngay; DPO xác định nghĩa vụ và thời hạn thông báo theo pháp luật bảo vệ dữ liệu cá nhân.
- Sự cố nghiêm trọng theo Luật 134/2025/QH15 (Điều 12): tạm dừng hoặc thu hồi và báo cáo qua Cổng một cửa.
- Mở lại: chỉ sau khi sửa nguyên nhân, chạy lại bộ kiểm thử đạt ngưỡng ở mục 5 và Ủy ban Quản trị AI đồng ý.
