<p align="center">
  <img src="docs/assets/hero.svg" alt="Data Governance · Track 5 · Ngày 1" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-2e548a?style=flat-square">
  <img alt="DuckDB" src="https://img.shields.io/badge/DuckDB-SQL-c83538?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%201-667085?style=flat-square">
</p>

<h3 align="center">Dữ liệu sai hiếm khi vì thiếu công cụ.<br>Thường là vì <em>không ai được giao quyền quyết định</em>.</h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe) và mọi số liệu về CaseCo là giả lập. Ba ca trong [`docs/ho-so-ca/`](docs/ho-so-ca/) là sự kiện có thật, có ghi nguồn.

Trong 3 giờ bạn sẽ phân biệt **governance** với **management**, gán đúng **owner / steward / custodian / consumer**, đọc một sự cố thật theo chuỗi *lỗi tồn tại → có người thấy → quyết định chính thức*, và viết **thẻ kiểm soát** kiểm tra được.

**Dành cho ai:** học viên không cần nền kỹ thuật. Phần chính làm trên giấy; notebook là phần mở rộng cho ai muốn tự tra dữ liệu.

**Sau buổi học bạn làm được:**
- chỉ ra *quyết định nào* bị thiếu đằng sau một sự cố dữ liệu, thay vì chỉ nêu lỗi kỹ thuật;
- giao quyết định đó cho *một chức danh* cụ thể (owner, steward, custodian hay consumer);
- viết thẻ kiểm soát có ngưỡng, người ký, cách tự động và bằng chứng, rồi tính xem có đáng làm không.

Mục tiêu không phải tìm ra lỗi kỹ thuật, mà là **gọi đúng quyết định bị thiếu, giao cho đúng người, và đặt kiểm soát** có ngưỡng, người ký, cách tự động và bằng chứng.

## Bạn sẽ nhìn thấy gì

Lab mở rộng dùng dữ liệu giả lập của CaseCo. Mỗi hình dưới đây là **một dòng lệnh** (`L.viz.…`). Xem [`example.ipynb`](example.ipynb) (đã chạy sẵn, không có lời giải) để biết dữ liệu trông ra sao.

<table>
<tr>
<td width="50%"><img src="docs/assets/revenue-drop.png" alt="Doanh thu kênh Ví theo đối tác trên dashboard"></td>
<td width="50%"><img src="docs/assets/etl-log.png" alt="Nhật ký chạy job ETL theo trạng thái"></td>
</tr>
<tr>
<td><sub><b>Con số ai cũng thấy.</b> <code>L.viz.revenue_weekly(con)</code>: dashboard báo doanh thu kênh Ví giảm 18%. Khách bỏ đi thật, hay con số sai?</sub></td>
<td><sub><b>Tín hiệu ít ai đọc.</b> <code>L.viz.etl_status(con)</code>: màn hình giám sát xanh suốt, không báo lỗi lần nào. Xanh có nghĩa là dữ liệu đúng không?</sub></td>
</tr>
</table>

## Bắt đầu: 3 lệnh, làm **trước buổi học**

```bash
pip install -r requirements.txt          # 1. cài thư viện (duckdb, pandas, matplotlib, jupyterlab)
python scripts/prepare_data.py           # 2. kiểm tra dữ liệu với MANIFEST, nạp vào DuckDB
python check_setup.py                    # 3. kiểm tra: in "Sẵn sàng" là xong
```

Rồi mở notebook:

```bash
jupyter lab starter.ipynb
```

> [!TIP]
> Dữ liệu đã nằm sẵn trong `data/`, không cần mạng. Phần chính của buổi học làm **trên giấy**; notebook là lab mở rộng cho nhóm làm xong sớm hoặc làm ở nhà.

## Luồng của buổi học

