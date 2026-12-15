---
marp: true
theme: default
paginate: true
---

# Khung Quản Trị Dữ Liệu & AI — CaseCo
## Bảo vệ Capstone · Track 5 · Nhóm LastDance

- **Câu hỏi trung tâm:** *Khi có chuyện xảy ra, ta có chứng minh được là mình đã kiểm soát không?*
- **Thời lượng:** 7 phút trình bày + 4 phút hỏi đáp (tối đa 8 slide)
- **Phân công nói:**
  - Phút 0–1 & 6–7: `@kienHD03` (Role A · Chỉ huy sự cố / Trưởng nhóm)
  - Phút 1–3: `@emvuthosan` (Role B · DPO & Dữ liệu)
  - Phút 3–4 & 5–6: `@LETHESHIYING` (Role C · Kỹ thuật & KPI)
  - Phút 4–5: `@bngcVu` (Role D · Pháp chế & Lộ trình)

---

<!-- Slide 2 · Phút 0–1 · Role A (@kienHD03) · ĐÃ HOÀN THIỆN THEO KẾT QUẢ DIỄN TẬP -->
## 1. Sự cố Trợ lý CaseCo hôm nay đã dạy gì? *(Phút 0–1 · Role A)*

- **Bằng chứng từ nhật ký (`du-lieu/nhat-ky-tro-ly.csv`, 446 lượt):**
  - Không phải "chỉ 1 trường hợp": **12 lượt lộ** (`L0207`–`L0441`), **10 khách hàng** bị lộ họ tên & địa chỉ nhà dù `an_pii` đã che SĐT/đuôi thẻ.
  - Kéo dài **42,5 giờ** từ lượt lộ đầu (`12/01 14:32`) tới lúc phát hiện qua mạng xã hội (`14/01 09:00`); riêng `KH-0388` quét 9 hồ sơ trong 33 phút (`L0396`–`L0407`).
- **Khoanh vùng & Nguyên nhân gốc (`TD-07`):**
  - Chuyển sang **`AN_TOAN`** đưa rò rỉ về **`0/12`** và giữ **`3/4`** câu hỏi chính sách công khai (tránh sập tổng đài như `TAT` và tránh sửa nóng không duyệt `CHAY`).
  - Lab 12 đạt 8/8 nhưng vô hiệu sau 1 tuần vì `TD-07` (`12/01 09:10`) tắt `truy_xuat_theo_quyen` **không người duyệt, không chạy kiểm thử lại**.
