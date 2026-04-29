# Xiaomi Flash Tool - Hướng Dẫn Sử Dụng

## Yêu Cầu Hệ Thống

- Windows 10/11
- Python 3.9 trở lên
- USB Driver Xiaomi đã cài đặt trên máy

## Cài Đặt

### 1. Tạo môi trường ảo (khuyến nghị)

```powershell
cd ui_tool
python -m venv .venv
```

### 2. Kích hoạt môi trường ảo

```powershell
.venv\Scripts\activate
```

### 3. Cài đặt thư viện phụ thuộc

```powershell
pip install PyQt6>=6.8.0
```

Hoặc cài từ file requirements.txt:

```powershell
pip install -r requirements.txt
```

## Chạy Tool

```powershell
python main.py
```

## Các Tính Năng

| Tính năng | Mô tả |
|-----------|-------|
| **Flash Fastboot** | Flash ROM qua chế độ Fastboot |
| **Flash EDL** | Flash ROM qua chế độ EDL (Emergency Download Mode) |
| **Flash IMG** | Flash file IMG (Boot/Recovery) |
| **Unlock ABL** | Mở khóa ABL bootloader |
| **Bypass FRP** | Bypass Google FRP Lock |
| **Driver Manager** | Quản lý và cài đặt driver USB |

## Hướng Dẫn Sử Dụng Chi Tiết

### 1. Kết Nối Thiết Bị

- Bật **Developer Options** trên điện thoại Xiaomi
- Bật **USB Debugging**
- Kết nối điện thoại với máy tính qua USB
- Chọn chế độ kết nối phù hợp (Fastboot/EDL/PTP)

### 2. Cài Driver

Nếu máy tính chưa nhận diện được thiết bị:
- Mở **Device Manager** từ thanh header của tool
- Cài driver USB Xiaomi bằng tay hoặc sử dụng chức năng Driver Manager trong tool

### 3. Flash ROM

1. Chọn tab chế độ flash phù hợp (Fastboot/EDL)
2. Chọn file ROM (.zip hoặc .img)
3. Nhấn nút Flash để bắt đầu
4. Đợi quá trình hoàn tất

### 4. Bypass FRP

1. Kết nối thiết bị ở chế độ FRP
2. Chọn tab **Bypass FRP**
3. Làm theo hướng dẫn trên màn hình

## Xử Lý Sự Cố

### Lỗi "Không có thiết bị"
- Kiểm tra USB Debugging đã bật chưa
- Thử đổi cáp USB khác
- Thử cổng USB khác trên máy tính
- Cài lại driver USB

### Lỗi driver
- Sử dụng chức năng Driver Manager trong tool
- Hoặc cài driver thủ công từ trang chủ Xiaomi

### Tool không khởi động
- Kiểm tra Python đã cài đặt chưa (`python --version`)
- Kiểm tra PyQt6 đã cài đặt chưa
- Chạy với quyền Administrator nếu cần

## Cấu Trúc Dự Án

```
ui_tool/
├── main.py              # File chính khởi chạy ứng dụng
├── requirements.txt     # Danh sách thư viện phụ thuộc
├── ui/
│   ├── __init__.py
│   ├── sidebar.py       # Thanh điều hướng
│   ├── fastboot_page.py # Trang flash Fastboot
│   ├── edl_page.py      # Trang flash EDL
│   ├── flashimg_page.py # Trang flash IMG
│   ├── abl_page.py      # Trang Unlock ABL
│   ├── frp_page.py      # Trang Bypass FRP
│   ├── driver_page.py   # Trang Driver Manager
│   ├── settings_page.py  # Trang Cài đặt
│   └── about_page.py    # Trang Giới thiệu
└── .venv/               # Môi trường ảo Python
```

## Phiên Bản

- **Version:** 1.0.0
- **Build:** 2026
- **Platform:** PyQt6
- **License:** MIT
