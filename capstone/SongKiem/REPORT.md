# Báo cáo nhóm · Mổ xẻ một sự cố

- **Nhóm:** SongKiem
- **Thành viên:** Nguyễn Khôi Nguyên, 2A202603453 (Trưởng nhóm); Phí Hoàng Nam, 2A202603435 (Steward dữ liệu)
- **Ca được giao:** Ca 1 · Mars Climate Orbiter (NASA, 1999)

> Viết theo lối "không đổ lỗi": nhóm tìm quyết định và quy trình còn thiếu, không tìm người để trách. Mọi chỗ chỉ người đều ghi bằng chức danh.

**Quy ước trích nguồn**

| Mã | Nguồn |
|---|---|
| HS | Hồ sơ ca trong repo: `docs/ho-so-ca/mars-climate-orbiter.md` |
| TV3 | Thẻ ca trong `docs/handouts/04-vong-3-the-ca.md` (dòng "Tàu Mars Climate Orbiter") |
| MIB tr.X | NASA, *Mars Climate Orbiter Mishap Investigation Board Phase I Report*, 10/11/1999, trang X (bản PDF ghi trong HS) |
| NG1 | JPL, trang nhiệm vụ Mars Climate Orbiter (ngày phóng 11/12/1998): jpl.nasa.gov/missions/mars-climate-orbiter |
| NG2 | CNN, 1999, trích lời NASA/JPL: "NASA lost a $125 million Mars orbiter" (lưu tại nces.ed.gov/pubs2009/metadata/exhibit1_1.asp); IEEE Spectrum, *Why the Mars Probe went off course* |
| NG3 | Chi phí chương trình Mars Surveyor '98 (tàu quỹ đạo + tàu đổ bộ): 327,6 triệu USD = 193,1 phát triển + 91,7 phóng + 42,8 vận hành (NSTA case study *Lost in Space*, phần III) |

## Tóm tắt cho lãnh đạo

- **Kết luận:** Tàu mất không phải vì "lỗi đổi đơn vị" mà vì từ tháng 4/1999 sai lệch quỹ đạo đã được thấy, nhưng không chức danh nào được giao quyền và nghĩa vụ quyết định đưa sai lệch đó vào quy trình bất thường chính thức (ISA), buộc đối chiếu file "Small Forces" với đặc tả giao tiếp SIS, và quyết định có chạy TCM-5 hay không.
- **Con số đáng chú ý nhất:** sai lệch tồn tại khoảng 5,5 tháng từ lúc được thấy (4/1999) đến lúc tìm ra nguyên nhân (29/9/1999); thiệt hại trực tiếp 125 triệu USD (giá trị tàu NASA/JPL công bố), có thể tới khoảng 164 triệu USD nếu tính phần chia chi phí chương trình.
- **Đề nghị:** Kỹ sư trưởng hệ thống nhiệm vụ phê duyệt Thẻ 1 (kiểm tra đơn vị tự động tại điểm nhận file giữa hai hệ thống) và Thẻ 2 (tự mở phiếu ISA khi số dư vượt ngưỡng) trước ngày 03/12/1999, ngày Mars Polar Lander hạ cánh với cùng đội điều hướng; Giám đốc dự án ký Thẻ 3 (cổng đi/không đi) trong cùng hạn.

## Dòng thời gian

Thời gian phát hiện: lỗi có từ giai đoạn bay hành trình (sau 11/12/1998); được **thấy** từ tháng 4/1999; được **xác định nguyên nhân chính thức** ngày 29/9/1999. Khoảng "thấy → quyết định" là khoảng 5,5 tháng, trong đó không có quyết định chính thức nào.