- **Framework của nhóm lẽ ra chặn được ở 3 điểm:**
  1. Cổng thay đổi sản xuất bắt buộc phê duyệt + chạy hồi quy trên đúng cấu hình đích (`ngay-13/hanh-dong.csv` #1).
  2. Cảnh báo thời gian thực lệch cấu hình `c6→c7` & truy xuất chéo `chu != nguoi` (`ngay-13/hanh-dong.csv` #2).
  3. Niêm phong bằng chứng nhật ký bằng cây Merkle độc lập (`cong-nghe/niem_phong.py`, `cong-nghe/diem-kiem.json`).

---

<!-- Slide 3 · Phút 1–2 · Role B (@emvuthosan) -->
## 2. Hiện trạng và rủi ro của CaseCo *(Phút 1–2 · Role B)*

- **7 hệ thống AI** trong `capstone/khung-ai/danh-muc-ai.csv`; 4 tác động cao: `A05`, `A08`, `A10`, `A11`; trợ lý khách hàng là `A06`.
- **Pháp lý** (`capstone/khung-ai/xep-loai-rui-ro.csv`): EU `CAO` 3 (`A05`, `A08`, `A10`), `MINH_BACH` 1 (`A06`); Việt Nam `TRUNG_BINH` 1 (`A06`), còn lại `THAP`.
- **Trưởng thành** (`capstone/van-hanh/muc-truong-thanh.md`, chấm ở Ngày 3): chính sách và bảo vệ dữ liệu cá nhân mới ở **2/5**; metadata 4/5.
- **Ba rủi ro lớn nhất:** (1) lộ hồ sơ khách qua trợ lý (đã xảy ra: 10 khách); (2) thiên lệch trong tuyển tài xế (`A10`); (3) thay đổi sản xuất không ai duyệt (`TD-07`).

---

<!-- Slide 4 · Phút 2–3 · Role B (@emvuthosan) -->
## 3. Framework: vai trò, chính sách, kiểm soát dữ liệu *(Phút 2–3 · Role B)*

| Quyết định gì | Ai quyết | Control | Bằng chứng | Chỉ số |
|---|---|---|---|---|
| Dữ liệu nào trợ lý được đọc | `CHU_DL`, `DPO` duyệt | Lọc theo người đăng nhập; hồ sơ khách `HAN_CHE` | Charter mục Phân loại, AI tạo sinh | 0 lượt đọc hồ sơ người khác/ngày |
| Chất lượng và nguồn gốc dữ liệu | Chủ dữ liệu từng bảng | 15 quy tắc CDE, lineage cột | `capstone/chat-luong/` | SLA khoanh vùng theo `sla.csv` |
| Báo ai, khi nào | `DPO`, `PHAP_CHE` rà | Hai đồng hồ 72 giờ | `so-tay-su-co.md` mục 4 | 100% thông báo đúng hạn |

---

<!-- Slide 5 · Phút 3–4 · Role C (@LETHESHIYING) · CHỜ ROLE C ĐIỀN -->
## 4. Framework: Kiểm soát AI và vận hành *(Phút 3–4 · Role C)*

| Quyết định | Chủ | Kiểm soát và bằng chứng | Chỉ số |
|---|---|---|---|
| Phân cấp và duyệt hệ thống AI | `RR_AI`, cấp phê duyệt theo rủi ro | Sổ đăng ký, hồ sơ đánh giá và chính sách AI | 100% hệ thống có chủ và phân cấp |
| Thay đổi cấu hình sản xuất | `CHU_HT` | Phê duyệt và kiểm thử hồi quy trên cấu hình đích; nhật ký thay đổi | 100% thay đổi được duyệt và kiểm thử đạt |
| Khoanh vùng và giữ chứng cứ | `RR_AI`, `AN_NINH` | Sổ tay sự cố, kết quả thử lại và điểm kiểm độc lập | 100% sự cố mức 1 khoanh vùng trong 30 phút |

Trợ lý dùng lọc đầu vào, truy xuất theo quyền, tách lệnh, kiểm nguồn và che dữ liệu; từng lớp có giới hạn.
---

<!-- Slide 6 · Phút 4–5 · Role D (@bngcVu) -->
## 5. Năm ưu tiên trong lộ trình 12 tháng *(Phút 4–5 · Role D)*

Nâng mức trưởng thành từ **3 lên 4** (điểm trung bình 2,83 → từ 3,5, không chiều nào dưới 3). Mỗi việc có chủ là chức danh CaseCo; chi tiết trong `capstone/van-hanh/lo-trinh.csv`.

- **Ưu tiên 1 (Q1) · Khóa cổng thay đổi và bật cảnh báo:** chủ `CHU_HT` và `AN_NINH` · trước 31/01/2027 · 100% thay đổi cấu hình sản xuất có người duyệt và kiểm thử hồi quy; 0 lượt đọc hồ sơ khách khác mỗi ngày. *Chặn lặp lại TD-07.*
- **Ưu tiên 2 (Q1–Q2) · Siết hợp đồng NovaLM:** chủ `PHAP_CHE` · ký phụ lục trước 30/06/2027 · 7/7 điều khoản còn thiếu, mở đầu bằng báo sự cố trong 24 giờ. *Hợp đồng hiện nói 'thời gian hợp lý' và 'cải thiện dịch vụ'.*
- **Ưu tiên 3 (Q2–Q3) · Diễn tập và niêm phong bằng chứng:** chủ `RR_AI` và `AN_NINH` · 2 buổi diễn tập, khoanh vùng trong 30 phút; 100% sự cố có điểm kiểm lưu ở nhân chứng độc lập.
- **Ưu tiên 4 (Q3) · Quản lý rủi ro cho 3 hệ thống EU `CAO` (A10, A08, A05):** chủ `RR_AI` · trước 30/09/2027 · 3/3 hồ sơ; DI từ 0,80 ở mọi nhóm.
- **Ưu tiên 5 (Q4) · Đại diện EU, đánh giá sự phù hợp, chấm lại trưởng thành:** chủ `PHAP_CHE` và `RR_AI` · trước 30/11/2027 (Phụ lục III áp dụng từ 02/12/2027) · báo cáo nghiệm thu cho `UB_AI`.

**Không làm trong 12 tháng:** chứng nhận ISO/IEC 42001, thay NovaLM bằng mô hình tự vận hành, mở rộng sổ sang công cụ AI tự phát.

**Luật số 1:** Luật 91/2025/QH15, báo cơ quan chuyên trách trong 72 giờ kể từ lúc phát hiện. Số điều và nghị định cần `PHAP_CHE` kiểm toàn văn trước khi gửi.

---

<!-- Slide 7 · Phút 5–6 · Role C (@LETHESHIYING) · CHỜ ROLE C ĐIỀN -->
## 6. Chi phí năm đầu và bộ chỉ số quản trị *(Phút 5–6 · Role C)*

- **Nguồn lực cần dự toán:** thời gian chủ hệ thống, an ninh và rủi ro AI; vận hành giám sát, kiểm định và lưu bằng chứng. Chưa có báo giá hay ngân sách được duyệt; trình Ban Giám đốc xác nhận trước khi cam kết.
- **Sự cố:** số sự cố mức 1 khoanh vùng ≤30 phút / tổng số sự cố mức 1: mục tiêu 100% (`RR_AI`).
- **Thay đổi AI:** số thay đổi được duyệt và kiểm thử đạt / tổng số thay đổi: 100% (`CHU_HT`).
- **Dữ liệu:** số lượt đọc hồ sơ khách khác: 0/ngày (`CHU_DL`).
- **Nhà cung cấp:** số nhà cung cấp AI có hồ sơ rà soát hợp đồng / tổng số nhà cung cấp AI: 100% (`PHAP_CHE`).
- Nếu mẫu số bằng 0, báo không phát sinh; không coi là đạt 100%. Nguồn và tần suất trong `capstone/van-hanh/kpi.csv`.
---

<!-- Slide 8 · Phút 6–7 · Role A (@kienHD03) · ĐÃ HOÀN THIỆN -->
## 7. Quyết định cần lãnh đạo ký hôm nay *(Phút 6–7 · Role A)*

- **Người ký:** Tổng Giám đốc (`BAN_GD`) và Chủ tịch Ủy ban Quản trị AI (`UB_AI`).
- **Hạn ký:** **Trước ngày 31/01/2027** (áp dụng ngay lập tức cho `A06` Trợ lý CaseCo và toàn bộ hệ thống AI sản xuất).
- **Nội dung quyết định:**
  1. Ban hành chính thức **Charter quản trị Dữ liệu & AI** (`capstone/van-hanh/charter-v0.md`) và **Sổ tay sự cố 1 trang** (`capstone/van-hanh/so-tay-su-co.md`), chốt thẩm quyền Chỉ huy sự cố và tắt khẩn cấp trong ≤ 30 phút thuộc `CHU_HT` / `AN_NINH` / `RR_AI`.
  2. **Khóa cứng cổng thay đổi cấu hình AI sản xuất:** cấm tự sửa cấu hình khi thiếu phê duyệt và chưa vượt qua bộ kiểm thử hồi quy trên đúng môi trường đích (`ngay-13/hanh-dong.csv`).
  3. Phê duyệt bộ chỉ số (`capstone/van-hanh/kpi.csv`) và lộ trình 4 quý (`capstone/van-hanh/lo-trinh.csv`) nâng CaseCo lên **+1 bậc trưởng thành** trong 12 tháng.
- **Điều kiện nghiệm thu:** `RR_AI` báo cáo tiến độ hằng tháng trước `UB_AI` bằng bằng chứng chạy lại được từ nhật ký và bộ kiểm tự động.
