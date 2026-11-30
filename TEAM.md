# TEAM · Track 5 · Day 01

- **Tên nhóm:** SongKiem (repo `K5-L3-Track5-DAY01-SongKiem-DataGovernance`)
- **Lớp:** K5 · L3 · Track 5 (Data & AI Governance)
- **Ca được giao:** Ca 1 · Mars Climate Orbiter (NASA, 1999)

## Thành viên và phân công

Vai trò theo [handout 06](docs/handouts/06-capstone-lam-quen-caseco.md), khớp với [`capstone/SongKiem/cam-ket-nhom.md`](capstone/SongKiem/cam-ket-nhom.md). Nhóm 2 người: Trưởng nhóm kiêm các vai còn lại, Steward giữ riêng một vai.

| STT | Họ và tên | MSSV | Vai trò | Phần việc phụ trách |
|---:|---|---|---|---|
| 1 | Nguyễn Khôi Nguyên | 2A202603453 | Trưởng nhóm; kiêm Người trình bày, Phụ trách quyền riêng tư, Phụ trách rủi ro AI | Giữ tiến độ, tạo repo và nộp bài; dòng thời gian, Phần A và Phần B của `REPORT.md`; dòng Luật 91/2025 trong `ban-do-vai-tro.md`; trình bày 2 phút |
| 2 | Phí Hoàng Nam | 2A202603435 | Steward dữ liệu | Giữ định nghĩa và ngưỡng trong bài (ngưỡng các thẻ kiểm soát, "thế nào là đúng" trong `ban-do-vai-tro.md`); đối chiếu số liệu lab mở rộng (`starter.ipynb`, `lab-mo-rong-caseco.md`) và số trang trích báo cáo MIB |

## INDIVIDUAL

### NguyenKhoiNguyen-2A202603453

- **Phần tôi đã đóng góp:** Dựng dòng thời gian ca Mars Climate Orbiter và Phần A của `REPORT.md`; chạy lại toàn bộ `starter.ipynb` trên dữ liệu khớp MANIFEST, sửa ba chỗ lệch số trong lab mở rộng (biến động tuần 02/03 và 09/03 sau quy đổi là +0,8% và +0,2%; trung vị `amount` W03 trước đổi là ~111.200; phần giảm ~44 triệu trên dashboard gần như toàn bộ do W03 sai đơn vị); ghép bài vào repo bản mới và nộp.
- **Điều tôi học được:** Ở cả ca Mars Climate Orbiter lẫn vụ kênh Ví của CaseCo, lỗi đều được *thấy* rất sớm (4/1999; cảnh báo ETL sau chưa đầy 1 ngày), nhưng không có chức danh nào được giao quyền ra quyết định chính thức từ tín hiệu đó. Công cụ giám sát chỉ có ích khi đi kèm một người ký và một ngưỡng buộc phải dừng.

### PhiHoangNam-2A202603435

- **Phần tôi đã đóng góp:** Giữ vai Steward dữ liệu của nhóm: rà lại các ngưỡng trong 3 thẻ kiểm soát (sai lệch ±10% so với telemetry, tỉ số 4,2–4,7 cho dấu vết lbf·s, số dư vượt 3σ ở 2 lần AMD liên tiếp, cận điểm 226 ± 25 km) để mỗi ngưỡng đều kiểm tra được bằng máy; soát phần "Thế nào là đúng?" trong `ban-do-vai-tro.md` (lệch sổ cái ±2%, đủ trường ≥ 99,5%); đối chiếu các trang trích từ báo cáo MIB (tr.13–14, 18, 19, 21–23) với bản gốc.
- **Điều tôi học được:** Một quy tắc chỉ có tác dụng khi có người được giao quyền buộc thực hiện nó. Đặc tả SIS đã yêu cầu N·s và quy trình ISA đã có sẵn, nhưng không ai chịu trách nhiệm kích hoạt, nên sai lệch thấy từ 4/1999 vẫn không thành quyết định. Vì vậy với mỗi ngưỡng, nhóm phải ghi kèm người ký. 
