# Learning Resource API

## 1. Giới thiệu

Đây là API quản lý tài nguyên học tập được xây dựng bằng FastAPI.

Hệ thống sử dụng JWT để xác thực người dùng và phân quyền giữa User và Admin.

Hệ thống có các chức năng:

- Đăng nhập bằng username và password.
- Xác thực người dùng bằng JWT.
- User chỉ được xem tài nguyên đã công khai.
- Admin được xem, thêm, publish và xóa tài nguyên.
- Middleware tạo Request ID và đo thời gian xử lý.
- Cấu hình CORS cho Frontend.
- Kiểm tra tài khoản có đang hoạt động hay không.

## 2. Công nghệ sử dụng

- Python
- FastAPI
- PyJWT
- python-dotenv
- Uvicorn

## 3. Cài đặt

Tạo môi trường ảo:

```bash
python -m venv venv