| Ngày | Sự kiện | Ai thấy hoặc làm (chức danh) | Nguồn (tệp, dòng) |
|---|---|---|---|
| 11/12/1998 | Phóng tàu; bắt đầu bay hành trình, các lần xả mômen động lượng (AMD) dùng file Small Forces | Đội vận hành tàu của nhà thầu | NG1; MIB tr.16 |
| Từ giai đoạn bay hành trình | **Lỗi bắt đầu:** phần mềm mặt đất của nhà thầu xuất xung lực theo lbf·s, trong khi SIS yêu cầu N·s | Kỹ sư phần mềm mặt đất của nhà thầu (bên tạo file) | HS dòng "Sự kiện"; MIB tr.16–17 |
| 4/1999 | **Được thấy:** đội điều hướng nhận ra mô hình hóa các lần AMD có sai lệch | Kỹ sư điều hướng (đội điều hướng JPL) | HS ("nhận thấy từ tháng 4/1999"); MIB tr.18 |
| Xuân–hè 1999 | Lo ngại tồn tại ở cấp làm việc; trao đổi bằng email thay vì quy trình ISA chính thức; số dư sau AMD chỉ báo không chính thức | Kỹ sư điều hướng, đội vận hành tàu | HS; TV3; MIB tr.13, tr.22 |
| 15/9/1999 | TCM-4 được thiết kế để cận điểm đầu tiên ở 226 km; ước tính sau đó còn 150–170 km | Đội điều hướng | MIB tr.13 |
| Trước MOI | TCM-5 được cân nhắc nhưng không thực hiện vì lịch MOI trên tàu được ưu tiên | Đội điều hành nhiệm vụ | MIB tr.19 |
| 23/9/1999 | MOI: khoảng 1 giờ trước còn ước 110 km (ngưỡng sống sót 80 km); thực tế khoảng 57 km. **Tàu mất** | Đội điều hành nhiệm vụ | HS ("mất ngày 23/9/1999"); MIB tr.13–14 |
| 29/9/1999 | **Được xác định nguyên nhân:** tìm ra lỗi file Small Forces | Nhóm rà soát sau sự cố | MIB tr.14 |
| 10/11/1999 | **Được xử lý chính thức:** Ban điều tra công bố báo cáo giai đoạn I, nêu nguyên nhân gốc và 8 nguyên nhân góp phần | Ban điều tra sự cố (MIB) | HS dòng "Mốc"; MIB tr.6–7 |

## Phần A · Phiếu mổ xẻ

