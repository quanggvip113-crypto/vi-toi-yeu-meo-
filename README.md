# Vì tôi yêu mèo (bản Android)

Cách ra file APK:
1. Đẩy toàn bộ thư mục này lên một repo GitHub.
2. Vào tab **Actions** → chọn **Build Android** → **Run workflow**.
3. Đợi khoảng 10–20 phút, mở lần chạy đó, kéo xuống mục **Artifacts**, tải `vi-toi-yeu-meo-apk`.
4. Giải nén, chép file `.apk` vào điện thoại và cài (bật cho phép cài từ nguồn không rõ).

Nếu không thấy mục Actions chạy được: kiểm tra có thư mục ẩn `.github/workflows/android.yml` chưa.
Chưa có thì bấm **Add file → Create new file**, đặt tên `.github/workflows/android.yml`
và dán nội dung file `android-workflow.yml` trong thư mục này vào.

Game nằm ở `www/index.html`. Sửa xong thì đẩy lại lên GitHub và chạy workflow lần nữa.
Mã app: `com.vitoiyeumeo.game` (đổi trong `capacitor.config.json` trước khi phát hành).
Bản `.aab` ký để lên Google Play: xem hướng dẫn tạo khóa ký trong gói đầy đủ (README.md).
