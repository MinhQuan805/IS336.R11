# ĐỒ ÁN HOẠCH ĐỊNH NGUỒN LỰC DOANH NGHIỆP

> **Triển khai hệ thống ERP trên nền tảng Odoo cho DNTN In Thủy Nguyên**  
> Trường Đại học Công nghệ Thông tin – ĐHQG-HCM · IS336.R11 · Nhóm 05 sinh viên  
> Tài liệu tổng hợp nội dung đồ án, thiết kế nghiệp vụ, cấu hình hệ thống và hướng dẫn trình diễn  
> **Mốc kiểm chứng nền: 18/12/2026; cập nhật 22/12/2026 tại phần 15** · Dữ liệu giao dịch giả lập phục vụ học tập

---

## Mục lục

1. [Tổng quan và bài toán doanh nghiệp](#1-tổng-quan-và-bài-toán-doanh-nghiệp)
2. [Cơ cấu tổ chức và phạm vi](#2-cơ-cấu-tổ-chức-và-phạm-vi)
3. [Giải pháp ERP và mô hình Job Shop](#3-giải-pháp-erp-và-mô-hình-job-shop)
4. [Luồng nghiệp vụ tích hợp](#4-luồng-nghiệp-vụ-tích-hợp)
5. [Đặc tả chín quy trình nghiệp vụ](#5-đặc-tả-chín-quy-trình-nghiệp-vụ)
6. [Dữ liệu chủ và dữ liệu giao dịch](#6-dữ-liệu-chủ-và-dữ-liệu-giao-dịch)
7. [Hiện trạng triển khai Odoo](#7-hiện-trạng-triển-khai-odoo)
8. [Ca kiểm thử xuyên suốt S00033](#8-ca-kiểm-thử-xuyên-suốt-s00033)
9. [Kiểm thử ngoại lệ và kiểm soát](#9-kiểm-thử-ngoại-lệ-và-kiểm-soát)
10. [Báo cáo, KPI và phân tích](#10-báo-cáo-kpi-và-phân-tích)
11. [Kiến trúc, phương pháp triển khai, bảo mật](#11-kiến-trúc-phương-pháp-triển-khai-bảo-mật)
12. [Phân công, đánh giá và kết luận](#12-phân-công-đánh-giá-và-kết-luận)
13. [Kịch bản demo và câu hỏi bảo vệ](#13-kịch-bản-demo-và-câu-hỏi-bảo-vệ)
14. [Nguồn và điều kiện nghiệm thu](#14-nguồn-và-điều-kiện-nghiệm-thu)
15. Cập nhật kiểm chứng 22/12/2026 – sẵn sàng bảo vệ 30/12

---

## 1. Tổng quan và bài toán doanh nghiệp

### 1.1. Giới thiệu

| Thông tin | Nội dung |
|---|---|
| Doanh nghiệp | DNTN In Thủy Nguyên |
| Địa chỉ khảo sát | 138 Nguyễn Thị Minh Khai, phường Ninh Kiều, Cần Thơ |
| Lĩnh vực | Thiết kế, in ấn, gia công và giao nhận ấn phẩm |
| Quy mô đơn hàng | Khoảng 15–30 đơn/ngày theo khảo sát |
| Sản phẩm tiêu biểu | Danh thiếp, tờ rơi, poster, menu, tem nhãn, thiệp, biên nhận |
| Hiện trạng quản lý | Excel, Zalo, sổ sách, file lưu trên máy cục bộ |
| Hệ thống đề xuất | Odoo Education (Cloud ERP), phiên bản Odoo Education theo môi trường triển khai (cần xác nhận số phiên bản trên About/Settings) |

In Thủy Nguyên nhận nhiều đơn có số lượng, mẫu thiết kế, loại giấy, kỹ thuật gia công và thời hạn khác nhau. Vì khách thường chốt mẫu riêng, doanh nghiệp chủ yếu sản xuất theo đơn; một đơn hàng phải đi qua kinh doanh, thiết kế, thu ngân, kho, sản xuất và giao nhận.

### 1.2. Bài toán hiện tại (AS-IS)

| Vấn đề | Nguyên nhân | Tác động |
|---|---|---|
| Thông tin khách và đơn phân tán | Mỗi người lưu trên công cụ riêng | Trùng dữ liệu, khó biết tình trạng đơn |
| Báo giá và chiết khấu không thống nhất | Tính thủ công theo nhóm khách và số lượng | Sai giá, có thể giảm biên lợi nhuận |
| Nhầm phiên bản thiết kế | File gửi qua nhiều cuộc chat, không quản lý bản duyệt | In sai, phải làm lại |
| Không đồng bộ thông tin thu tiền | Thu ngân, thiết kế và xưởng không cùng trạng thái | Có nguy cơ sản xuất khi chưa đủ tiền |
| Kho khó đối chiếu | Ghi tiêu hao, kiểm kê, nhập hàng rời rạc | Thiếu vật tư, chậm đơn, hao hụt |
| Tiến độ xưởng khó theo dõi | Chuyển việc qua trao đổi thủ công | Tắc công đoạn, khó hẹn ngày giao |
| Giao hàng và báo cáo chậm | Không truy vết đủ chứng từ liên quan | Sai số lượng/địa chỉ; khó tổng hợp tài chính |
| Bảo trì phản ứng | Không có lịch và nhật ký tập trung | Máy hỏng làm gián đoạn nhiều đơn |

Theo khảo sát, tìm một đơn hàng cũ có thể mất **15–30 phút**. Đây là số liệu hiện trạng, **không phải kết quả đo lường trước–sau sau triển khai**.

### 1.3. Mục tiêu và giá trị kỳ vọng (TO-BE)

- Một hồ sơ khách hàng và một mã Sales Order (SO) giúp truy vết toàn bộ giao dịch.
- Bảng giá tự động theo nhóm khách, tránh tính lại bằng tay; lưu lịch sử báo giá.
- Duyệt đúng phiên bản thiết kế, kiểm tra đủ tiền và vật tư trước khi bắt đầu in.
- Kết nối kho, mua hàng, sản xuất, chất lượng, giao hàng và kế toán; giảm nhập lặp.
- Quản lý theo dữ liệu: tình trạng đơn, công nợ, tồn dự báo, tiến độ, chất lượng, chi phí, bảo trì.
- Xây dựng dữ liệu mẫu và chứng từ chạy được trong Odoo, minh chứng cả luồng chuẩn lẫn ngoại lệ.

## 2. Cơ cấu tổ chức và phạm vi

### 2.1. Mô hình tổ chức

| Bộ phận / vai trò | Trách nhiệm nghiệp vụ |
|---|---|
| Ban giám đốc | Chính sách giá, duyệt ngoại lệ, xem KPI, quyết định điều độ |
| Kinh doanh – CSKH | Nhận yêu cầu, phân loại khách, báo giá, xác nhận đơn, theo dõi giao |
| Thiết kế | Kiểm file, tạo mẫu, chỉnh sửa, quản lý phiên bản, ghi giờ công |
| Kế toán / thu ngân | Hóa đơn, nhận và đối chiếu tiền, công nợ, báo cáo |
| Kho – mua hàng | Kiểm tồn, đặt mua, kiểm nhận, cấp vật tư, kiểm kê |
| Sản xuất – quản đốc | Điều độ, xác nhận đủ điều kiện, theo dõi lệnh sản xuất |
| Tổ in / gia công / đóng gói | Thực hiện công đoạn, đo tiêu hao, kiểm chất lượng |
| Kỹ thuật – bảo trì | Duy trì thiết bị, xử lý sự cố, ghi thời gian dừng |

Mô hình dữ liệu đã có 13 hồ sơ nhân viên mô phỏng, 10 phòng ban và chức danh. Nhóm thực hành gồm năm người; số hồ sơ nhân viên không đồng nghĩa với số tài khoản Odoo trả phí hoặc số nhân sự thực tế của doanh nghiệp.

### 2.2. Phạm vi dự án

| Mã | Nghiệp vụ | Module Odoo |
|---|---|---|
| BP01 | Tiếp nhận, tư vấn, báo giá | Contacts, CRM, Sales |
| BP02 | Thiết kế, duyệt mẫu | Project, Timesheets, Documents/Chatter |
| BP03 | Thanh toán | Accounting, Invoicing |
| BP04 | Quản lý nguyên vật liệu | Inventory, Replenishment |
| BP05 | Mua hàng | Purchase, Inventory, Quality, Accounting |
| BP06 | Sản xuất, QC, gia công, đóng gói | Manufacturing (MRP), Quality, Inventory |
| BP07 | Giao hàng | Inventory, Sales, Delivery |
| BP08 | Kế toán và báo cáo | Accounting, Analytic, Spreadsheet/Dashboard |
| BP09 | Quản lý bảo trì | Maintenance, Manufacturing |

**Ngoài phạm vi nghiệm thu hiện tại:** triển khai production thực, hóa đơn điện tử thật, kết nối ngân hàng/đơn vị giao hàng thật, đồng bộ Zalo/Messenger tự động, cổng duyệt file chuyên dụng, dự báo AI, khóa cứng toàn bộ điều kiện in, xác thực đầy đủ công tác sao lưu và hồi phục. Các nội dung này là hướng phát triển, không coi là đã hoàn thành.

## 3. Giải pháp ERP và mô hình Job Shop

### 3.1. ERP trên Odoo

ERP không phải chỉ là các ứng dụng riêng lẻ; giá trị chính là cùng dùng dữ liệu chủ và luồng chứng từ. Khi xác nhận đơn bán, Odoo kết nối nhu cầu sản phẩm và dịch vụ; dịch vụ thiết kế sinh Task, sản phẩm MTO sinh nhu cầu sản xuất; giao hàng và hóa đơn liên kết với SO. Đơn mua phát sinh phiếu nhận, chất lượng nhận kho, hóa đơn nhà cung cấp; báo cáo lấy từ chứng từ gốc.

### 3.2. Kết luận về Job Shop

**Nên dùng Job Shop như mô hình tổ chức sản xuất**, không cần cài thêm phần mềm Job Shop rời. Đặc trưng của xưởng in là nhiều loại job, kích thước lô nhỏ/khác nhau, tùy biến theo đơn và có thể đi qua những công đoạn khác nhau.

| Khái niệm | Áp dụng cho xưởng in |
|---|---|
| Job Shop | Lập lịch theo công việc, dùng chung nguồn lực, linh hoạt tuyến công đoạn |
| Make-to-Order (MTO) | Tạo nhu cầu sản xuất khi xác nhận SO thành phẩm làm theo đơn |
| Make-to-Stock / Min–Max | Nguyên vật liệu tiêu chuẩn: dự trữ giấy, mực, màng, bao bì theo ngưỡng |
| Bill of Materials (BoM) | Định mức vật tư và các công đoạn cho từng sản phẩm/yield |
| Work Center | In kỹ thuật số → Gia công hoàn thiện → Đóng gói, tuyến tùy BoM |
| Work Order | Công việc thực tế ở từng công đoạn, theo dõi thời gian và chất lượng |
| Quality | Điểm kiểm tra tại nhận hàng, in, hoàn thiện, trước khi giao |

Job Shop **không phải** một app Odoo bắt buộc. Project quản lý phần thiết kế và duyệt; MRP quản lý sản xuất vật lý và tiêu hao. Không hạch toán tiêu hao vật tư trùng ở cả Project và MO.

### 3.3. Quy tắc kiểm soát

SO xác nhận giá là lời cam kết thương mại, **không phải** lệnh cho phép bắt đầu in. MTO có thể sinh MO ngay khi Confirm SO, kể cả khi chưa duyệt mẫu hoặc thu đủ tiền. Điều kiện giải phóng sản xuất:

1. Mẫu đúng phiên bản mới nhất đã được khách xác nhận hoặc file đã kiểm và duyệt.
2. Hóa đơn đã đối chiếu thu đủ, residual = 0; trạng thái đang thanh toán chưa đủ bằng chứng.
3. Kho kiểm đủ vật tư và có thể giữ hàng theo kế hoạch sản xuất.
4. Quản đốc kiểm tra không có Hold, máy và năng lực đáp ứng.

Trong môi trường hiện tại, đây là cổng kiểm soát **thủ công** qua người phụ trách, hoạt động và trạng thái liên quan; không khẳng định đã khóa tự động trường hợp nào cũng không thể bấm Start. Điểm QC cấu hình có kiểm tra bắt buộc trong công đoạn được thực nghiệm; cần kiểm mọi nhánh trước production.

## 4. Luồng nghiệp vụ tích hợp

```mermaid
flowchart LR
  A["CRM: yêu cầu khách"] --> B["Sales: báo giá và chốt SO"]
  B --> C["Project: thiết kế / kiểm file"]
  C --> D{"Mẫu mới nhất<br/>đã duyệt?"}
  D -- Chưa --> C
  D -- Có --> E["Accounting: hóa đơn & đối chiếu tiền"]
  E --> F{"Đủ 100% tiền?"}
  F -- Chưa --> E
  F -- Có --> G{"Kho: đủ vật tư?"}
  B -. MTO: sinh nhu cầu .-> I["MRP: MO (chờ giải phóng)"]
  G -- Không --> H["Purchase: RFQ → PO → nhận & QC"]
  H --> G
  G -- Có --> I
  I --> J["In → gia công → QC → đóng gói"]
  J --> K{"QC đạt?"}
  K -- Không --> L["Quality alert / làm lại"]
  L --> J
  K -- Có --> M["Inventory: giao hàng"]
  M --> N["Kế toán / báo cáo"]
  O["Maintenance: thiết bị"] -. Hỗ trợ năng lực .-> J
```

> Sơ đồ tổng thể trên là sơ đồ luồng giải thích dễ đọc, không thay thế BPMN chi tiết trong file BPMNs.drawio. Nhánh hóa đơn đại diện luồng chuẩn: Design approval → Invoice/Payment → Release. Các bản ghi MO có thể đã tồn tại trước đó.

**Các điểm tích hợp bắt buộc:**

| Từ | Đến | Quan hệ chứng từ / ý nghĩa |
|---|---|---|
| CRM | Sales | Cơ hội → báo giá, lịch sử và người phụ trách |
| Sales | Project | Dòng dịch vụ → task liên kết đơn |
| Sales | Accounting | SO → hóa đơn, số tiền cần thu |
| Sales | Manufacturing/Inventory | Route MTO → MO; tạo phiếu giao |
| Inventory | Purchase | Thiếu nguyên liệu → đề xuất mua/Min–Max |
| Purchase | Inventory/Quality | PO → nhận hàng → kiểm chất lượng |
| Purchase | Accounting | PO/Receipt → vendor bill, đối chiếu số lượng/giá trị |
| Manufacturing | Inventory/Quality | BoM → tiêu hao, sản lượng, QC/alert, thành phẩm |
| Inventory | Accounting/Reports | Giao hàng, stock move, định giá tùy cấu hình |
| Project | Analytic | Timesheet, chi phí dịch vụ |
| Maintenance | Manufacturing | Thiết bị và lịch bảo trì ảnh hưởng điều độ |

## 5. Đặc tả chín quy trình nghiệp vụ

### BP01 — Tiếp nhận, tư vấn và báo giá

- **Actor:** Khách hàng, kinh doanh/CSKH, quản lý giá.
- **Đầu vào:** Khách, kênh liên hệ, sản phẩm, kích thước/giấy/GSM/màu, số lượng, hạn giao, file và địa chỉ.
- **Luồng chuẩn:** tìm/tạo Contacts → tạo CRM opportunity → xác định nhóm khách → dùng pricelist → tạo quotation từ CRM → xem lại thông số, giá, điều kiện → khách chốt → Confirm SO → Won.
- **Quyết định:** khách đồng ý giá? Nếu không, chỉnh báo giá; không tạo SO trùng khi sửa. Không phản hồi: activity nhắc, xem lại hết hạn; đánh Lost khi được xác nhận.
- **Đầu ra:** SO đã xác nhận, giá và đơn vị tính thống nhất, theo dõi qua mã mặc định.
- **Kiểm soát:** giá đại lý giảm 15% trên nhóm in/thiết kế; DN giảm 10% từ 10 đơn vị đủ điều kiện; phí giao cố định 30.000 đ hoặc pickup; không tự động hủy báo giá theo các rule cũ.
- **Báo cáo:** CRM Pipeline, quotation open, Sales Analysis, tỷ lệ thắng.

### BP02 — Thiết kế và duyệt mẫu

- **Actor:** Designer, khách, kinh doanh.
- **Đầu vào:** SO, brief, file khách cung cấp, yêu cầu kỹ thuật.
- **Luồng chuẩn:** Task sinh từ dịch vụ thiết kế/kiểm file → kiểm file → thiết kế V01 → chờ duyệt → nếu chỉnh sửa, tạo V02/V03… giữ lịch sử → khách xác nhận bản mới nhất → stage Đã duyệt → lưu ghi chú, bằng chứng, time sheet.
- **Ngoại lệ:** file sai font/khổ/mất nét, khách yêu cầu sửa, khách đổi mẫu sau duyệt: giữ Hold, đánh giá lại tiền và lịch, yêu cầu duyệt lại.
- **Đầu ra:** phiên bản đã duyệt và task truy vết đến SO.
- **Odoo:** Project “Thiết kế mẫu in – Thủy Nguyên”, các stage kiểm file/thiết kế/chờ duyệt/chỉnh sửa/đã duyệt/hủy. Một dịch vụ tạo một task, tránh automation tạo trùng. Giá dịch vụ cố định theo SO, ghi giờ để tính chi phí.
- **Báo cáo:** Kanban tiến độ, task chờ duyệt, quá hạn, giờ thiết kế.
- **Giới hạn hiện tại:** S00033 có hai liên kết PDF riêng trong task; file gốc nằm trong Library, chưa đính kèm binary trực tiếp do giới hạn tải lên.

### BP03 — Thanh toán

- **Actor:** Kế toán/thu ngân, khách hàng, quản đốc.
- **Đầu vào:** SO đã chốt, mẫu đã duyệt, tổng thanh toán.
- **Luồng chuẩn:** tạo hóa đơn từ SO → kiểm tổng/thuế/điều khoản → Post trong môi trường giáo dục → Register Payment → đối chiếu tiền trên cash/bank journal → Paid và residual = 0 → thông báo đủ điều kiện.
- **Ngoại lệ:** chưa/thiếu tiền hoặc In Payment: giữ Hold; không tạo payment thứ hai khi chưa đối chiếu. Sai hóa đơn/hủy: credit note/reversal theo quy trình, không xóa hóa đơn đã ghi sổ.
- **Đầu ra:** chứng từ thu tiền và trạng thái đã đối chiếu; sản xuất được xem xét giải phóng.
- **Báo cáo:** hóa đơn chưa thanh toán, aged receivable, thu theo kỳ, số đơn đủ tiền.
- **Cảnh báo:** tất cả số liệu kế toán trong đồ án là mô phỏng; không gửi hóa đơn điện tử, không chuyển tiền thật.

### BP04 — Quản lý nguyên vật liệu

- **Actor:** Thủ kho, quản đốc, kế toán.
- **Đầu vào:** vật tư, đơn vị tính, tồn hiện tại, nhu cầu MO, ngưỡng.
- **Luồng chuẩn:** xem On Hand/Forecast → kiểm đủ vật tư → giữ theo MO → cấp dùng đúng định mức → nhập tiêu hao thực tế → kiểm kê, đối chiếu chênh lệch.
- **Ngoại lệ:** thiếu tồn/forecast âm → Replenishment → RFQ/PO; hàng không phù hợp → không cấp dùng, trả/quarantine theo quyết định; hao hụt → ghi nhận scrap/adjustment có lý do và phê duyệt.
- **Đầu ra:** nhu cầu mua, reservation, stock move, số dư vật tư.
- **Kiểm soát:** 17 ngưỡng Min–Max thủ công; không tự xác nhận mua/nhập để “làm đẹp” dữ liệu; không cộng lượng giấy, ml mực và m² màng thành một tổng.
- **Báo cáo:** tồn kho, forecast, dưới Min, stock moves, giá trị tồn theo cấu hình.

### BP05 — Mua hàng

- **Actor:** Kho/mua hàng, nhà cung cấp, QC, kế toán.
- **Đầu vào:** nhu cầu bổ sung, báo giá nhà cung cấp, điều kiện giao, hạn.
- **Luồng chuẩn:** RFQ → chọn NCC điều kiện phù hợp → Confirm PO → phiếu nhận → QC số lượng/chất lượng → nếu đạt, Validate Receipt → tạo vendor bill từ PO → kiểm đối chiếu.
- **Ngoại lệ:** báo giá khác, giao thiếu → điều chỉnh/nhận một phần/backorder; giấy lỗi → Quality Alert và giữ phiếu chưa hoàn thành hoặc trả NCC; bill lệch → chờ xử lý trước ghi sổ.
- **Đầu ra:** PO, receipt, checks/alert và hóa đơn phải trả.
- **Kiểm soát:** so khớp PO, receipt, vendor bill; quy định phê duyệt mua cần kiểm thử với vai trò riêng trước vận hành thật.
- **Báo cáo:** RFQ/PO theo NCC, đơn chưa nhận, thời gian giao, công nợ NCC.

### BP06 — Sản xuất, gia công, QC và đóng gói

- **Actor:** Quản đốc, thợ in, thợ gia công, QC, đóng gói.
- **Đầu vào:** SO, mẫu đã duyệt, bằng chứng thu đủ, BoM, vật tư, công suất máy.
- **Luồng chuẩn:** mở MO MTO theo SO → kiểm cổng giải phóng → kiểm/reserve vật tư → Work Order in → QC màu/nét → gia công/cắt/cán tùy BoM → QC kích thước → đóng gói → ghi tiêu hao/thời gian → hoàn thành MO.
- **Ngoại lệ:** thiếu NVL → chờ mua; thiết bị lỗi → maintenance/replan; QC fail → alert, giữ hoặc làm lại/loại bỏ theo quyết định; không tăng thành phẩm đạt nếu chưa hoàn tất.
- **Đầu ra:** sản lượng thành phẩm đạt, stock moves tiêu hao, lịch sử WO/QC và chi phí dự kiến/thực.
- **Kiểm soát:** chỉ một MO chịu trách nhiệm sản lượng/tiêu hao, QC bắt buộc theo thiết lập; cổng đủ tiền/duyệt mẫu hiện chưa khóa server-side.
- **Báo cáo:** MO/WO, thời gian công đoạn, availability, QC pass/fail, rework, manufacturing cost.

### BP07 — Giao hàng

- **Actor:** Kho giao, kinh doanh, đơn vị giao, khách.
- **Đầu vào:** thành phẩm đã hoàn thành, phiếu giao từ SO, địa chỉ và hẹn giao.
- **Luồng chuẩn:** kiểm hàng thực → QC đóng gói, đúng mẫu/số lượng → xác nhận thông tin giao hoặc pickup → Validate Delivery → lưu kết quả giao → cập nhật SO giao đủ.
- **Ngoại lệ:** thiếu hàng → backorder; sai địa chỉ → xác nhận lại trước giao; sai mẫu/lỗi → giữ, trả về QC; trả hàng → Return từ phiếu gốc và xử lý kế toán nếu cần.
- **Đầu ra:** phiếu OUT, số lượng delivered, lịch sử giao nhận.
- **Báo cáo:** outgoing transfers, đơn chưa giao, giao đúng hạn/đủ, đơn trả.

### BP08 — Kế toán và báo cáo

- **Actor:** Kế toán, giám đốc.
- **Đầu vào:** hóa đơn khách/NCC, payment, stock moves, timesheet, analytic.
- **Luồng chuẩn:** rà chứng từ → kiểm Posted, đối chiếu residual/bút toán → đối chiếu tồn và công nợ → phân tích doanh thu, chi phí, lợi nhuận theo kỳ/đơn → báo cáo quản lý.
- **Ngoại lệ:** chứng từ draft không tính vào doanh thu ghi sổ; payment pending không coi là Paid; sai kỳ/analytic thiếu cần rà; không cộng tổng quotation vào revenue.
- **Đầu ra:** nhật ký, công nợ, Trial Balance/P&L theo dữ liệu hợp lệ, báo cáo quản lý.
- **Kiểm soát:** số liệu giao dịch mô phỏng; giá vốn/stock valuation và P&L chưa kiểm chứng đầy đủ; không tuyên bố đã có giá thành thực.
- **Báo cáo:** invoice, customer/vendor balance, journal items, analytic, Sales & Purchase dashboards.

### BP09 — Bảo trì thiết bị

- **Actor:** Kỹ thuật viên, quản đốc, giám đốc.
- **Đầu vào:** danh mục thiết bị, lịch bảo trì, báo cáo lỗi, độ ưu tiên.
- **Luồng chuẩn:** tạo preventive request theo lịch hoặc corrective khi gặp sự cố → xác định máy, người xử lý, thời gian dự kiến → thực hiện → ghi kết quả/giờ dừng → đóng request, xác nhận có thể hoạt động → cập nhật điều độ.
- **Ngoại lệ:** hỏng chưa khắc phục/không có máy thay → giữ MO và điều chỉnh hẹn giao; lỗi lặp → phân tích nguyên nhân, thay linh kiện theo phê duyệt.
- **Đầu ra:** lịch sử bảo trì, thiết bị sẵn sàng, thông tin downtime.
- **Báo cáo:** calendar, request overdue, preventive compliance, MTTR nếu có đủ thời gian bắt đầu/kết thúc.

## 6. Dữ liệu chủ và dữ liệu giao dịch

### 6.1. Data dictionary

| Model Odoo | Tính chất | Trường chính (tên kỹ thuật/ý nghĩa) |
|---|---|---|
| res.partner | Master | name, category_id, property_product_pricelist, địa chỉ/delivery address |
| crm.lead | Transaction | name, partner_id, stage_id, user_id, expected_revenue, order_ids |
| product.template / product.product | Master | default_code, name, type, uom_id, list_price, standard_price, categ_id, route_ids |
| product.pricelist.item | Master | pricelist_id, applied_on, min_quantity, compute_price, discount |
| product.supplierinfo | Master | partner_id, product_tmpl_id, min_qty, price, delay |
| sale.order / sale.order.line | Transaction | name, partner_id, date_order, state, pricelist_id, product_id, product_uom_qty, price_unit, discount, price_subtotal, invoice_status |
| project.task | Transaction | name, project_id, stage_id, partner_id, sale_line_id, user_ids, date_deadline, allocated_hours |
| account.analytic.line | Transaction | date, task_id, employee_id, unit_amount, amount |
| account.move / account.move.line | Transaction | move_type, name, partner_id, invoice_origin, state, payment_state, amount_total, amount_residual; account_id, debit, credit |
| account.payment | Transaction | name, partner_id, amount, date, journal_id, state |
| stock.warehouse / stock.location | Master | name, code, location_id, usage, company_id |
| stock.quant / stock.move | Transaction/state | product_id, location_id, quantity, reserved_quantity; reference, origin, location_dest_id, state |
| stock.warehouse.orderpoint | Master | product_id, location_id, product_min_qty, product_max_qty, trigger |
| purchase.order / purchase.order.line | Transaction | name, partner_id, state, date_order, product_id, product_qty, price_unit, qty_received |
| mrp.bom / mrp.bom.line | Master | product_tmpl_id, product_qty, product_uom_id, bom_line_ids, component product_id/product_qty |
| mrp.workcenter | Master | name, capacity, costs_hour, working hours |
| mrp.production / mrp.workorder | Transaction | name, origin, product_id, product_qty, state, bom_id; workcenter_id, duration, state |
| quality.point / quality.check | Master/transaction | product_ids, picking_type_ids, operation_id, test type; quality_state, related picking/MO |
| quality.alert | Transaction | name, product_id, team_id, stage_id, description, related check |
| stock.picking | Transaction | name, origin, partner_id, scheduled_date, date_done, state, move_ids |
| maintenance.equipment / maintenance.request | Master/transaction | name, equipment_id, stage_id, maintenance_type, schedule_date, duration |
| hr.employee / hr.department | Master | name, department_id, job_id, parent_id, user_id, hourly cost |

Một số tên trường phụ thuộc phiên bản, module và quyền; bảng là từ điển thiết kế, không phải dump schema đầy đủ. Khóa truy vết ưu tiên quan hệ thực (SO, smart button, document origin), không chỉ tìm theo chuỗi tên.

### 6.2. Sản phẩm và định mức mẫu

| SKU | Tên | Đơn vị bán | Giá niêm yết (đ) |
|---|---|---|---:|
| TP-DT01 | Danh thiếp | Hộp 100 chiếc | 39.000 |
| TP-TR01 | Tờ rơi A3 | Tờ | 4.500 |
| TP-PS01 | Poster A3 | Tờ | 8.000 |
| TP-MN01 | Menu cán bóng A3 | Tờ | 12.000 |
| TP-TN01 | Tem decal A3 | Tờ | 12.000 |
| TP-TH01 | Thiệp cưới ép kim | Bộ 10 thiệp | 60.000 |
| TP-BN01 | Biên nhận | Quyển 50 tờ | 70.000 |

Giá/định mức là bộ mẫu cho đồ án. BoM danh thiếp một hộp: **5 tờ Couche A3 300gsm, 2 ml mỗi mực C/M/Y/K, 1 hộp**, công đoạn in, gia công, đóng gói. Mua và tồn theo UoM nhất quán; một hộp 100 card là một đơn vị bán, không phải một card.

| Nhóm | Mã nguyên vật liệu |
|---|---|
| Giấy (5) | VT-GI01 Couche A3 300gsm; GI02 150gsm; GI03 250gsm; GI04 Ford A4; GI05 giấy mỹ thuật |
| Mực (4) | VT-MU01 cyan, MU02 magenta, MU03 yellow, MU04 black; ml |
| Decal (2) | VT-DC01 giấy, DC02 nhựa; tờ |
| Màng/nhũ (3) | VT-MN01 cán bóng, MN02 cán mờ, MN03 nhũ ép kim; m² |
| Bao bì (3) | VT-BB01 hộp card, BB02 túi/bọc, BB03 bìa quyển; cái |

17 nguyên vật liệu, 7 thành phẩm, 3 dịch vụ chuẩn (thiết kế, kiểm file, phí vận chuyển), thêm pickup được cấu hình. Giá thiết kế 80.000 đ/gói; phí vận chuyển 30.000 đ. Giá mua theo vendor/UoM; ví dụ giấy Couche A3 150gsm 650 đ/tờ, Min 300, Max 1.000 (giá/ngưỡng giả lập).

### 6.3. Chính sách giá và nguồn cung

| Khách | Chính sách | Điều kiện thanh toán luồng chuẩn |
|---|---|---|
| Khách lẻ | Giá niêm yết | Thu đủ trước in |
| Đại lý | −15% nhóm hàng/dịch vụ đủ điều kiện | Thu đủ trước in |
| Doanh nghiệp | −10% từ 10 đơn vị/dòng đủ điều kiện | Thu đủ trước in |

Nhà cung cấp mô phỏng: Giấy Tân Phát, Mực In Miền Tây, Decal Sao Mai, Bao Bì Phương Nam, Kỹ thuật Máy In Đại Phát. Chọn Min–Max theo nhu cầu, lead time và tồn an toàn; trong tương lai dùng lịch sử đủ dài để hiệu chỉnh, không tự coi ngưỡng mẫu là tối ưu.

## 7. Hiện trạng triển khai Odoo

**Môi trường:** [Odoo Education](https://edu-uit-is336r11-2.odoo.com/odoo), company ID 1, dữ liệu mô phỏng gần kỳ **12/2026**. Số liệu dưới đây là snapshot kiểm chứng 18/12/2026 trong phạm vi quyền, không thay thế số trực tiếp nếu hệ thống đã được cập nhật.

| Nhóm | Kết quả đã ghi nhận |
|---|---|
| CRM | 18 cơ hội hoạt động |
| Sales | 17 chứng từ hoạt động: 10 báo giá, 7 đơn đã xác nhận |
| Products | 27 mã cốt lõi (17 NVL, 7 TP, 3 dịch vụ), pickup riêng |
| Purchase | 5 chứng từ P00005–P00009: 2 PO, 3 RFQ |
| Inventory | 17 ngưỡng bổ sung thủ công, 17 dòng giá NCC |
| Project/Timesheets | 7 task thiết kế, 7 bản ghi giờ công; 2,75 giờ, chi phí mẫu 220.000 đ |
| MRP | 7 BoM, 3 work center; 7 MO đơn bán + 1 MO thử nội bộ |
| Quality | 18 Quality Control Points; 30 check (11 Pass, 1 Fail, 18 chờ), 4 alerts gồm dữ liệu liên quan/lịch sử |
| Delivery | 7 phiếu giao thuộc đơn gần đây; S00033 đã giao |
| Accounting | 10 analytic distribution models; 1 chuỗi hóa đơn/thu tiền S00033 đã đối chiếu mô phỏng |
| Maintenance | 6 request (4 preventive, 2 corrective) |
| HR | 13 hồ sơ nhân viên mô phỏng, 10 phòng ban/chức danh |
| Dashboard | 2 dashboard Sales/Purchase |

### 7.1. Chuẩn hóa dữ liệu cũ

- Đã tắt bảy automation thử nghiệm có nguy cơ tự hủy/gửi nhắc sai trong khi thực hiện.
- Archive cơ hội mẫu cũ khi không còn cần; đã xóa 19 đơn hủy thử nghiệm không liên kết sau phê duyệt; giữ 5 đơn hủy còn chứng từ liên quan (S00021, S00022, S00023, S00025, S00027).
- Bộ lọc đơn tháng hiện tại và không hủy giúp danh sách tác nghiệp gọn. Dữ liệu có liên kết lịch sử được giữ, không phá vết kế toán/kho.
- **Giữ nguyên mã mặc định Odoo:** khoảng trống như S00027 hoặc số đã xóa không được tái sử dụng/reset. Mã chứng từ có thể không liên tục vì xóa/hủy; không phải lỗi.
- Không dựng lại dữ liệu chỉ để làm đẹp; các đơn còn chờ là kịch bản nghiệp vụ hữu ích (chờ duyệt, thiếu NVL, chờ giao).

### 7.2. Automation

| Hạng mục | Phân loại |
|---|---|
| Confirm SO sinh task dịch vụ, MO/phiếu giao theo route | Tích hợp native đã thực nghiệm |
| Task sang Đã duyệt → activity kế toán | Một rule phạm vi project/stage đã thử nghiệm, tạo một hoạt động; kiểm chống trùng ở ca đã chạy |
| Giá theo nhóm/số lượng và phí vận chuyển | Rule native, ca ngưỡng đã kiểm |
| Min–Max đề xuất mua | Ngưỡng thủ công, không tự xác nhận PO |
| QC điểm kiểm tra theo hoạt động | Cấu hình + thực nghiệm; chưa phủ hết tuyến |
| Tự khóa Start MO khi chưa trả đủ/chưa duyệt | **Chưa hoàn thiện**; cần Studio phù hợp hoặc addon, test quyền và ngoại lệ |
| Tự hủy báo giá, tự gửi nhắc ra ngoài | Rule cũ đã tắt; không bật lại tùy ý |
| Toàn bộ 13 rule trong kế hoạch | Chưa nghiệm thu toàn bộ; phân loại rõ native/manual/proposed |

## 8. Ca kiểm thử xuyên suốt S00033

**Đơn hàng:** Đại lý Minh Tâm; 5 hộp danh thiếp, thiết kế trọn gói và giao hàng. Đây là minh chứng chính cho Order-to-Cash kết hợp Make-to-Order.

### 8.1. Báo giá và thu tiền

| Dòng | Đơn giá cơ sở (đ) | SL | Chiết khấu | Thành tiền trước thuế (đ) |
|---|---:|---:|---:|---:|
| Danh thiếp 100 chiếc/hộp | 39.000 | 5 | 15% | 165.750 |
| Thiết kế mẫu | 80.000 | 1 | 15% | 68.000 |
| Phí giao | 30.000 | 1 | 0% | 30.000 |
| **Cộng trước thuế** | | | | **263.750** |
| Thuế mô phỏng 10% theo chứng từ | | | | 26.375 |
| **Tổng hóa đơn/thu** | | | | **290.125** |

Kế hoạch ban đầu có ví dụ thuế 8%; số ở bảng này bám đúng hóa đơn demo đã ghi nhận với 10%, **không phải tư vấn xác định thuế thực tế**.

### 8.2. Hành trình chứng từ

| Bước | Chứng từ | Bằng chứng/trạng thái |
|---|---|---|
| Sales | [S00033](https://edu-uit-is336r11-2.odoo.com/odoo/inventory/2/deliveries/14/sale.order/33) | Confirmed; đối tác, giá và 5 hộp; đã lập hóa đơn/giao đủ |
| Design | [Task 35](https://edu-uit-is336r11-2.odoo.com/odoo/inventory/2/deliveries/14/sale.order/33/12/tasks/35) | V01 → V02 duyệt mô phỏng, 1_done; 0,5 giờ × 80.000 = 40.000 đ |
| Proofs | [V01 PDF](https://chatgpt.com/library?file_id=libfile_c39971c3ee4081918d3e534b00d57b1e&account_id=75f5f360-04da-40fd-918f-7ea1b131f523), [V02 PDF](https://chatgpt.com/library?file_id=libfile_923931452a8c8191bccc033a04351975&account_id=75f5f360-04da-40fd-918f-7ea1b131f523) | Private Library; task có 2 link nội bộ, chưa binary upload |
| Invoice | [INV/2026/00011](https://edu-uit-is336r11-2.odoo.com/odoo/inventory/2/deliveries/14/sale.order/33/invoicing/48) | Posted, Paid, residual 0 đ |
| Payment | PAY00010 + CSH1/2026/00001 | Một khoản thu 290.125 đ đã đối chiếu, không thu trùng |
| MRP | [WH/MO/00007](https://edu-uit-is336r11-2.odoo.com/odoo/inventory/2/deliveries/14/sale.order/33/mrp.production/7) | 5 hộp Done; giấy 25 tờ; mỗi mực 10 ml; 5 hộp bao bì |
| QC | QC00005, QC00006, QC00007 | Kiểm công đoạn và giao: Pass |
| Giao | [WH/OUT/00011](https://edu-uit-is336r11-2.odoo.com/odoo/inventory/2/deliveries/14) | 5 hộp Done |

Hóa đơn mô phỏng ghi Nợ 1311 290.125 / Có 5110 263.750 và Có 33311 26.375; khoản thu Nợ 1110 290.125 / Có 1311 290.125. Đây là bút toán trong database giáo dục, không đại diện sổ sách thực tế. Chi phí 40.000 đ là giờ thiết kế mẫu, chưa phải toàn bộ giá vốn/lợi nhuận đơn.

### 8.3. Sản xuất và vật tư

| Vật tư | BoM / hộp | Thực tế MO 5 hộp |
|---|---:|---:|
| Giấy Couche A3 300gsm | 5 tờ | 25 tờ |
| Mực C, M, Y, K | 2 ml mỗi loại | 10 ml mỗi loại |
| Hộp bao bì | 1 cái | 5 cái |

Luồng kiểm chứng: SO → Task → duyệt V02 → Invoice/Payment → MO → QC → Delivery. Mở SO để drill-down bằng smart button và kiểm đúng mã, trạng thái, liên kết.

## 9. Kiểm thử ngoại lệ và kiểm soát

| Ca | Kỳ vọng | Bằng chứng / kết quả |
|---|---|---|
| Luồng chuẩn S00033 | Đủ tiền, mẫu duyệt, sản xuất/giao/hóa đơn đủ | Đã chạy end-to-end trên dữ liệu mô phỏng |
| Bảng giá DN | 9 hộp giá gốc; 10 hộp giảm 10% | [S00048](https://edu-uit-is336r11-2.odoo.com/odoo/sales/48): 9×39.000=351.000; [S00049](https://edu-uit-is336r11-2.odoo.com/odoo/sales/49): 10×39.000×90%=351.000; cả hai 386.100 sau thuế mô phỏng; đã sửa hạn chế UoM sai và retest |
| Thiếu nguyên liệu | MO chờ vật tư; bổ sung qua mua | S00034/S00045 có MO thiếu; 2 trong 6 MO chờ thiếu NVL; ca tích hợp hoàn tất một phần |
| Nhận nguyên liệu lỗi | Không nhập tồn tốt, tạo alert | P00005 800 tờ ×650 =520.000 trước thuế, 572.000 tổng; WH/IN/00004 chưa hoàn tất; QC00028 Fail; [QA00004](https://edu-uit-is336r11-2.odoo.com/odoo/inventory/1/receipts/22/quality-alerts/4) |
| Nhận đạt | Receipt Done, QC pass, tạo bill | P00006 tổng 1.661.000, WH/IN/00003 nhận đạt, QC00008/09 Pass; vendor bill ID49 ở Draft |
| Điều độ | 2 MO Done (S00033 và test nội bộ) | MO00014 thử 1 hộp, giữ tồn; 6 MO còn lại chờ (4 assigned, 2 thiếu) |
| Đủ tiền | Paid chỉ sau đối chiếu | S00033 residual 0; ca thiếu tiền/hủy/hoàn tiền cần kiểm thêm |
| Rule duyệt mẫu | Tạo đúng một activity kế toán | Kiểm một luồng scope project/stage đã chạy; cần thêm đổi phiên bản/chuyển stage lại |
| Báo cáo | Drill-down về chứng từ gốc | Dashboard Sales/Purchase và đơn S00033 kiểm được; P&L/valuation/giá vốn đầy đủ chưa nghiệm thu |
| Phân quyền, backup | Từng role bị chặn thao tác trái quyền; thử restore | Chưa kiểm chứng đầy đủ, là gate trước triển khai thật |

**Trạng thái UAT:** UAT01 và UAT02 có minh chứng luồng chính/giá; UAT06–07, UAT12, UAT14 có minh chứng phạm vi nhất định, không suy ra mọi nhánh đã PASS. UAT03–05, 08–11, 13–15 còn cần đối chiếu đầy đủ checklist. Kết luận đúng: **mô hình mô phỏng tích hợp đã sẵn sàng trình diễn; chưa phải nghiệm thu production 100%.**

## 10. Báo cáo, KPI và phân tích

### 10.1. Snapshot giao dịch tháng 12/2026

| Chỉ tiêu | Số lượng | Giá trị chứng từ (đ) |
|---|---:|---:|
| Báo giá hoạt động | 10 | 9.144.575 |
| Đơn bán đã xác nhận | 7 | 11.103.125 |
| Tổng hai nhóm | 17 | 20.247.700 |
| PO đã xác nhận | 2 | 2.233.000 |
| RFQ chưa xác nhận | 3 | 2.805.000 |
| Hours thiết kế | 2,75 giờ | Chi phí mẫu 220.000 |
| MO hoàn thành | 2 / 8 | Không cộng vào doanh thu |

Tổng chứng từ bán **20.247.700 đ không phải doanh thu thực thu**, vì gồm quotation. Tổng PO/RFQ không phải tổng chi phí đã ghi sổ. Không dùng số liệu lớp học để khẳng định lợi nhuận doanh nghiệp thật.

### 10.2. KPI đề xuất theo vai trò

| KPI | Công thức | Dữ liệu / lưu ý |
|---|---|---|
| Tỷ lệ thắng | Won/(Won+Lost) | CRM, kỳ đóng; loại lead chưa xử lý |
| Chu kỳ báo giá | Ngày gửi quote − ngày nhận yêu cầu | CRM/Sales, trung vị và tỷ lệ quá hạn |
| Thời gian duyệt mẫu | Thời điểm duyệt mới nhất − thời điểm tạo task | Project/chatter |
| Tỷ lệ thu đủ trước in | Đơn bắt đầu in đã đủ tiền / đơn bắt đầu in | Invoice/reconcile + WO start; cần log gate |
| Thiếu NVL | MO thiếu vật tư / MO đang mở | MRP availability |
| Tỷ lệ giao đủ đúng hạn | Phiếu giao đúng hạn và đủ SL / phiếu đến hạn | Scheduled date/actual done, delivered qty |
| First-pass yield | Checks/units đạt lần đầu / tổng đã kiểm | Quality; không đưa pending vào mẫu số |
| Chi phí thiết kế | Σ giờ × hourly cost | Timesheets; không cộng trùng nhân công WC |
| Biên lợi nhuận | (Doanh thu thuần − giá vốn)/doanh thu thuần | Sổ Posted, valuation và analytic; cần hoàn thiện kiểm thử |
| Tuân thủ bảo trì | Preventive đúng hạn / preventive đến hạn | Maintenance calendar |
| MTTR | Tổng thời gian sửa / số sự cố đã xử lý | Maintenance; cần log ngày và giờ chính xác |

Hai dashboard native Sales/Purchase đã có; các báo cáo trực tiếp khác có thể mở theo module, dashboard hợp nhất còn đề xuất. KPI cải thiện sau triển khai cần đo pilot 2–4 tuần, cùng định nghĩa, mẫu và kỳ so sánh.

## 11. Kiến trúc, phương pháp triển khai, bảo mật

### 11.1. Lựa chọn Cloud ERP

| Tiêu chí | Cloud ERP (chọn) | On-premise | Hybrid |
|---|---|---|---|
| Hạ tầng | SaaS, trình duyệt, Internet | Máy chủ DN, vận hành nội bộ | Kết hợp hai môi trường |
| Triển khai | Nhanh, nhóm truy cập từ xa | Cần thiết lập máy chủ và mạng | Cần tích hợp đồng bộ |
| Bảo trì | Nhà cung cấp quản lý nền tảng; DN quản trị dữ liệu/quyền | DN tự quản nâng cấp, sao lưu | Trách nhiệm phức tạp |
| Tùy biến | Giới hạn gói SaaS/Studio | Linh hoạt addon, server custom | Linh hoạt chọn phần local |
| Rủi ro | Phụ thuộc Internet và quyền dịch vụ | Chi phí, năng lực IT, downtime | Sai lệch dữ liệu, chi phí tích hợp |

Chọn Odoo Education trên cloud vì phạm vi đồ án, thời gian và nguồn lực nhỏ. Nếu áp dụng thực tế: đường Internet ổn định, phương án 4G dự phòng, máy trạm/trình duyệt cập nhật, thiết bị mã vạch khi cần, không để tài khoản chung. Mạng xưởng được phân quyền, lưu file mẫu theo quyền truy cập.

### 11.2. Phương pháp triển khai đề xuất

Kết hợp **Waterfall cho khảo sát/chốt scope và nghiệm thu**, các vòng lặp cấu hình/UAT kiểu Scrum cho từng phân hệ.

| Pha | Kết quả đầu ra |
|---|---|
| 1. Khảo sát/Gap Analysis | Phỏng vấn, AS-IS, sơ đồ tổ chức, nỗi đau |
| 2. TO-BE và scope | BPMN BP01–BP09, điểm tích hợp, field, RACI |
| 3. Baseline và master data | Rà legacy, SKU/UoM, NCC, giá, quyền, kho |
| 4. Configure | Sales, Project, FI, Inventory/Purchase, MRP/QC, Maintenance |
| 5. Transaction/UAT | Ca chuẩn S00033, biên giá, thiếu hàng, nhận lỗi, kế toán |
| 6. Pilot và training | SOP theo vai trò, kiểm negative role, khắc phục lỗi |
| 7. Handover/Go-live | UAT sign-off, backup/restore test, vận hành hỗ trợ |

Pha 1–5 có nội dung triển khai và minh chứng từng phần; pilot/production sign-off chưa thực hiện. Các pha có thể lặp lại khi UAT phát hiện cấu hình sai.

### 11.3. Ma trận phân quyền đề xuất

| Vai trò | CRM/Sales | Project | Purchase/Kho | MRP/QC | Accounting | Maintenance |
|---|---|---|---|---|---|---|
| Giám đốc/PM | Xem/duyệt | Xem | Duyệt | Xem | Xem báo cáo | Xem |
| Kinh doanh | Tạo/sửa quote | Xem liên quan | Xem tồn | Xem tiến độ | Không ghi sổ | Không |
| Thiết kế | Xem SO liên quan | Sửa task/file | Không | Xem liên quan | Không | Không |
| Kho/Mua | Xem nhu cầu | Không | RFQ, receipt, stock theo quyền | Cấp vật tư | Không ghi sổ | Không |
| Sản xuất/QC | Xem yêu cầu | Xem bản duyệt | Xem/reserve | MO, WO, QC | Không xác nhận tiền | Báo lỗi |
| Kế toán | Xem SO | Xem chứng cứ duyệt | Xem PO/receipt | Xem liên quan | Lập/post/reconcile theo quyền | Không |
| Kỹ thuật | Không | Không | Vật tư bảo trì nếu được cấp | Xem thiết bị | Không | Tạo/xử lý request |

Thiết lập thật theo nguyên tắc least privilege, group/record rule/company và Documents folder. Tài khoản Võ Minh Quân được cấp quyền riêng phân hệ Sản xuất và Chất lượng để thực hiện đồ án sau khi được đồng ý. Không suy ra toàn bộ vai trò đang được test; cần chạy negative test với người dùng riêng.

### 11.4. An toàn, audit và dự phòng

- Mật khẩu dài, duy nhất, ưu tiên trình quản lý mật khẩu, MFA nếu môi trường hỗ trợ; không dùng chung tài khoản.
- Chatter, created/write user/date và audit trail chứng từ Posted; log bổ sung cho phê duyệt và điều chỉnh. Chatter không phải audit bất biến đầy đủ.
- Chia sẻ file duyệt đúng khách/phòng ban, không public mặc định; phân quyền theo công ty và chuyên trách.
- Đề xuất export định kỳ cấu hình/master/transaction theo quyền, mã hóa bản sao, lưu riêng có kiểm soát; chính sách SaaS và phạm vi backup phải xác nhận với nhà cung cấp.
- **Mục tiêu đề xuất** RPO 24 giờ, RTO 8 giờ; cần thử khôi phục sandbox, đối chiếu số lượng/chứng từ và phân quyền, không tuyên bố đã đạt.
- Khi mất mạng: lập phiếu giao dịch tạm được đánh số, nhập bù có người đối chiếu, tránh phát sinh trùng; ưu tiên không bypass chất lượng và thanh toán.

## 12. Phân công, đánh giá và kết luận

### 12.1. Phân công nhóm (đề xuất cân bằng)

| Thành viên | Phạm vi chịu trách nhiệm | Tỷ trọng kế hoạch |
|---|---|---:|
| Cao Thái Bảo | PM, tổ chức, kho/mua, quản trị phạm vi/quyền | 20% |
| Vũ Lê Minh Anh | CRM, Sales, khách hàng, bảng giá | 20% |
| Châu Hải Hàm | Project, thiết kế, file/version, timesheet | 20% |
| Mai Thị Hoài Linh | Hóa đơn, thu tiền, báo cáo tài chính | 20% |
| Võ Minh Quân | MRP, QC, giao hàng, bảo trì, tích hợp | 20% |
| **Tổng** | Phối hợp khảo sát, BPMN, UAT, tài liệu và phản biện chéo | **100%** |

Tỷ lệ trên là kế hoạch phân bổ đồng đều theo yêu cầu; cần nhóm xác nhận theo sản phẩm công việc thực tế để trở thành tỷ lệ đóng góp chính thức. **Bộ slide thuyết trình cho 1 người, không chia lượt nói theo 5 thành viên.**

### 12.2. Ưu điểm và hạn chế

| Ưu điểm | Hạn chế / hướng khắc phục |
|---|---|
| Liên kết xuyên suốt chứng từ gốc | Cổng thanh toán/duyệt mẫu còn manual; triển khai khóa phù hợp có test |
| Chuẩn hóa giá, BoM, UoM, NCC, phân loại khách | Dữ liệu/định mức giả lập; đo thực tế và hiệu chỉnh |
| Minh bạch trạng thái, kho và QC | Chưa kiểm đủ rework/return, chi phí thực, toàn bộ UAT |
| Quản lý file theo version, truy vết task | PDF gốc chưa gắn binary trực tiếp; hoàn thiện Documents |
| Chi phí triển khai/hạ tầng phù hợp đồ án | Giới hạn Education/SaaS, quyền và kết nối mạng |
| Báo cáo có thể drill xuống chứng từ | Dashboard hợp nhất/đo KPI, P&L và valuation còn cần kiểm nghiệm thu |

### 12.3. Bài học và yếu tố thành công

- Hiểu luồng kinh doanh trước khi bật module; thống nhất quy tắc với các bộ phận.
- Master data là nền tảng cho ERP: SKU, UoM và giá đúng thì luồng tự động mới đúng.
- Tài chính và kho phải dựa chứng từ đối chiếu; không sửa thẳng trạng thái/bóp méo dữ liệu để demo.
- Bảo vệ bản duyệt và thu đủ trước in qua phân quyền và quy trình.
- Change management, training, pilot, giám sát KPI, người chịu trách nhiệm và hỗ trợ sau go-live quan trọng ngang cài đặt.
- Mở rộng khi đủ dữ liệu và quyền: customer portal duyệt mẫu, barcode, quản lý capacity, BI, tích hợp kênh bán/ship, cảnh báo tự động và dự báo tồn.

**Kết luận:** Odoo phù hợp với bài toán xưởng in theo Job Shop/MTO, kết hợp Project + Manufacturing + Quality + Accounting trên một chuỗi chứng từ. Đồ án đã thực nghiệm một luồng chính từ giá → mẫu → thu → in → giao, có dữ liệu ngoại lệ và báo cáo; mang tính minh chứng học thuật trên môi trường Education. Không gọi production-ready nếu thiếu đủ gate cứng, role tests, UAT và backup/restore.

## 13. Kịch bản demo và câu hỏi bảo vệ

### 13.1. Chuẩn bị trước buổi trình bày

1. Đăng nhập Odoo, chọn đúng công ty ID 1, kiểm Internet và quyền mở các phân hệ.
2. Mở sẵn các tab bên dưới; lọc kỳ tháng 12/2026. Không tự tạo chứng từ mới khi không cần.
3. Kiểm S00033 vẫn Paid/Done; kiểm hai proof nội bộ mở được bằng tài khoản có quyền. Không gửi email hay hóa đơn thật.
4. Chuẩn bị PDF slide và bản sao proof để dự phòng. Không bấm Start/Validate/Post trên hồ sơ đã Done hoặc giao dịch chưa duyệt.
5. Kết thúc slide bằng chữ **DEMO**; chuyển sang trình duyệt, không dùng slide thay giao diện Odoo.

### 13.2. Lộ trình demo một người (khoảng 7–9 phút, có thể rút ngắn)

| Thời lượng gợi ý | Màn hình | Lời dẫn / thao tác |
|---:|---|---|
| 0:45 | [CRM / Sales](https://edu-uit-is336r11-2.odoo.com/odoo/sales) | Giới thiệu master data và 17 chứng từ gần đây; mở S00033, giá 15% và tổng |
| 1:00 | Task 35 từ SO | Mở phiên bản V01/V02; chỉ bản V02 duyệt, 0,5 giờ; giải thích activity |
| 1:00 | Invoice INV/2026/00011 | Paid, residual 0; PAY00010/đối chiếu; giải thích đủ tiền trước in |
| 1:30 | MO WH/MO/00007 | BoM, vật tư, 3 công đoạn; QC; thành phẩm 5 hộp, Job Shop |
| 0:45 | WH/OUT/00011 | Done, giao 5 hộp, mở liên hệ SO và hóa đơn |
| 1:00 | P00005, QA00004 | Giấy lỗi QC Fail, receipt chưa Done; P00006 receipt đạt; thiếu NVL chờ mua |
| 0:45 | S00048/S00049 | Biên số lượng 9/10; chứng minh quy tắc giá hoạt động |
| 0:45 | Dashboard + Maintenance | Bảng Sales/Purchase, 6 yêu cầu bảo trì; phân biệt báo giá với doanh thu |
| 0:30 | Kết thúc nói | Hệ thống đã tích hợp; giải thích minh bạch các giới hạn |

**Khi chỉ có 4–5 phút:** giữ S00033 (giá → Task → Paid → MO/QC → Done Delivery); chọn thêm QA00004 là ngoại lệ, không mở tất cả màn hình. Phần slide trước Demo nên tập trung vấn đề, mô hình, chín BP theo nhóm và minh chứng, không đọc toàn bộ Markdown.

### 13.3. Câu hỏi phản biện thường gặp

| Câu hỏi | Trả lời |
|---|---|
| Tại sao chọn ERP thay Excel/Zalo? | Dữ liệu và chứng từ liên kết, cùng trạng thái, phân quyền, truy vết giao dịch. Excel/Zalo vẫn có thể hỗ trợ tiếp nhận, không làm nguồn chân lý riêng. |
| Tại sao Job Shop? | Nhiều loại ấn phẩm theo yêu cầu, lô nhỏ, dùng chung in/gia công/đóng gói; Odoo MRP/WO/WC thể hiện mô hình mà không cần app thêm. |
| Tại sao dùng cả Project lẫn MRP? | Project theo dõi duyệt mẫu và giờ thiết kế; MRP tiêu hao NVL, công đoạn, thành phẩm. |
| Confirm SO đã sinh MO nghĩa là được in chưa? | Không. MTO có thể sinh MO sớm; quản đốc chỉ giải phóng sau duyệt mẫu, thanh toán đối chiếu, đủ vật tư. Khóa cứng còn đề xuất. |
| Nếu khách không đồng ý mẫu? | Tạo phiên bản tiếp theo, giữ lịch sử và Hold, duyệt lại trước sản xuất. |
| Tại sao Paid mà còn cần đối chiếu? | Trạng thái In Payment có thể chưa hoàn tất. Demo S00033 chỉ coi đã thu đủ khi đối chiếu và số dư về 0. |
| Nếu NCC giao giấy lỗi? | QC Fail → alert, không Validate nhập hàng tốt; phối hợp NCC và thu mua. |
| Tại sao mã đơn nhảy số? | Odoo duy trì sequence chuẩn; đơn hủy/xóa thử nghiệm có thể để khoảng trống, không reset để tránh trùng/đánh mất truy vết. |
| Đã chứng minh hiệu quả thực tế? | Mới là kiểm chứng nghiệp vụ giả lập, chưa đo pilot thực; KPI là đề xuất. |
| Hệ thống đã 100%? | Luồng chính và một số ngoại lệ chạy được; production còn cần UAT đủ nhánh, role/DR, automation gate, giá vốn/định giá và hồ sơ duyệt đầy đủ. |

## 14. Nguồn và điều kiện nghiệm thu

### 14.1. Tài liệu dự án

- A - PROJECT HUB.docx; Phỏng vấn doanh nghiệp.docx; BPMNs.drawio; PHÂN CÔNG CÔNG VIỆC.xlsx — được tổng hợp, đối chiếu trong kế hoạch triển khai.
- [Hướng dẫn Triển khai Đồ án Hệ thống ERP.pdf](https://chatgpt.com/library?file_id=libfile_4aade189c43481918dc088ac8e80c306&account_id=75f5f360-04da-40fd-918f-7ea1b131f523) — yêu cầu phạm vi, tổ chức, BPMN, dữ liệu, ngoại lệ, minh họa, hạ tầng, bảo mật, phân công, đánh giá.
- [Ke_hoach_trien_khai_Odoo_ERP_In_Thuy_Nguyen.md](https://chatgpt.com/library?file_id=libfile_b30c479afbb48191b598f5436d0c32d7&account_id=75f5f360-04da-40fd-918f-7ea1b131f523).
- [Nhat_ky_trien_khai_Odoo.md](https://chatgpt.com/library?file_id=libfile_50126e85a29c8191a01f8af904b9f135&account_id=75f5f360-04da-40fd-918f-7ea1b131f523).
- [Knowledge – hồ sơ triển khai Odoo](https://edu-uit-is336r11-2.odoo.com/odoo/knowledge/71), liên kết riêng, yêu cầu quyền truy cập.
- Các record S00033, S00048/49, P00005/06, QA00004 và khác trong Odoo; snapshot ngày 18/12/2026.

### 14.2. Checklist trước khi nộp hoặc vận hành

- [x] Chốt scope 9 nghiệp vụ và hướng Job Shop/MTO; mô tả AS-IS và TO-BE.
- [x] Cấu hình master data, dữ liệu gần kỳ 12/2026, giữ sequence mặc định.
- [x] Minh chứng S00033, giá biên, fail QC nhập hàng, thiếu NVL, bảo trì và dashboard.
- [x] Phân biệt nghiệp vụ native, bước thủ công và tính năng đề xuất.
- [ ] Đối chiếu BPMN bản mới với trạng thái thực nghiệm và bổ sung ảnh màn hình thật trong báo cáo nộp (không dùng ảnh AI làm bằng chứng).
- [ ] Chạy đủ UAT, negative test của từng role, xác nhận rule và cổng kiểm soát.
- [ ] Gắn file gốc duyệt vào đúng hồ sơ (hiện có link private).
- [ ] Kiểm thử tồn/valuation/giá vốn, analytic và báo cáo tài chính đầy đủ.
- [ ] Xác minh backup/restore, drill kiểm sự cố, chốt pilot và tỷ trọng đóng góp thực tế.

---

*Tài liệu đọc hiểu và bảo vệ đồ án. Tất cả số liệu giao dịch/giá/định mức/thuế trong môi trường Odoo là giả lập học tập, không dùng làm dữ liệu kinh doanh hay chứng từ pháp lý.*


## 15. Cập nhật kiểm chứng 22/12/2026 – sẵn sàng bảo vệ ngày 30/12

Mốc 18/12 tại các phần trước là snapshot nền; checkpoint này bổ sung những thay đổi và số liệu đã đối soát ngày 22/12, không thay đổi giao dịch đã ghi sổ.

### 15.1. Tiến độ và phân công

- [Project nội bộ #13 – Hoàn thiện & bảo vệ 30/12](https://edu-uit-is336r11-2.odoo.com/odoo/project.project/13) tách riêng khỏi project thiết kế #12. 15 task mới, mỗi thành viên 3 task; cả nhóm tự nghiệm thu và ghi bằng chứng. 
- 35 activity To Do mở trên chứng từ demo: mỗi người 7 activity (15 mới + 20 đã điều phối lại). Chatter ghi đúng tài khoản thực hiện, không tạo lịch sử giả.
- Task 36–41 được thêm lý do HOLD và lịch review 23–24/12; không đổi hạn nghiệp vụ gốc, số giờ, stage/state; S00033 đã Done/Paid được giữ nguyên.
- S00033: invoice ID48 ghi Có 5110 263.750, Có 33311 26.375, Nợ 1311 290.125; payment ID10, bút toán ID50 Nợ 1110/Có 1311 290.125; residual 0. 
- Raw moves132–137 xuất 57.500 đ (giấy 25.000, mực 20.000, hộp 12.500); FG move138 nhập 95.835 đ (5 hộp × 19.167 standard), delivery move130 xuất 95.835 đ. Giá trị standard không đồng nghĩa giá vốn thực; valuation periodic, chưa đóng kỳ và chưa đủ P&L.
- P00006 bill ID49 ở Draft, chưa ghi sổ, tổng 1.661.000; P00005 QC Fail, chưa nhập 800 tờ. Không ghi nhận giao dịch thật phát sinh.

### 15.2. Điều kiện nghiệm thu còn mở

| Hạng mục | Kết quả cập nhật | Việc phải xử lý |
|---|---|---|
| UAT luồng chuẩn | UAT01 PASS phạm vi happy path | Mở thử hồ sơ proof |
| UAT ngoại lệ | 10 PARTIAL, 4 NOT RUN | Thực hiện đúng case riêng; chi tiết biên bản UAT |
| Phân quyền | 5 user hiện company1; Quân có thêm company2 | Kiểm bằng từng account, không tự sửa quyền |
| Kiểm automation | Rule 8 active scope project12/stage88 | Test chạy lặp, đổi phiên bản, chống duplicate |
| Chứng từ file | PDF V01/V02 có tại repo/Library; upload chưa thành công | Attach task35, kiểm quyền file |
| Tài chính | Paid/AR/stock đối soát xong phần trên | Periodic closing, kiểm P&L/analytic đầy đủ |
| Tập bảo vệ | 5 người có task và activity cụ thể | Hoàn thành trước 28/12; đóng gói 29/12 |

**Kết luận cập nhật:** phiên bản mô phỏng có luồng xuyên suốt để trình diễn và minh chứng ngoại lệ; chưa phải nghiệm thu sản xuất thật. Các task nội bộ là việc còn cần người phụ trách thực hiện, không phải công việc đã hoàn thành.

Tài liệu bổ sung: `Bien_ban_UAT_22-12_va_Demo_30-12.md`, `../03_Ke_hoach_va_phan_cong/Ke_hoach_hoan_thien_30-12.md`, snapshot `../04_Trien_khai_Odoo/Odoo_Execution/00_context/checkpoint_2026-12-22.json`. 
