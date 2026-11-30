# Hồ sơ CaseCo

> **Ví dụ hư cấu.** CaseCo là công ty giả lập; mọi tên, số liệu trong tờ này là hư cấu.

CaseCo vận hành một ứng dụng đặt xe. Khách đặt chuyến trên ứng dụng; giá cước được tính từ một bảng giá nạp vào kho dữ liệu mỗi đêm. Ban điều hành theo dõi doanh thu từng kênh bán hàng qua một dashboard.

## Các bên trong công ty

- **Ban điều hành**: quyết ngân sách, trong đó có ngân sách marketing.
- **Khối Vận hành**, do trưởng khối Vận hành phụ trách; trong khối có **nhóm Định giá**.
- **Data Engineering**: chạy kho dữ liệu và các tác vụ nạp.
- **Đội ứng dụng đặt xe**: xây và vận hành ứng dụng cho khách.
- **Khối Tài chính**, trong đó có **nhóm Phân tích kinh doanh** làm dashboard doanh thu.
- **Marketing**: dùng số liệu doanh thu theo kênh để phân bổ chi tiêu.

## Ba bảng dữ liệu dùng trong ngày

| Bảng | Chứa gì | Ai soạn hoặc ghi | Ai chạy hệ thống | Ai đọc và dùng |
|---|---|---|---|---|
| Bảng giá cước | Công thức và hệ số cước theo tuyến | Nhóm Định giá soạn; trưởng khối Vận hành phê duyệt | Data Engineering nạp mỗi đêm | Đội ứng dụng đặt xe, để báo giá cho khách |
| Bảng doanh thu theo kênh | Doanh thu từng kênh theo ngày, tổng hợp từ nhiều nguồn | Nhóm Phân tích kinh doanh viết cách tổng hợp | Data Engineering chạy khâu xử lý | Ban điều hành, Marketing, qua dashboard |
| Bảng dữ liệu chuyến đi | Mỗi chuyến: tên và số điện thoại hành khách, điểm đón và trả, giá | Ứng dụng ghi tự động khi chuyến kết thúc | Data Engineering lưu trong kho | Khối Vận hành, nhóm Phân tích; một đối tác bảo hiểm đang xin dữ liệu |

## Chuyện đã xảy ra

Dashboard báo doanh thu một kênh giảm 18%, và ban điều hành cắt ngân sách marketing. Ba nhóm được hỏi đều trả lời: "không phải việc của tôi".

Hồ sơ này cố ý **không** ghi ai là owner của bảng doanh thu và bảng chuyến đi: bạn tự xác định trong capstone. Dữ liệu chi tiết của vụ 18% nằm ở [lab mở rộng](../../starter.ipynb) (dữ liệu ở [`data/`](../../data/)).
