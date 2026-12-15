# Chính sách AI của CaseCo · bản phác thảo

> Một đến hai trang. Thay mọi “…” bằng nội dung của nhóm, mỗi mục vài gạch đầu dòng. Khung và câu hỏi của từng mục: `du-lieu/khung-chinh-sach-ai.md`.
> Bắt đầu từ ba mục cấm nhóm viết ở chu trình 2. Chạy `python3 scripts/kiem_so_dang_ky.py`.

## 1. Mục đích và phạm vi

- Áp dụng cho mọi hệ thống AI CaseCo tự xây, mua, tích hợp hoặc dùng qua dịch vụ bên ngoài; bao gồm công cụ AI do nhân viên tự dùng và hệ thống đang thử nghiệm.
- Áp dụng trong toàn vòng đời: đề xuất, mua/xây, kiểm định, phê duyệt, vận hành, thay đổi mục đích, tạm dừng và ngừng sử dụng. “Hệ thống AI” được hiểu theo định nghĩa trong văn bản pháp luật áp dụng; khi chưa rõ, Phòng Rủi ro AI ghi nhận để Pháp chế xác nhận trước khi triển khai.

## 2. Nguyên tắc

- An toàn và tương xứng: mức kiểm soát tăng theo cấp rủi ro; hệ thống có thể gây hại nghiêm trọng phải có kiểm định độc lập, giám sát và cách dừng đã thử trước khi chạy.
- Con người chịu trách nhiệm: chủ hệ thống nghiệp vụ chịu rủi ro; người bị ảnh hưởng có kênh yêu cầu xem lại bởi người có quyền sửa quyết định.
- Công bằng và không phân biệt đối xử: kiểm tra kết quả theo nhóm có liên quan; không dùng thuộc tính nhạy cảm hay biến thay thế bị cấm để ra quyết định về cá nhân.
- Riêng tư và bảo mật: chỉ dùng dữ liệu cần thiết, phân quyền và bảo vệ dữ liệu; không đưa dữ liệu CaseCo vào dịch vụ bên ngoài khi chưa được duyệt.
- Minh bạch và có thể giải trình: ghi mục đích, dữ liệu, phiên bản, giới hạn, người phê duyệt và căn cứ quyết định trong hồ sơ có thể kiểm tra.
- Thách thức độc lập: người kiểm định không xây mô hình và không báo cáo cho người xây; phát hiện phải có người xử lý, hạn và bằng chứng đóng.

## 3. Vai trò

- Cơ quan quản trị/HĐQT đặt khẩu vị rủi ro, giám sát hệ thống cấp 3 và nhận báo cáo kiểm toán. Ủy ban Quản trị AI do Giám đốc Rủi ro chủ trì, quyết định cấp 3 và có quyền yêu cầu dừng.
- Tuyến 1 (chủ hệ thống nghiệp vụ và nhóm phát triển) sở hữu rủi ro, cung cấp hồ sơ, kiểm soát vận hành và khắc phục phát hiện; chủ hệ thống không tự phê duyệt cấp 2 hoặc cấp 3.
- Tuyến 2 (Phòng Rủi ro AI, Nhóm Kiểm định mô hình, DPO và Pháp chế theo phạm vi) sàng lọc, thách thức và tư vấn. Nhóm Kiểm định mô hình ký kiểm định nhưng không phê duyệt, báo cáo cho CRO chứ không báo cáo CTO.
- Tuyến 3 (Kiểm toán nội bộ) đánh giá độc lập tuyến 1 và 2, báo cáo Ủy ban Kiểm toán thuộc HĐQT.
- Ủy ban Quản trị AI phối hợp với Hội đồng quản trị dữ liệu để dùng chung danh mục, chủ sở hữu và lịch rà soát; không thay thế trách nhiệm của từng tuyến.

## 4. Phân cấp rủi ro

- Sàng lọc R0 trước: khớp mục cấm thì từ chối, không chuyển sang phân cấp.
- Xét từ cao xuống và ghi mọi quy tắc khớp: CAP_3 nếu R3a (bậc luật cao), R3b (quyết định/ hỗ trợ quyết định về việc làm, thu nhập, khóa tài khoản hoặc quyền dùng dịch vụ) hoặc R3c (sinh trắc); nếu không thuộc CAP_3, CAP_2 nếu có R2a (dữ liệu cá nhân), R2b (tương tác với khách/tài xế hoặc nội dung AI họ thấy) hay R2c (dịch vụ AI bên thứ ba); còn lại CAP_1 theo R1.
- Ghi riêng bậc EU và mức Việt Nam trong sổ. Cấp nội bộ có thể chặt hơn mức luật; Pháp chế xác nhận khi phạm vi địa lý, phân loại hoặc nghĩa vụ chưa rõ.

## 5. Phê duyệt và bằng chứng