```mermaid
flowchart LR
    O["0:00 Mở đầu<br/>bình chọn"] --> V1["Vòng 1<br/>ai quyết định?"]
    V1 --> V2["Vòng 2<br/>một dòng RACI"]
    V2 --> V3["Vòng 3<br/>ca nào thiếu gì?"]
    V3 --> L["1:20 Lab<br/>mổ xẻ sự cố<br/>+ 3 thẻ kiểm soát"]
    L --> C["2:10 Capstone<br/>làm quen CaseCo"]
    C --> X["2:45 Chốt bài<br/>phiếu ra lớp"]
```

| Giờ | Phần | Tài liệu |
|---|---|---|
| 0:00–0:10 | Mở đầu, bình chọn "Governance dữ liệu là việc của phòng IT" | [Hồ sơ CaseCo](docs/handouts/01-ho-so-caseco.md) |
| 0:10–0:30 | Vòng 1 · Ai quyết định? | [handout 02](docs/handouts/02-vong-1-ai-quyet-dinh.md) |
| 0:30–0:50 | Vòng 2 · Một dòng RACI | [handout 03](docs/handouts/03-vong-2-mau-raci.md) |
| 0:50–1:10 | Vòng 3 · Ca nào thiếu gì? | [handout 04](docs/handouts/04-vong-3-the-ca.md) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | Lab · Mổ xẻ một sự cố | [handout 05](docs/handouts/05-lab-phieu-mo-xe.md), [hồ sơ ca](docs/ho-so-ca/) |
| 2:10–2:45 | Capstone · Làm quen CaseCo | [handout 06](docs/handouts/06-capstone-lam-quen-caseco.md) |
| 2:45–3:00 | Chốt bài, phiếu ra lớp | [handout 07](docs/handouts/07-phieu-ra-lop-va-thang-cham.md) |

Trích luật: [Luật Dữ liệu 60/2024](docs/handouts/08-trich-luat-du-lieu-60-2024.md), [Luật BVDLCN 91/2025](docs/handouts/09-trich-luat-bao-ve-du-lieu-ca-nhan-91-2025.md) · Lab dạng web: [`docs/lab/lab-ngay-1.html`](docs/lab/lab-ngay-1.html) (mở bằng trình duyệt).

### Lab mở rộng · Vụ doanh thu kênh Ví "giảm 18%"

| Bước | Bạn làm gì | Câu cần trả lời bằng bằng chứng |
|---|---|---|
| **1** | đọc dashboard, giao dịch, log ETL, ticket, email | lỗi gì tồn tại, từ ngày nào? |
| **2** | xếp 12 thẻ sự kiện thành timeline | ai đã thấy, khi nào, và quyết định nào không được ra? |
| **3** | điền vai trò cho danh mục tài sản dữ liệu | ai là owner, steward, custodian, consumer? |
| **4** | ước chi phí `C = C_hỏng + C_làm_lại + C_cơ_hội` | mỗi tham số lấy từ nguồn nào, giả định gì? |
| Mở rộng | Friday Afternoon Measurement trên 100 bản ghi | tỉ lệ bản ghi sạch là bao nhiêu? |

## Luật chơi

> [!IMPORTANT]
> - **Không đưa dữ liệu cá nhân thật** (của bạn, đồng nghiệp, khách hàng) vào bài, notebook hay prompt cho agent.
> - Mỗi kết luận phải **trỏ tới bằng chứng**: một chi tiết có ngày hoặc nguồn trong hồ sơ ca, email, ticket hay log.
> - Vai trò ghi **một chức danh**, không ghi "phòng IT" hay "cả nhóm".
> - Thẻ kiểm soát phải có **ngưỡng, người ký, cách tự động, bằng chứng**. "Nâng cao nhận thức" không đạt.
> - Được dùng agent để hỏi và hiểu. Bài được chấm cả phần trình bày và lý lẽ của nhóm; agent không điền thay phiếu hay thẻ.

## Chấm điểm

Lab chấm theo nhóm, **100 điểm**: quyết định bị thiếu 20 · bằng chứng 15 · vai trò 15 · kiểu hỏng 10 · chi phí 10 · thẻ kiểm soát 20 · đáng làm không 10. Phiếu ra lớp chấm cá nhân 0/1/2. Chi tiết: **[`Rubric.md`](Rubric.md)**.

