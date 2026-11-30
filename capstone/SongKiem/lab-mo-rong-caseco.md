# Lab mở rộng (không tính điểm) · Vụ doanh thu kênh Ví "giảm 18%"

> Dữ liệu CaseCo là giả lập. Truy vấn đầy đủ ở [`starter.ipynb`](../../starter.ipynb); tệp này tóm tắt kết quả để đọc trên GitHub (notebook lưu không kèm output).

## Bước 1 · Lỗi gì, từ ngày nào

| Phát hiện | Số liệu | Nguồn |
|---|---|---|
| File đối soát **PayGW v4.2** ghi `amount` của **W03** theo **nghìn đồng, 3 chữ số thập phân**; ETL vẫn coi là đồng | Trung vị `amount` W03: ~111.200 (v4.1) → ~117 (v4.2), nhỏ đi ~950 lần | `emails` 20/02 17:45; `revenue_txn` |
| Lỗi bắt đầu từ dữ liệu ngày **24/02/2026** | WARN đầu tiên: R00201, nạp 25/02 01:30; 20 ngày WARN liên tiếp đến 16/03 | `etl_job_log` |
| "Giảm 18%" là **ảo** | Tuần 23/02: dashboard −18,2%, quy đổi đúng −0,3%; tuần 02/03 và 09/03 quy đổi đúng +0,8% và +0,2% | `revenue_txn`, `fct_revenue_daily` |
| Không phải do W05 | W05 vẫn mang ~18,2 triệu trong tuần 23/02; dashboard giảm ~44 triệu nhưng quy đổi đúng chỉ giảm ~0,7 triệu, tức gần như toàn bộ phần giảm là do W03 sai đơn vị (W03 trên dashboard 40,7 → 8,4 triệu), trong khi số giao dịch W03 tăng 304 → 377 | `fct_revenue_daily`; email 27/02 |
| Dashboard báo thiếu | ~148 triệu đồng doanh thu W03 (24/02–15/03) | `revenue_txn` (1.090 dòng v4.2) |
| Giám sát "xanh" | Màn hình chỉ đếm FAILED; kiểm tra DQ duy nhất là số dòng ±20%, PASS 70/70 | `etl_job_log`; `L.viz.etl_status` |
| Phát hiện thêm | **391 dòng trùng `txn_id`** là lý do dashboard "luôn cao hơn GL ~1%"; bỏ trùng và quy đổi đơn vị thì khớp GL **0,00%** cả 6 cặp tháng-kênh | `revenue_txn`, `gl_revenue_monthly`; email FPA-01 16/03 |

## Bước 2 · Timeline và chỗ đứt

| Thời điểm | Thẻ | Sự kiện | Khoảng trống quyết định |
|---|---|---|---|
| 20/02 17:45 | E07 | PAY-PM gửi release note v4.2 (chỉ gửi pay-ops) | Không ai duyệt thay đổi định dạng với bên dùng; Data Engineering, BI không nhận |
| 23/02 22:00 | E02 | Triển khai v4.2 cho W03 | Không có bước xác nhận bên nhận file |
| 25/02 01:30 | E11 | WARN schema drift, tự ép kiểu, nạp tiếp | Hệ thống không dừng khi cột tiền đổi kiểu |
| 25/02 09:05 | E05 | Kỹ sư trực DE đóng T-1041 "Won't fix", không hỏi bên nguồn | Custodian tự kết luận dữ liệu đúng |
| 27/02 09:30 | E09 | Kênh Ví báo W05 hết hợp đồng | Tạo sẵn một lời giải thích cho số giảm |
| 02/03 08:15 | E01 | Báo cáo tuần: Ví −18%, "có thể do W05" | Số chưa đối soát phát hành như số chính thức |
| 03/03 15:20 | E12 | CFO cắt 3,2 tỷ, dừng chiến dịch W03 | Quyết định lớn không qua cổng "số đã đối soát" |
| 04/03 16:40 | E04 | Kênh Ví mở T-1057; không ai nhận | Hàng đợi không SLA, không người trực |
| 06/03 10:00 | E08 | Hủy chiến dịch, phí 180 triệu | Hành động không đảo được khi nghi vấn còn mở |
| 16/03 10:05 | E03 | FP&A mở T-1063 (lệch GL −3%) | Quy trình chính thức đầu tiên bắt được lỗi |
| 17/03 19:30 | E10 | DE Lead tìm ra nguyên nhân | Sửa ETL, nạp lại |
| 19/03 09:00 | E06 | CFO khôi phục ngân sách | Chi phí đã phát sinh không lấy lại được |