| # | Câu hỏi | Trả lời | Bằng chứng (tệp, ngày, dòng) |
|---|---|---|---|
| 1 | Tóm tắt sự cố trong một câu | Một file số liệu giữa hai hệ thống ghi sai đơn vị suốt nhiều tháng; sai lệch quỹ đạo được thấy từ 4/1999 nhưng chỉ được bàn qua email, không ai ra quyết định chính thức, nên tàu đi quá thấp và bị mất ngày 23/9/1999. | HS dòng "Sự kiện"; MIB tr.13–14, tr.22 |
| 2 | Lỗi gì tồn tại? | File "Small Forces" (SM_FORCES) do phần mềm mặt đất của nhà thầu tạo ghi xung lực theo lbf·s, trong khi đặc tả giao tiếp SIS yêu cầu N·s (1 lbf·s ≈ 4,45 N·s). Mô hình quỹ đạo vì vậy tính sai tác động của mỗi lần AMD; sai số cộng dồn qua cả hành trình. Đây là lỗi tại **điểm hai hệ thống trao đổi số liệu**, không có bước nào đối chiếu file với SIS trước khi dùng. | HS; MIB tr.6 (nguyên nhân gốc), tr.16–17 (yêu cầu N·s trong SIS) |
| 3 | Ai đã thấy, khi nào? | **Kỹ sư điều hướng** (bên dùng số liệu) thấy mô hình AMD sai từ **4/1999**; suốt xuân–hè 1999 lo ngại ở cấp làm việc, chỉ trao đổi qua email với **đội vận hành tàu của nhà thầu**. Ngay trước MOI, ước tính cận điểm tụt từ 226 km xuống 150–170 km rồi khoảng 110 km: đây là lần "thấy" thứ hai, rõ bằng số, vẫn không thành quyết định. | HS ("từ tháng 4/1999", "trao đổi qua email"); MIB tr.13, tr.18, tr.22 |
| 4 | Quyết định nào đã không được ra? | **Không ai quyết định chính thức rằng sai lệch mô hình AMD (thấy từ 4/1999) là một bất thường phải mở phiếu ISA, phải dừng dùng file Small Forces cho tới khi đối chiếu xong với SIS, và phải chạy TCM-5 nếu chưa đóng được phiếu.** Chuỗi ba bước đứt ở **bước 3**: lỗi tồn tại (có) → có người thấy (có, 4/1999) → quyết định chính thức (không). Quy trình ISA có sẵn nhưng không ai được giao nghĩa vụ kích hoạt và kết luận nó. | HS ("không vào quy trình xử lý bất thường chính thức"); TV3; MIB tr.19 (TCM-5 không chạy), tr.22 (dựa vào email thay vì ISA) |
| 5 | Vai trò nào lẽ ra phải ra quyết định đó? Ghi một chức danh và lý do | **Owner** của dữ liệu giao tiếp giữa tàu và điều hướng: **Kỹ sư trưởng hệ thống nhiệm vụ MCO phía JPL (Mission Systems Engineer)**, người giữ quyền với đặc tả SIS. Lý do: (a) quyết định cần ra là quyết định có giải trình (coi sai lệch là bất thường, dừng dùng file, đòi TCM-5), không phải việc vận hành; (b) kỹ sư điều hướng là **consumer**: thấy và báo, nhưng không có quyền buộc nhà thầu sửa; (c) đội vận hành tàu của nhà thầu là **custodian/bên tạo file**: chạy phần mềm, không được tự quyết số liệu đó "đúng"; (d) báo cáo điều tra nêu chính chức năng kỹ thuật hệ thống là chỗ thiếu (nguyên nhân góp phần số 4), tức chỗ "giữ giao diện" không có người chịu trách nhiệm. Không ghi "phòng kỹ thuật" hay "IT". | MIB tr.16 (SIS là quy tắc của giao diện), tr.21 (nguyên nhân góp phần 4: kỹ thuật hệ thống), tr.22 (giao tiếp giữa các đội) |
| 6 | Gần với kiểu hỏng nào trong 5 kiểu? Dấu hiệu nào lẽ ra đo được từ trước? | **Kiểu 2 · Chính sách không ai thực thi.** Hai quy tắc có trên giấy: SIS bắt buộc N·s và quy trình ISA bắt buộc ghi nhận bất thường; không ai buộc làm theo cả hai. (Có nét **Kiểu 3 · Steward kiêm nhiệm**: đội điều hướng thiếu người, MIB tr.23.) **Dấu hiệu đo được từ trước:** (1) số dư quỹ đạo sau mỗi lần AMD lệch một chiều, có từ 4/1999; (2) ước tính cận điểm trượt 226 → 150–170 → 110 km trước MOI; (3) chỉ số "số vấn đề điều hướng bàn qua email / số phiếu ISA đã mở" lớn hơn 0 mà phiếu ISA bằng 0; (4) tỉ số giữa giá trị trong file và giá trị kỳ vọng gần 4,45, đúng hệ số lbf·s/N·s. | MIB tr.13 (số dư báo không chính thức; cận điểm), tr.18 (4/1999), tr.22 (email thay ISA), tr.23 (thiếu người); HS |
| 7 | Thiệt hại theo 3 loại | **Trực tiếp:** mất tàu MCO **125 triệu USD** (con số NASA/JPL công bố); khoảng ước **125–164 triệu USD**, cận trên = một nửa chi phí chương trình 327,6 triệu USD (giả định chia đều cho 2 tàu). **Làm lại:** điều tra và rà soát **0,6–2,2 triệu USD** (giả định: 3 nhóm điều tra × 8–15 người × 6–8 tuần × 40 giờ × 100–150 USD/giờ), chưa tính việc soát lại quy trình điều hướng cho Mars Polar Lander. **Cơ hội bị lỡ:** mất **687 ngày** (một năm sao Hỏa) quan sát khí hậu theo kế hoạch, và mất vai trò trạm chuyển tiếp liên lạc cho tàu đổ bộ; không quy ra tiền vì không có số liệu đáng tin. | NG2 (125 triệu USD; 3 nhóm điều tra); NG3 (327,6 triệu USD); HS dòng "Mốc" (báo cáo 10/11/1999) |

## Phần B · Thẻ kiểm soát

Giả định chung cho phần "Đáng làm không" (tiền USD năm 1999): đơn giá kỹ sư 100–150 USD/giờ; thiệt hại nếu xảy ra lấy cận dưới 125 triệu USD (NG2); xác suất là ước đoán của nhóm.

