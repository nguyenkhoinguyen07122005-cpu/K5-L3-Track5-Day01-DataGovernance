# Dữ liệu · CaseCo (giả lập)

> **Hư cấu.** CaseCo, đối tác, thành phố, người, email và mọi con số ở đây là **giả lập**, sinh bằng seed cố định. Không có dữ liệu cá nhân thật. Dùng cho lab mở rộng "Vụ doanh thu kênh Ví giảm 18%" trong [`starter.ipynb`](../starter.ipynb).

Không cần tải gì: tệp nằm sẵn trong repo. `labkit.connect()` đưa mỗi tệp thành một view DuckDB (tên view ở cột đầu).

## Các tệp

| View | Tệp | Dòng | Nội dung |
|---|---|---|---|
| `revenue_txn` | `warehouse/revenue_txn.csv` | 40 440 | giao dịch đã nạp vào kho (amount, currency, nguồn, phiên bản export, thời điểm nạp) |
| `fct_revenue_daily` | `warehouse/fct_revenue_daily.csv` | 521 | bảng doanh thu theo ngày mà dashboard đọc |
| `gl_revenue_monthly` | `warehouse/gl_revenue_monthly.csv` | 6 | doanh thu theo sổ cái kế toán (GL), theo tháng |
| `ref_partners` | `warehouse/ref_partners.csv` | 5 | đối tác ví điện tử |
| `ref_cities` | `warehouse/ref_cities.csv` | 5 | thành phố |
| `ref_services` | `warehouse/ref_services.csv` | 3 | dịch vụ |
| `emails` | `incident/emails.csv` | 11 | email liên quan sự cố |
| `tickets` | `incident/tickets.csv` | 5 | ticket nội bộ |
| `etl_job_log` | `incident/etl_job_log.csv` | 281 | nhật ký chạy job ETL |
| `event_cards` | `incident/event_cards.csv` | 12 | thẻ sự kiện (đã xáo thứ tự) để dựng timeline |
| `effort` | `incident/incident_effort.csv` | 10 | giờ công xử lý sự cố, có nguồn |
| `assets` | `assets/data_assets.csv` | 10 | danh mục tài sản dữ liệu; cột vai trò đề xuất để trống cho nhóm điền |
| `cost_params` | `params/cost_parameters.csv` | 9 | tham số chi phí, mỗi dòng ghi loại (có nguồn, ước tính hay giả định) và nguồn |

## Kiểm tra toàn vẹn

`MANIFEST.json` ghi số dòng, số byte và SHA-256 của từng tệp. `python scripts/prepare_data.py` (hoặc `L.check_manifest()`) so lại và cảnh báo nếu tệp bị sửa. Đừng sửa tệp trong `data/`; ghi kết quả của nhóm ra tệp riêng.

Giảng viên tạo lại manifest sau khi cập nhật dữ liệu: `python scripts/prepare_data.py --write`.