Chuỗi đứt ở **bước 3** (quyết định chính thức). Thời gian phát hiện **21 ngày**; tín hiệu máy đầu tiên đến sau chưa đầy 1 ngày.

**Quyết định bị thiếu:** ai duyệt một thay đổi định dạng hoặc ý nghĩa của file nguồn trước khi nó vào kho và dashboard; và ai phải trả lời nghi vấn về số trước khi số được dùng cho quyết định ngân sách. **Owner:** Giám đốc Tài chính (CFO); **steward:** Trưởng nhóm Phân tích kinh doanh; Data Engineering là **custodian**. **Kiểu hỏng:** Kiểu 1 · Mua công cụ trước khi có vai trò (có bot, có kiểm tra, có ticket, không có người quyết).

## Bước 3 · Vai trò cho 10 tài sản

| Tài sản | Owner | Steward | Custodian |
|---|---|---|---|
| A01 File đối soát PayGW | Trưởng Đội Thanh toán | Quản lý sản phẩm PayGW | Kỹ sư vận hành PayGW |
| A02 raw.revenue_txn | Giám đốc Tài chính | Trưởng nhóm Phân tích kinh doanh | Trưởng nhóm Data Engineering |
| A03 ref.partners | Trưởng Kênh Ví | Chuyên viên quản lý đối tác Kênh Ví | Trưởng nhóm Data Engineering |
| A04 ref.cities | Giám đốc Khối Vận hành | Chuyên viên quản trị dữ liệu Vận hành | Trưởng nhóm Data Engineering |
| A05 ref.services | Trưởng sản phẩm ứng dụng đặt xe | Quản lý sản phẩm ứng dụng | Trưởng nhóm Data Engineering |
| A06 ETL + mart | Giám đốc Tài chính | Trưởng nhóm Phân tích kinh doanh | Trưởng nhóm Data Engineering |
| A07 Định nghĩa "doanh thu theo kênh" | Giám đốc Tài chính | Trưởng nhóm Phân tích kinh doanh | Quản trị viên danh mục dữ liệu |
| A08 Dashboard | Giám đốc Tài chính | Trưởng nhóm Phân tích kinh doanh | Quản trị viên công cụ BI |
| A09 Sổ cái (GL) | Kế toán trưởng | Chuyên viên kế toán tổng hợp | Trưởng nhóm IT ứng dụng kế toán |
| A10 Kế hoạch ngân sách marketing | Giám đốc Tài chính | Trưởng nhóm FP&A | Chuyên viên FP&A quản lý bảng tính |

Lý do và thuật ngữ Luật Dữ liệu cho từng dòng: xem ô "Bước 3" trong notebook.

## Bước 4 · Chi phí C = C_hỏng + C_làm_lại + C_cơ_hội

| Khoản | Thấp (triệu VND) | Cao (triệu VND) | Nguồn hoặc giả định |
|---|---|---|---|
| C_hỏng: phí hủy chiến dịch | 180 | 180 | Email MKT-HEAD 06/03 |
| C_làm_lại: 14 giờ BI, 21 giờ DE, 3 giờ PayGW, 24 giờ FP&A, 8 giờ quản lý FP&A | 15,6 | 21,5 | `incident_effort`; lương ITviec 2025–2026; 176 giờ/tháng; FP&A và quản lý là giả định; Trưởng Kênh Ví không khai giờ nên đây là cận dưới |
| C_cơ_hội: doanh thu cước lỡ 2 tuần | 350 | 600 | Email WALLET-HEAD 20/03, ước tính chưa đối chiếu, là doanh thu chưa trừ chi phí |
| **Tổng** | **≈ 546** | **≈ 801** | |

**3,2 tỷ ngân sách bị cắt không phải thiệt hại:** đó là tiền bị điều chuyển rồi khôi phục ngày 19/03.

## Mở rộng · Friday Afternoon Measurement

100 bản ghi nạp gần nhất, 6 quy tắc (mã thành phố, phân khúc khách, đơn vị `amount`, ngày đặt khác ngày giao dịch, Ví thiếu đối tác, trùng `txn_id`): **80/100 bản ghi sạch**. Lỗi chính: 10 bản ghi W03 sai đơn vị, 7 thiếu phân khúc, 5 trùng `txn_id`, 1 lệch ngày.