### Thẻ 1

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Kiểm tra đơn vị và khoảng giá trị tự động cho mọi file Small Forces trước khi nạp vào phần mềm điều hướng |
| Đặt ở đâu | Điểm hai hệ thống trao đổi số liệu: bước nhận file từ phần mềm mặt đất của nhà thầu vào phần mềm quỹ đạo của JPL |
| Ngưỡng hoặc điều kiện | File bị **từ chối** nếu một trong ba điều kiện đúng: (a) phần đầu file không khai báo đơn vị `N·s` đúng SIS; (b) xung lực trong file lệch quá ±10% so với giá trị tính độc lập từ telemetry của chính lần AMD đó; (c) tỉ số giữa giá trị file và giá trị kỳ vọng nằm trong 4,2–4,7 (dấu vết lbf·s). Có/không, kiểm được bằng máy |
| Người ký (một chức danh) | Kỹ sư trưởng hệ thống nhiệm vụ MCO phía JPL (owner của đặc tả SIS); chỉ người này được ký ngoại lệ cho phép nạp file bị từ chối |
| Tự động thế nào | Script kiểm tra chạy ngay khi file đến; file lỗi bị chặn, không vào phần mềm quỹ đạo; hệ thống tự mở phiếu ISA gắn tên file và gửi tới người ký. Không cần họp |
| Bằng chứng để lại | Log kiểm tra cho từng file (tên file, giờ, đơn vị khai báo, tỉ số, kết quả đạt hoặc chặn), số phiếu ISA tự mở, bản ghi chữ ký ngoại lệ nếu có |
| Đáng làm không (chi phí × số lần chạy so với xác suất × thiệt hại; giả định) | **Chi phí:** dựng 80–160 giờ × 100–150 USD = **8.000–24.000 USD**; chạy tự động, mỗi lần gần 0, cộng khoảng 0,5 giờ xem xét cho mỗi lần chặn (giả định 5 lần/năm = 250–375 USD). Số lần chạy: khoảng 300 file/năm (giả định một file cho mỗi lần AMD, gần như hằng ngày). **Rủi ro:** xác suất lỗi giao diện không bị phát hiện 1–5%/năm (ước đoán) × 125 triệu USD = **1,25–6,25 triệu USD/năm**. Chi phí nhỏ hơn rủi ro khoảng 50–250 lần: **đáng làm** |

### Thẻ 2

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Tự mở phiếu ISA khi số dư quỹ đạo sau AMD vượt ngưỡng, có hạn kết luận |
| Đặt ở đâu | Dùng dữ liệu: bước giải quỹ đạo của đội điều hướng sau mỗi lần AMD |
| Ngưỡng hoặc điều kiện | Mở phiếu ISA khi (a) số dư vận tốc sau AMD vượt 3σ ở **2 lần AMD liên tiếp**, hoặc (b) 5 lần AMD liên tiếp có số dư cùng dấu (lệch một chiều), hoặc (c) ước tính cận điểm MOI lệch hơn 25 km so với kế hoạch. Phiếu phải có kết luận ký trong **5 ngày làm việc**; quá hạn thì tự chuyển lên Giám đốc dự án |
| Người ký (một chức danh) | Kỹ sư trưởng hệ thống nhiệm vụ MCO phía JPL: ký kết luận đóng phiếu (quá hạn mới chuyển lên Giám đốc dự án) |
| Tự động thế nào | Phần mềm điều hướng tính số dư sau mỗi lần giải quỹ đạo, tự so ngưỡng và tự tạo phiếu trong hệ thống ISA; email chỉ là thông báo, không thay phiếu. Hệ thống tự đếm hạn và tự chuyển cấp |
| Bằng chứng để lại | Phiếu ISA có số hiệu, ngày mở, dữ liệu số dư đính kèm, kết luận và chữ ký; báo cáo tuần tự động "số phiếu mở / quá hạn" |
| Đáng làm không | **Chi phí:** dựng 40–80 giờ × 100–150 USD = **4.000–12.000 USD**; mỗi lần kích hoạt khoảng 4 giờ phân tích × 150 USD = 600 USD, giả định 5–10 lần/năm = 3.000–6.000 USD; tổng **7.000–18.000 USD/năm**. **Rủi ro:** như Thẻ 1, **1,25–6,25 triệu USD/năm**. Đáng làm; thẻ này còn bắt được các lỗi khác ngoài lỗi đơn vị (mô hình tàu sai, lực nhỏ chưa tính) |