## Nộp bài

### Tên repo nhóm

Trưởng nhóm tạo một repo cho cả nhóm theo mẫu `K5-L3-Track5-DAY01-TenNhom-DataGovernance`.

Thay `TenNhom` bằng tên nhóm viết liền, không dấu, không khoảng trắng. Ví dụ `K5-L3-Track5-DAY01-NhomSaoMai-DataGovernance`. [Quy ước chung về repo lab và bài nộp](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).

Điền [`TEAM.md`](TEAM.md) ở gốc repo nhóm với họ tên, MSSV, vai trò và phần việc của từng thành viên. Mỗi bạn tự ghi phần đóng góp và điều đã học trong mục `INDIVIDUAL`.

### Tệp cần nộp

Mỗi nhóm tạo thư mục `capstone/<ten-nhom>/` (trong repo nhóm hoặc nơi giảng viên chỉ định):

```text
REPORT.md            phiếu mổ xẻ (Phần A) + 3 thẻ kiểm soát (Phần B), theo REPORT_TEMPLATE.md
cam-ket-nhom.md      bản cam kết nhóm (handout 06)
ban-do-vai-tro.md    bản đồ vai trò hai bảng (handout 06)
```

Kiểm tra trước khi nộp: `python -c "import labkit as L; L.check_submission('capstone/<ten-nhom>')"`. Phiếu ra lớp nộp cá nhân.

## Bản đồ repo

```text
starter.ipynb      lab mở rộng (trống)               example.ipynb     bản mẫu ĐÃ CHẠY, chỉ phần khảo sát
labkit/            data · viz · submit   (docstring Google-style; help(L.connect))
scripts/prepare_data.py      kiểm tra MANIFEST, nạp dữ liệu
check_setup.py     kiểm tra môi trường              data/   dữ liệu giả lập CaseCo + MANIFEST
AGENTS.md          dành cho agent đang giúp bạn     REPORT_TEMPLATE.md  mẫu báo cáo
Rubric.md          cách chấm điểm
docs/handouts/     9 handout của buổi               docs/ho-so-ca/  3 ca thật có nguồn
docs/lab/          bản lab dạng web
```

## Dữ liệu

**CaseCo** là công ty giả lập. Dữ liệu sinh bằng seed cố định, gồm giao dịch, bảng doanh thu dashboard, sổ cái, bảng tham chiếu, email, ticket, log ETL, thẻ sự kiện, danh mục tài sản và tham số chi phí. Danh sách tệp, cột và cách kiểm tra: **[`data/README.md`](data/README.md)**.

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `ModuleNotFoundError: duckdb` | thiếu thư viện | `pip install -r requirements.txt` |
| `CẢNH BÁO: dữ liệu KHÁC manifest` | tệp trong `data/` bị sửa hoặc thiếu | `git checkout -- data/`, nếu vẫn lỗi báo giảng viên |
| `ResourceInUseException` | còn kết quả `execute()` chưa đọc | dùng `con.sql(...).df()` như trong notebook |
| `Catalog Error: Table ... does not exist` | gõ sai tên view | xem `L.TABLES` |
| `check_submission` báo thiếu tệp hoặc còn "…" | bài chưa đủ | điền hết chỗ trống rồi kiểm tra lại |

</details>

## Ghi công

Ba ca có thật: Mars Climate Orbiter (NASA, 1999), London Whale (JPMorgan, 2012), Robodebt (Úc, 2016–2020); nguồn ghi trong từng tệp ở [`docs/ho-so-ca/`](docs/ho-so-ca/). Trích luật từ văn bản chính thức (xem handout 08, 09). VinUniversity · AI20K · Track 5.

## Góp ý sau buổi lab

Sau buổi lab, bạn có thể chia sẻ phần hướng dẫn còn khó hiểu và đề xuất cải thiện qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform). Chọn mục theo hướng dẫn của Lab Coach vì form dùng chung cho nhiều lớp.