- CAP_3: Ủy ban Quản trị AI phê duyệt sau chữ ký kiểm định độc lập của KD. Tối thiểu EV-HS, EV-AIIA, EV-DS, EV-KD, EV-MC, EV-GS, EV-CN, EV-PC; thêm EV-DPIA nếu có dữ liệu cá nhân và EV-NCC nếu dùng nhà cung cấp.
- CAP_2: Phòng Rủi ro AI phê duyệt; thêm DPO nếu có dữ liệu cá nhân. Tối thiểu EV-HS, EV-TDG; thêm EV-DPIA theo R2a, EV-MB theo R2b và EV-NCC theo R2c.
- CAP_1: chủ hệ thống nghiệp vụ phê duyệt sau EV-HS và EV-TDG. Hệ thống bị cấm: Phòng Rủi ro AI ghi nhận từ chối theo R0 với EV-HS.
- Người đề xuất không tự phê duyệt cấp 2/3; KD không tự phê duyệt hệ thống. Lưu quyết định, bằng chứng, điều kiện, người chịu trách nhiệm và hạn xử lý cùng hồ sơ.

## 6. Sử dụng bị cấm

- Không dùng thu nhập tuần sụt giảm, giờ trực tuyến hoặc độ nhạy tiền thưởng của tài xế để trả thấp hơn mức chuẩn cho cùng khu vực/số chuyến, hay đặt mục tiêu buộc lái quá giờ an toàn. Kiểm tra biến, sàn thưởng và nhật ký mục tiêu/thời gian lái hằng tháng.
- Không phạt tài xế bằng thứ tự nhận cuốc, tiền thưởng hoặc điểm xấu vì từ chối ca, khu vực hay mục tiêu AI gợi ý. Rà biến và đối chiếu nhật ký, thứ tự cuốc và thu nhập giữa người nhận và từ chối.
- Không định giá riêng cho từng khách dựa trên mức pin, lần hủy cuốc, tiền tip hoặc mức sẵn lòng trả do AI suy đoán. Kiểm tra biến giá và so sánh giá của tài khoản thử cùng tuyến, cùng giờ.

## 7. Sổ đăng ký và tiếp nhận

- Mọi hệ thống AI mới, công cụ AI bên ngoài và mọi thay đổi mục đích phải nộp phiếu trước khi mua, xây, thử nghiệm hoặc đưa vào dùng. Phòng Rủi ro AI sàng lọc R0, xác định cấp, yêu cầu bằng chứng và giữ sổ.
- Mỗi hệ thống có một dòng với mã, tên, mục đích, chủ sở hữu nghiệp vụ, bậc EU, mức Việt Nam, cấp nội bộ, quy tắc, người phê duyệt, trạng thái, tháng kiểm định gần nhất và kỳ thẩm định lại. Mỗi hệ thống `la_ai = CO` trong danh mục phải có mặt trong sổ.
- Chủ hệ thống báo ngay khi đổi mục đích, dữ liệu, phiên bản, nhà cung cấp, nhóm bị ảnh hưởng hoặc trạng thái. Phòng Rủi ro AI cập nhật sổ khi tiếp nhận thay đổi và đối chiếu định kỳ với danh mục production.

## 8. Giám sát, thẩm định lại, ngoại lệ

- Thẩm định lại CAP_3 ít nhất mỗi 12 tháng; CAP_2 ít nhất mỗi 24 tháng; CAP_1 khi đổi mục đích. Đánh giá lại trước khi đổi mục đích, dữ liệu, phiên bản hoặc phạm vi thị trường, và sau sự cố hay phát hiện vượt ngưỡng.
- Chủ hệ thống theo dõi chỉ số, khiếu nại và sự cố; báo tuyến 2 theo hạn đã định. Phòng Rủi ro AI theo dõi khắc phục; DPO và Pháp chế tham gia khi liên quan dữ liệu hoặc nghĩa vụ luật.
- Khi có dấu hiệu gây hại, vượt ngưỡng hoặc thiếu kiểm soát, chủ hệ thống tạm dừng phần bị ảnh hưởng và báo Ủy ban. Ngoại lệ thủ tục phải có lý do, phạm vi, thời hạn, người chịu trách nhiệm và phê duyệt của cấp có thẩm quyền; không ngoại lệ cho mục cấm, kiểm định độc lập, DPO hoặc ý kiến Pháp chế bắt buộc.

## 9. Chủ sở hữu chính sách

- Chủ sở hữu chính sách: Trưởng phòng Rủi ro AI. Cơ quan phê duyệt: Ủy ban Quản trị AI; Pháp chế rà soát nghĩa vụ pháp lý và DPO rà soát nội dung dữ liệu cá nhân.
- Rà soát ít nhất hằng năm và khi có thay đổi luật, sự cố nghiêm trọng hoặc thay đổi đáng kể trong danh mục; lưu phiên bản, người rà soát, ngày phê duyệt và ngày rà soát tiếp theo trong hồ sơ chính sách.