### Thẻ 3

| Mục | Nội dung |
|---|---|
| Tên kiểm soát | Cổng đi/không đi bắt buộc trước MOI và mỗi lần hiệu chỉnh quỹ đạo (TCM) |
| Đặt ở đâu | Dùng dữ liệu: bước phê duyệt chuỗi lệnh trước các thao tác bay trọng yếu (TCM, MOI) |
| Ngưỡng hoặc điều kiện | Chuỗi lệnh MOI chỉ được gửi lên tàu khi cả hai điều kiện đúng: (a) **không còn phiếu ISA điều hướng nào đang mở**; (b) ước tính cận điểm nằm trong **226 ± 25 km**. Nếu (b) sai, hệ thống buộc có quyết định ký "chạy TCM-5" hoặc "chấp nhận rủi ro" kèm lý do |
| Người ký (một chức danh) | Giám đốc dự án MCO phía JPL (Project Manager) |
| Tự động thế nào | Hệ thống quản lý chuỗi lệnh khóa nút gửi lên tàu cho tới khi đọc được hai điều kiện từ hệ thống ISA và phần mềm điều hướng, hoặc có chữ ký điện tử của người ký. Không dựa vào cuộc họp |
| Bằng chứng để lại | Bản ghi cổng đi/không đi có thời điểm, giá trị cận điểm, danh sách phiếu ISA, quyết định và chữ ký điện tử |
| Đáng làm không | **Chi phí:** dựng 40 giờ × 100–150 USD = **4.000–6.000 USD**; mỗi lần chạy khoảng 1 giờ xem xét × 150 USD, khoảng 6 lần/nhiệm vụ (TCM-1 đến TCM-5 và MOI) = 900 USD; tổng dưới **7.000 USD**. **Rủi ro:** xác suất vào quỹ đạo sai mà không ai chặn 1–5% (ước đoán) × 125 triệu USD = **1,25–6,25 triệu USD**. Đáng làm, nhưng đây là lưới chặn cuối: bắt muộn, chỉ còn TCM-5 để cứu |

## Đề xuất của nhóm

Kiểm soát nhóm đề cử là **Thẻ 1 · kiểm tra đơn vị tự động tại điểm nhận file**. Nó không phải thẻ rẻ nhất trên giấy (Thẻ 3 rẻ hơn vài nghìn USD), nhưng là thẻ rẻ nhất **mà vẫn chặn được sự cố từ gốc**: lỗi bị chặn ngay ở lần AMD đầu tiên sau phóng, tức sớm hơn khoảng 9 tháng so với lúc tàu mất, trong khi Thẻ 3 chỉ bắt được ở những ngày cuối, khi còn đúng một cơ hội TCM-5. Chi phí chạy gần bằng 0 vì máy làm; người duy nhất phải ra quyết định là chủ của đặc tả SIS, đúng chỗ báo cáo điều tra chỉ ra là đang trống (MIB tr.21).

| Việc cần làm | Chủ trì (một chức danh) | Hạn | Ưu tiên (cao, vừa, thấp) |
|---|---|---|---|
| Giao chính thức quyền owner đặc tả SIS và quyền ký ngoại lệ file giao tiếp | Giám đốc dự án MCO phía JPL | 19/11/1999 | Cao |
| Dựng và bật Thẻ 1 cho mọi file giao tiếp giữa nhà thầu và JPL, chạy lại trên toàn bộ file của Mars Polar Lander | Kỹ sư trưởng hệ thống nhiệm vụ | 26/11/1999 | Cao |
| Bật ngưỡng tự mở ISA (Thẻ 2) trong phần mềm điều hướng | Trưởng nhóm điều hướng | 30/11/1999 | Cao |
| Đưa cổng đi/không đi (Thẻ 3) vào hệ thống chuỗi lệnh trước lần hạ cánh của Mars Polar Lander | Giám đốc dự án MCO phía JPL | 01/12/1999 | Vừa |
| Bổ sung nhân sự cho đội điều hướng để vai trò giữ chất lượng dữ liệu không phải kiêm nhiệm | Giám đốc chương trình sao Hỏa | 31/12/1999 | Vừa |
