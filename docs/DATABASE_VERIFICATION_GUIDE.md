# Hướng dẫn Kiểm tra Database Vận hành – HexaVI6 (Off Flame Together)

Tài liệu này hướng dẫn Giảng viên / Mentor kiểm tra hệ thống Cơ sở dữ liệu (PostgreSQL trên Supabase) đang vận hành thực tế thông qua **Protected Admin Dashboard** và **Public Landing Page**.

---

## 1. Thông tin Truy cập Trực tiếp (Live URLs)
- **Public Landing Page:** [https://besofuls.github.io/off-flame-together-web/](https://besofuls.github.io/off-flame-together-web/)
- **Protected Admin Dashboard:** [https://besofuls.github.io/off-flame-together-web/#/admin](https://besofuls.github.io/off-flame-together-web/#/admin)
- **Tài khoản Admin Demo:** *(Xem chi tiết trong email báo cáo Outcome của nhóm)*
- **GitHub Repository:** [https://github.com/besofuls/off-flame-together-web](https://github.com/besofuls/off-flame-together-web)

---

## 2. Hướng dẫn Kiểm tra Database Vận hành qua Giao diện Admin

Sau khi đăng nhập vào **Admin Dashboard**, Thầy/Cô có thể kiểm tra trực tiếp 5 bảng dữ liệu PostgreSQL đang hoạt động tại các phân mục sau:

### Mục 1: Thẻ Thống kê Tổng quan (Summary Cards)
- **Vị trí:** Ngay đầu trang Dashboard sau khi đăng nhập.
- **Dữ liệu hiển thị từ DB:**
  - **Góp ý người chơi:** Đếm tổng số bản ghi trong bảng `public.feedback` và tính điểm sao trung bình (`avg(rating)`).
  - **Báo cáo lỗi (Bug Reports):** Đếm tổng số lỗi và phân loại theo trạng thái (`open`, `in_progress`, `resolved`).
  - **Phiên bản Build:** Đếm số lượng phiên bản trong bảng `public.builds`.
  - **Analytics Snapshots:** Hiển thị thông số tổng quát của bản ghi đo lường 30 ngày gần nhất từ bảng `public.analytics_snapshots`.

### Mục 2: Tab "Báo lỗi" (Quản lý bảng `public.bug_reports`)
- **Vị trí:** Tab **Báo lỗi** trên thanh điều hướng nội bộ Admin.
- **Cách kiểm tra vận hành:**
  1. Thầy/Cô có thể thấy danh sách các lỗi do người chơi báo về gồm tiêu đề, mô tả, cấu hình máy, mức độ nghiêm trọng và trạng thái.
  2. **Thao tác tương tác DB:** Đổi trạng thái từ `open` sang `in_progress` hoặc `resolved` tại menu thả xuống.
  3. **Kết quả:** Hệ thống gửi lệnh `PATCH /rest/v1/bug_reports` lên Supabase. Cột `updated_at` trong database tự động cập nhật thời gian mới thông qua trigger PostgreSQL `trg_bug_reports_updated_at`.

### Mục 3: Tab "Góp ý" (Quản lý bảng `public.feedback`)
- **Vị trí:** Tab **Góp ý** trên thanh điều hướng Admin.
- **Cách kiểm tra vận hành:** Hiển thị đầy đủ các đánh giá sao (1–5 sao), chủ đề (lối chơi, âm thanh, đồ họa...), nội dung tin nhắn và thời gian gửi của người chơi thật.

### Mục 4: Tab "Phiên bản Build" (Quản lý bảng `public.builds`)
- **Vị trí:** Tab **Phiên bản Build**.
- **Cách kiểm tra vận hành:**
  1. Hiển thị thông tin phiên bản game, link tải itch.io và ngày phát hành.
  2. Bấm nút **Công khai / Ẩn**: Cập nhật trực tiếp trường `is_published` trong DB. Khi bản build được công khai, ở ngoài Landing Page người chơi sẽ chọn được phiên bản này khi gửi góp ý.

### Mục 5: Tab "Analytics" (Quản lý bảng `public.analytics_snapshots` & `public.traffic_referrers`)
- **Vị trí:** Tab **Analytics**.
- **Cách kiểm tra vận hành:**
  1. Hiển thị Snapshot 30 ngày lịch sử từ itch.io (`views = 68`, `downloads = 22`), gắn huy hiệu **DỮ LIỆU LỊCH SỬ IMPORT TỪ ITCH.IO (ĐÃ XÁC MINH)**.
  2. Bảng con bên dưới hiển thị chi tiết các nguồn truy cập (traffic referrers) liên kết khóa ngoại với snapshot.
  3. Bấm nút **"Sửa số liệu"**: Thầy/Cô có thể cập nhật số views/downloads và lưu trực tiếp vào database.

---

## 3. Kịch bản Kiểm tra Realtime Nhanh (End-to-End Test trong 1 phút)

Để kiểm chứng dữ liệu được lưu thật vào Database PostgreSQL và không phải là dữ liệu ảo:

1. **Bước 1:** Mở trang chủ [Landing Page](https://besofuls.github.io/off-flame-together-web/), cuộn xuống mục **Phản hồi**.
2. **Bước 2:** Chọn 5 sao, nhập tên (ví dụ: `Thầy/Cô Test`), nội dung góp ý rồi bấm **Gửi góp ý**.
3. **Bước 3:** Mở tab [Admin Dashboard](https://besofuls.github.io/off-flame-together-web/#/admin) ➔ vào tab **Góp ý** (hoặc bấm nút **Làm mới dữ liệu**).
4. **Kết quả:** Góp ý vừa gửi xuất hiện ngay lập tức trong bảng dữ liệu Admin với mốc thời gian thực.

---

## 4. Tài liệu Kỹ thuật Đi kèm
- **Sơ đồ ERD (Entity Relationship Diagram):** [`docs/ERD.md`](ERD.md)
- **Từ điển Dữ liệu (Data Dictionary):** [`docs/DATA_DICTIONARY.md`](DATA_DICTIONARY.md)
- **File SQL Schema & Row Level Security (RLS):** [`supabase/migrations/20261023000001_init_schema.sql`](../supabase/migrations/20261023000001_init_schema.sql)
- **Checklist Kiểm thử Đầy đủ:** [`docs/TEST_CHECKLIST.md`](TEST_CHECKLIST.md)
