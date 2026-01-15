# AutoCode PTIT Bot 🤖

Công cụ tự động nộp bài tập trên hệ thống [code.ptit.edu.vn](https://code.ptit.edu.vn) dành cho sinh viên PTIT. Công cụ này giúp bạn tự động hóa quá trình nộp hàng loạt bài tập C++ từ thư mục máy tính của mình.

## ✨ Tính năng
- 🖥️ **Giao diện đồ họa (GUI)** thân thiện, dễ sử dụng.
- 🔐 **Bảo mật**: Thông tin đăng nhập được nhập trực tiếp và không lưu trữ trái phép.
- 📂 **Nộp bài hàng loạt**: Tự động duyệt qua hàng trăm bài tập và nộp các bài chưa hoàn thành.
- ⏱️ **Thời gian chờ ngẫu nhiên**: Tránh bị hệ thống phát hiện hành vi bất thường.
- 📄 **Log chi tiết**: Theo dõi quá trình chạy thực tế ngay trên giao diện.

## 🛠️ Yêu cầu môi trường
Trước khi cài đặt, hãy đảm bảo máy tính của bạn đã cài đặt:
- **Python 3.8 trở lên**: [Tải tại đây](https://www.python.org/downloads/)
- **Trình duyệt Chromium** (Sẽ được cài đặt tự động qua Playwright)

## 🚀 Hướng dẫn cài đặt

### 1. Tải Source Code
Tải về tệp zip hoặc clone project này về máy tính của bạn.

### 2. Cài đặt các thư viện cần thiết
Mở Terminal/PowerShell tại thư mục project và chạy các lệnh sau:

```bash
# Cài đặt các thư viện từ file requirements.txt
pip install -r requirements.txt

# Cài đặt trình duyệt cho Playwright
playwright install chromium
```

## 📖 Hướng dẫn sử dụng

### 1. Chuẩn bị thư mục bài tập
- Đảm bảo các file bài tập C++ của bạn nằm trong một thư mục (mặc định là `C_plus_plus_PTIT`).
- **Lưu ý quan trọng**: Tên file bài tập phải được đặt theo định dạng: `Mã_bài_tập - Tên_bài_tập.cpp`
  - Ví dụ: `CPP0101 - TÍNH TỔNG 1 ĐẾN N.cpp`

### 2. Khởi chạy ứng dụng
Chạy file `gui.py` bằng lệnh:
```bash
python gui.py
```

### 3. Cấu hình trên giao diện
1. **Tài khoản/Mật khẩu**: Nhập thông tin đăng nhập trang `code.ptit.edu.vn`.
2. **Thời gian chờ**: Thiết lập khoảng thời gian chờ giữa mỗi lần nộp bài (Ví dụ: 10 đến 20 giây).
3. **Số trang cần duyệt**: Nhập số lượng trang bài tập bạn muốn bot quét qua (mỗi trang khoảng 50 bài).
4. **Thư mục chứa bài**: Chọn thư mục chứa các file `.cpp` đã chuẩn bị ở bước trên.
5. Nhấn **Bắt đầu** để bot bắt đầu làm việc.

## 📂 Cấu trúc thư mục
```text
Autocode_PTIT/
├── C_plus_plus_PTIT/     # Thư mục mẫu chứa các bài tập .cpp
├── gui.py                # File chính để khởi chạy giao diện
├── main_gui.py           # Logic xử lý tự động hóa (Playwright)
└── README.md             # Hướng dẫn sử dụng
```

## ⚠️ Lưu ý & Miễn trừ trách nhiệm
- Công cụ này được tạo ra cho mục đích học tập và tham khảo.
- Việc sử dụng các công cụ tự động nộp bài có thể vi phạm quy định của hệ thống bài tập trực tuyến. Hãy cân nhắc trước khi sử dụng.
- Tác giả không chịu trách nhiệm về bất kỳ hình thức kỷ luật nào (nếu có) từ phí nhà trường khi bạn sử dụng công cụ này.

---
*Chúc các bạn học tập tốt!*
