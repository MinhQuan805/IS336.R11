# KẾ HOẠCH TRIỂN KHAI VÀ HOÀN THIỆN ODOO ERP
## DNTN In Thủy Nguyên — Đồ án Hoạch định nguồn lực doanh nghiệp (IS336), Nhóm 2

**Phiên bản:** 3.1 | **Ngày rà soát:** 18/12/2026 | **Môi trường:** https://edu-uit-is336r11-2.odoo.com | **Trạng thái:** Clean & Rebuild — đã được giao bắt đầu triển khai; trạng thái live theo ledger.  
**Phạm vi:** BP01–BP09; triển khai mô hình doanh nghiệp in theo đơn, dữ liệu thống nhất từ khách hàng đến kế toán và bảo trì.

**Đọc trước khi thực thi bằng AI:** mục 17–24 (ma trận yêu cầu giảng viên, schema, runbook, batch AI-00–AI-15 và tiêu chí nghiệm thu). Phần I là thiết kế nghiệp vụ và dữ liệu; phần II chỉ dẫn thực thi.

---

## 1. Tóm tắt điều hành

Đồ án hướng đến DNTN In Thủy Nguyên tại 138 Nguyễn Thị Minh Khai, phường Ninh Kiều, Cần Thơ. Theo khảo sát, doanh nghiệp nhận khoảng 15–30 đơn/ngày, quản lý bằng Excel, Zalo, sổ sách và file cục bộ. Các vấn đề lớn nhất không phải thiết kế hay thao tác in, mà là thông tin bị phân tán; không rõ đã báo giá, duyệt đúng phiên bản và thu đủ tiền hay chưa; chậm truyền lệnh in; khó truy vấn tiến độ; sai lệch tiêu hao và thông tin giao hàng. Việc tìm đơn cũ thường mất 15–30 phút.

### Kết quả cần đạt
- Một mã SO xuyên suốt cho mọi bộ phận; có thể mở từ CRM sang SO, Task, file demo, hóa đơn, MO, phiếu giao, chi phí.
- Phân loại khách lẻ/đại lý/doanh nghiệp; báo giá ngay, tránh nhập trùng và dùng sai bảng giá.
- Quy trình thiết kế lưu phiên bản, xác nhận chính xác bản được khách duyệt. Không in trước khi đủ tiền và đủ vật tư.
- Nhập/xuất/tiêu hao/hao hụt rõ ràng; cảnh báo thiếu vật tư, RFQ và nhập hàng nối được với đơn mua.
- Kiểm soát công đoạn in, gia công, QC, đóng gói và giao đúng địa chỉ/số lượng.
- Báo cáo doanh thu, công nợ, tồn kho, tiến độ, giá vốn, lợi nhuận, lịch bảo trì và sự cố.
- Demo tích hợp thực sự trên Odoo, có tình huống ngoại lệ và bằng chứng từ hệ thống — không chỉ ảnh từng module độc lập.

### Quyết định kiến trúc đề xuất (cần nhóm chốt trước khi sửa dữ liệu)
1. Dùng database giáo dục hiện hữu, company ID 1 (edu-uit-is336.r11-2); không mặc định sử dụng My Company (ID 2). Ưu tiên bản sao/test nếu có quyền; không xóa database.
2. Luồng chuẩn mới nhất trong PROJECT HUB và BPMNs.drawio: **chốt giá → Confirm SO → thiết kế/kiểm file → duyệt mẫu → thu 100% → kiểm/giữ vật tư → in/gia công/QC/đóng gói → giao hàng → kết sổ & báo cáo**. Confirm SO là cam kết thương mại, không phải cấp phép in. Khách có file sẵn vẫn phải qua kiểm file và duyệt.
3. **Phương án đầy đủ ưu tiên**: Project quản lý công việc thiết kế; Manufacturing/Quality quản lý sản xuất vật lý và thành phẩm. Đây là hướng mới nhất trong tài liệu. Giảng viên từng góp ý không cần phân hệ sản xuất, nên MRP là phần mở rộng cần xác nhận; nếu giảm phạm vi, dùng phương án tối thiểu ở mục 11. Tuyệt đối không vừa dùng Task để tiêu hao vật tư, vừa dùng MO tiêu hao lần hai.
4. MTO + Manufacture cho hàng sản xuất theo đơn. SO có thể tạo MO ngay cả khi khách chưa trả tiền — vì vậy MO tồn tại và được phép chạy là hai việc khác nhau. Dùng cổng kiểm soát “Được in” (duyệt bản mới nhất + thanh toán đủ đã xác nhận + đủ vật tư + không Hold); cấu hình chuẩn có bước duyệt của quản đốc, nâng cấp khóa cứng chỉ sau khi kiểm chứng Studio hoặc addon được phép. Không tự gọi hành động Confirm/Start/Mark Done bằng việc sửa trực tiếp trường state.
5. Cố định giá bán gói; tính giờ thiết kế nhằm đo chi phí, không làm phát sinh hóa đơn theo giờ ngoài thỏa thuận. Tất cả khách phải trả đủ trước khi in theo khảo sát; điều khoản 15 ngày trong HUB là đề xuất tín dụng khác với hiện trạng, chỉ áp dụng nếu chủ DN xác nhận ngoại lệ và phải cập nhật BPMN. Không mặc định cọc 30% là được in.
6. Dữ liệu ở mục 7 là giả lập cho đồ án; giá, định mức, VAT, công suất, lịch và thông tin người dùng cần xác nhận thực tế. Không sử dụng tài khoản ngân hàng thật, không gửi email ra ngoài khi demo, không phát hành hóa đơn điện tử thật.

## 2. Nguồn đã rà soát và kiểm tra thực tế

- **A - PROJECT HUB.docx:** danh mục BP01–BP09, BPMN/đặc tả, thư viện dữ liệu, hướng dẫn cấu hình, phần tổng kết sai lệch (đặc biệt mục 4035 trở đi của nội dung trích xuất). Chọn luồng sửa mới thay vì các đoạn cũ mâu thuẫn.
- **Phỏng vấn doanh nghiệp.docx:** hiện trạng, nguyên liệu, đặt hàng, thanh toán 100%, kiểm file, máy móc, giao hàng và yêu cầu báo cáo.
- **BPMNs.drawio:** các trang General và BP01–BP09 có phiên bản cũ/mới trong một số sơ đồ; bản mới dùng Confirm SO trước thiết kế, MO và QC, cổng thanh toán.
- **PHÂN CÔNG CÔNG VIỆC.xlsx:** RACI/Gantt đã có công việc khảo sát, BPMN; bổ sung nhóm việc triển khai Odoo, UAT và báo cáo.
- **Seminar10_NK_Creative_Studio_bo_sung.pptx** và **Tổng quan phân hệ Quản lý Dự án Odoo ERP.docx:** tham khảo tích hợp bán dịch vụ, Project, Timesheets, Accounting; seminar là bài toán NK Studio, không bê nguyên dữ liệu vào In Thủy Nguyên.
- **Database thực:** truy vấn qua MCP bằng tài khoản Võ Minh Quân ngày 18/12/2026, chỉ đọc. Các số liệu dưới đây là số bản ghi xem được trong phạm vi quyền hiện tại, phần lớn lọc company 1 và dữ liệu dùng chung; không đồng nghĩa với tổng dữ liệu toàn hệ thống hay chứng minh mọi module đã cấu hình hoàn chỉnh. Cần xác minh phiên bản/build, quyền Settings/Studio/Apps, danh sách module và các cài đặt ẩn trong giao diện. Tài liệu seminar và các trường hiện có phù hợp hướng Odoo 19; hướng dẫn bên dưới theo tài liệu Odoo 19.

## 3. Gap analysis — database hiện tại

| Mảng | Đã có / phát hiện qua MCP | Việc phải làm | Ưu tiên |
|---|---|---|---|
| Công ty | 2 company, company hoạt động edu-uit-is336.r11-2, tiền tệ VND; 5 user nội bộ thuộc công ty 1 | Kiểm company, đổi tên/địa chỉ/logo chỉ sau duyệt; tách dữ liệu company 2, phân quyền | P0 |
| Nhân sự | 5 employee đều Administration; 2 phòng ban thấy được; chưa có chức danh | 10 phòng/tổ, 10 chức danh, liên kết 5 user, quản lý trực tiếp, giờ công và hourly cost | P1 |
| CRM | New, Qualified, Proposition, Khách chấp thuận giá, Won; 6 cơ hội, cả 6 chưa có order_ids | Chuẩn stage, tạo quotation từ CRM, nguồn/loại khách, follow-up | P0 |
| Sales | 29 SO/quotation thấy được, nhiều draft/cancel; có chứng từ thử | Không tái sử dụng SO lỗi cho demo chính; đối chiếu và đánh dấu legacy | P0 |
| Bảng giá | Khách lẻ, Đại lý, Doanh nghiệp; rule đại lý −15%, DN −10% min 10 đã có | Giữ rule, gán chính xác khách, loại trừ phí giao và dịch vụ không chiết khấu nếu cần; kiểm margin | P0 |
| Sản phẩm | 25 template active, 29 archive; mã PD/TN-VT/TN-SV/DM/TP lẫn nhau; PD03 Gift Card; nhiều dịch vụ in trùng | Lập mapping old→new, không tạo trùng; không bật lại tất cả; chọn mã chuẩn VT/TP/DV, thống nhất UoM | P0 |
| Giá và route | Card visit TP_CARD_100 bán 34.000, cost 33.594,1, invoice_policy=delivery, route_ids trống; dịch vụ in đang tự sinh task theo nhiều project | Đổi mẫu dữ liệu mới sang Ordered quantities, định mức và giá bán phù hợp; MTO kiểm thử; chỉ DV-TK01 sinh task | P0 |
| Project | 5 project active (Internal, In danh thiếp, In tem nhãn, Gia công Cán màng, In thiệp mời), 3 archive (TN DEMO — Xử lý đơn in; Thiết kế; Thiết kế thiệp cưới); 7 task active thấy được, 16 archive | Dùng 1 project chung thiết kế; không kích hoạt lại template cũ tùy tiện; 48 stage active nhìn thấy, nhiều stage không liên kết | P0 |
| Documents | 44 bản ghi thấy được, có thư mục Projects, Finance, Purchase, thư mục dự án cũ | Giữ thư mục lịch sử; cấu trúc theo SO/mã bản; quyền chia sẻ từng file | P1 |
| Kho | WH và WH/Stock; kho giấy, mực, bao bì, WIP đã có (sub-location); 9 quant nội bộ; Decal PD02=50, giấy PD05=50; PD03 Gift Card=100 | Kiểm đếm, sơ đồ kho, UoM, cách chuyển vật tư; không nhập lại tồn đầu kỳ đè legacy | P0 |
| Min/Max | 6 quy tắc PD01/02/04/05/06/07, cùng 100/500, trigger Auto | Tắt Auto trong test có duyệt; chuẩn hóa theo tiêu hao, NCC/lead time; kiểm forecast | P0 |
| Purchase | 4 PO/RFQ; 3 dòng giá NCC, 2 gắn sản phẩm TN-VT01 đã archive, 1 gắn PD04 | Mỗi vật tư mua có NCC active, giá/UoM/lead time; RFQ→PO→Receipt→Bill | P0 |
| MRP | 6 BoM, 8 dòng vật tư, các BoM không có operations; 6 MO không có sale_line_id; 2 MO Done thử | Chuẩn BoM, công đoạn/work center, MTO; tạo MO mới từ SO thật; kiểm quyền Work Center | P0 nếu chọn MRP |
| Quality | 10 QCP, có trùng “Kiểm tra chất lượng Card visit sau gia công”; một điểm không giới hạn product; 4 QC đều Pass | QCP riêng theo sản phẩm/công đoạn, receipt QC; case Fail → alert → rework → pass | P1 |
| Accounting | 9 journal (Sales, Purchase, Bank, Cash...); 18 invoice/bill/refund thấy được; S00025 cancel nhưng INV/2026/00007 posted/in_payment 4.275.000; S00024 tổng 38.500 có 2 hóa đơn posted 38.500 và 940.000 | Kế toán kiểm đối chiếu, không xóa posted; Credit Note, refund/reconcile nếu phù hợp; kiểm khoản tiền thật và phân biệt in_payment/paid | P0 |
| Phân tích | Project Plan và Khách hàng; 0 analytic distribution model | Plan Nhóm khách hàng, Dòng sản phẩm, Đơn hàng (nếu cần chi phí từng SO); phân bổ có chứng từ kiểm chứng | P1 |
| Giao hàng | 12 transfer; Viettel Post đã tạo, giá fixed 0; có phiếu giao thiếu carrier; S00029 đã giao, S00022 cancel nhưng transfer Done | Kiểm hàng đã giao và điều chỉnh bằng Return nếu đúng nghiệp vụ; tạo nhận tại cửa hàng/ship có phí; test email 1 lần | P1 |
| Bảo trì | 4 máy TN-M01–M04, 7 request; lịch 20/11 (M01) còn New và 30/10 (M04) In Progress, quá ngày rà soát; không có workcenter_id trên request | Giữ máy, rà soát lịch, gắn work center nếu MRP, lập lịch phòng ngừa đủ 4 máy và sự cố theo đơn | P1 |
| Automation | 7 rule active: nhắc báo giá 3 phút, tự hủy 5 phút (tên 10 ngày), thanh toán 3/10 ngày theo Last Updated, TN-A01/A04/A08 theo 1 phút; A04/A08 trỏ stage 55/62 không có project_ids | Cô lập rule cũ trước UAT; cấu hình theo mốc sự kiện thật, không hủy tự động không kiểm tra; một nhiệm vụ/đơn, chống lặp | P0 |

Ví dụ tính margin hiện tại của card: (34.000 − 33.594,1)/34.000 ≈ 1,19% trước chiết khấu; đại lý giảm 15% còn 28.900 < cost 33.594,1. Đây là dấu hiệu phải thiết kế lại giá/cost chứ không dùng dữ liệu cũ làm mẫu.

## 4. Phân hệ và phương án triển khai

| Ưu tiên | App/cấu hình | Mục đích / phụ thuộc |
|---|---|---|
| P0 | Settings, Contacts, CRM, Sales, Invoicing/Accounting | Company, nhóm khách, opportunity, quotation, SO, hóa đơn và thanh toán |
| P0 | Project, Employees, Timesheets, Documents | Task theo SO, người chịu trách nhiệm, giờ/cost, bản thiết kế và bằng chứng duyệt |
| P0 | Inventory, Purchase | Hàng vật lý, kho, UoM, NCC, Min/Max, RFQ/PO, receipt/delivery |
| P0 (đầy đủ) | Manufacturing + Work Orders | MTO, BoM, nhu cầu NVL, công đoạn, tiêu hao và giá thành |
| P1 | Quality, Maintenance | QC nhận hàng/in/đóng gói, xử lý lỗi, lịch máy |
| P1 | Analytic Accounting, Dashboard/Spreadsheet, Delivery Methods | Báo cáo theo SO, nhóm khách, dòng sản phẩm, phí giao |
| P1 | Studio/Automation Rules (nếu có quyền) | Trường spec, cổng in, activity/nhắc việc; không bắt buộc mua hoặc cài thêm |
| P2 | Planning, Sign, Barcode, Helpdesk/Customer Portal | Phân ca, duyệt tài liệu, scan, hậu mãi — tăng giá trị nhưng không chặn nghiệm thu |
| P2 | Zalo, SMS, kết nối hãng giao hàng thật, e-invoice | Chỉ đánh giá feasibility; cần quyền, connector/chi phí và môi trường riêng, không ám chỉ Odoo mặc định đồng bộ Zalo |

**Quan trọng:** MCP đang có công cụ tìm, đọc, tạo, cập nhật record (cần xác nhận); không có bằng chứng về nút nghiệp vụ, cài app, chạy wizard/method, quyền hệ thống hoặc deploy module. Cài hoặc thay đổi Settings qua giao diện người có quyền. Không dùng MCP sửa trực tiếp account.move.state, payment_state, stock.quant.quantity, stock.picking.state, mrp.production.state hay computed field thay cho nút Confirm/Post/Register Payment/Validate/Mark Done. 

## 5. Lộ trình thực hiện 10 ngày làm việc (đề xuất)

| Giai đoạn | Việc | Phụ thuộc | Kết quả kiểm tra trước chuyển bước |
|---|---|---|---|
| D1 – G0 | Chốt phạm vi, phiên bản, công ty, quyền, bản sao; export dữ liệu; chụp trạng thái trước sửa; danh sách lỗi; rà 7 automation | Quyền admin | Baseline đóng dấu thời điểm; xác nhận cách rollback; chốt MRP hay Project-only; ngừng rule demo gây rủi ro có duyệt |
| D2 – G1 | Company, locale, nhân sự, phân quyền; localization/tax/journal; chuẩn UoM/categories | G0 | Company đúng; 5 user, role đúng; tài khoản test truy cập đúng; không có bút toán mới |
| D3 – G2 | Contacts, tags, pricelist, CRM stages, product, vendor price, route, dự án thiết kế | G1 | Không trùng mã; khách áp đúng pricelist; 1 SO thử tạo từ CRM; mẫu UoM đúng |
| D4 – G3 | Documents, task stages, approval evidence, invoice ordered qty, paid gate, activity | G2 | Một SO sinh đúng một task; demo v1/v2; unpaid/partial không start |
| D5 – G4 | Kho, physical stock baseline, supplier, Min/Max, Purchase, QC receipt | G2; G1 | Thiếu NVL → RFQ có NCC → receipt → bill; sai số nhận được xử lý |
| D6 – G5 | BoM, work centers, work orders, QC, MTO, consumption, scrap | G2/G4/G3 | SO sinh MO có link; gate và QC pass/fail; tồn và giá thành đúng |
| D7 – G6 | Delivery, method, tracking, email, maintenance | G5 | Phiếu giao từ SO, nhận tại chỗ/ship; preventive/corrective |
| D8 – G7 | Kế toán, analytic, reconciliation, reports, dashboard | G3–G6 | Invoice/payment/PO/receipt đúng; P&L và kho khớp chứng từ |
| D9 – G8 | Chạy UAT end-to-end + ngoại lệ; sửa ngay ở test | G0–G7 | Pass case bắt buộc; lỗi/ảnh/log có lưu |
| D10 – G9 | Dọn demo mới, nghiệm thu, lưu backup/export, cập nhật BPMN/word, luyện thuyết trình | G8 | Hoàn thành checklist, bộ ảnh, ma trận traceability, video dự phòng |

Ước lượng 10 ngày với 5 người có thể làm song song theo phân công; đây không phải ngày nộp chính thức. Nếu gấp, chạy 5 đợt (G0–G2; G3; G4–G5; G6–G7; G8–G9), ưu tiên UAT01,02,03,04,06,08,09,12.

## 6. Checklist cấu hình chi tiết theo thứ tự

### G0. Bảo toàn môi trường và dữ liệu cũ
- [ ] Settings → xác minh phiên bản, edition, danh sách Apps đã cài, quyền administrator, Studio, khả năng duplicate/export; kiểm multi-company ở góc trên.
- [ ] Thống nhất môi trường test, namespace DEMO-TN-2026. Nếu Odoo SaaS education không tạo bản sao được, dùng dữ liệu demo mới có tag và sản phẩm mới đã duyệt, không sửa sổ lịch sử tùy ý; export danh mục và report baseline. Không thay đổi My Company.
- [ ] Export Contacts, Products (cả Archived), UoM, Categories, Supplierinfo, Pricelists, stages/project/task, sale/purchase, inventory transfers, quants, BoM, QC, maintenance, invoice/payment, analytic + rule. Lưu file chỉ người được phép; che dữ liệu riêng tư trong báo cáo.
- [ ] Rà lỗi S00024/25, S00022, S00029, invoice NCC không origin, MO test, product trùng. Đánh dấu Legacy; kế toán/nhóm quyết định giữ, reverse, hủy hoặc archive đúng quy trình, không delete.
- [ ] Disable có phê duyệt rule cũ đang gửi mail/tự hủy theo phút trước khi tạo dữ liệu mới; ghi screenshot và các điều kiện phiên bản cũ. Không bật scheduler hàng loạt trước khi baseline hoàn tất.
- [ ] Lập bảng mapping: ID/external ID cũ, SKU cũ, SKU mới, trạng thái giữ/đổi/archive, liên kết lịch sử, người duyệt. Test import 1–3 record trước bulk.

### G1. Company, kế toán nền, nhân sự và quyền
- [ ] Settings → Users & Companies → Companies: company ID 1, tên đề xuất DNTN In Thủy Nguyên, địa chỉ khảo sát, Việt Nam, currency VND, timezone Asia/Ho_Chi_Minh/Asia/Bangkok theo giao diện; logo nếu có quyền sử dụng. Không dùng MST/điện thoại/email bịa như dữ liệu thật.
- [ ] Settings → Languages (VI/EN theo nhóm), format VND; UI tiếng Anh để khớp ảnh, hướng dẫn có nhãn tiếng Việt.
- [ ] Accounting → Configuration → Settings: kiểm localization VN, chart, fiscal year, journals đã có, payment terms, default tax, bank/cash account, analytic accounting. Cần kế toán xác nhận chế độ kế toán/thuế thực áp dụng; mức 8% chỉ là giả định tính thử. Không đổi currency/COA/tax của chứng từ đã posted.
- [ ] Kiểm tài khoản thu, chi, phải thu, phải trả, thuế, định giá kho, giá vốn, chi phí SXC, account reconciliation và outstanding. Ví dụ mã theo HUB 111/112/131/152/154/155/156/331/3331/511/632 chỉ là mapping tham khảo, chọn đúng tài khoản có trong localization và quy trình Odoo 19.
- [ ] Employees → Departments: Ban Giám đốc; con: Kinh doanh–CSKH, Thiết kế, Sản xuất, Kho–Mua hàng, Kế toán, Kỹ thuật–Bảo trì; dưới Sản xuất: Tổ In, Tổ Gia công, Tổ Đóng gói. Tổng 10.
- [ ] Employees → Configuration → Job Positions: Chủ DN, NV Kinh doanh–CSKH, Designer, Quản đốc, Thợ in, Thợ gia công, NV đóng gói, Thủ kho–Mua hàng, Kế toán, Kỹ thuật viên. Tạo người quản lý rồi gắn Department Manager, Manager, Working Hours. 
- [ ] Giữ 5 user sẵn có, gán role demo; thêm hồ sơ 13 nhân viên giả lập nếu cần sơ đồ tổ chức nhưng không tạo 13 user/license. 5 mã user thực hành, các vai trò kiêm nhiệm phải được chú thích; thời gian demo có người khác duyệt nghiệp vụ. Không chia sẻ mật khẩu. 
- [ ] Timesheets: bật tính năng ghi giờ; mẫu hourly cost 80.000 VND/h cho thiết kế; tổ xưởng đo theo work center, tránh cộng cùng nhân công hai lần. Mỗi employee thực nhập giờ phải liên kết user phù hợp.

### G2. Master data và BP01 – Tiếp nhận, tư vấn, báo giá
- [ ] Contacts → Configuration → Tags: Khách lẻ, Đại lý, Doanh nghiệp, Nhà cung cấp, Đơn vị vận chuyển; kiểm trùng theo email/phone/MST; invoice/delivery address riêng nếu cần.
- [ ] Sales → Configuration → Settings: Pricelists, quotation template, discounts, margins nếu có; quotation validity, customer portal, mail template; policy thanh toán ngay. Không kết nối payment provider thật khi test.
- [ ] Sales → Products → Pricelists: giữ Khách lẻ (niêm yết), Đại lý −15%, Doanh nghiệp −10% min quantity 10 theo từng dòng/UoM. Không giảm phí giao nếu giá cố định; giới hạn rule theo category hoặc đặt rule cụ thể ưu tiên. Kiểm giá dưới ngưỡng, đúng ngưỡng, margin sau discount. Gán pricelist ở Sales & Purchase của từng contact, không chỉ tạo bảng giá.
- [ ] CRM → Configuration → Sales Teams, Tags, Lost Reasons, Stages: Mới, Đang tư vấn, Đã gửi báo giá, Chốt giá (Won), Lost bằng thao tác chuẩn. Nhắc 3 ngày kể từ lần gửi; sau 2 lần nhắc hoặc hết hiệu lực đưa vào hàng chờ rà soát Lost, không tự hủy.
- [ ] Tạo lead/opportunity từ kênh Zalo/Messenger/Viber/điện thoại/email (nhập thủ công); thông tin sản phẩm, kích thước, chất liệu, số lượng, deadline, file khách có/chưa, delivery, ghi chú báo giá; gán sales rep.
- [ ] Tạo Quotation ngay từ opportunity, chọn Contact và pricelist; thêm TP + DV-TK01 (hoặc DV-KF01 kiểm file nếu có), phí giao nếu khách yêu cầu; delivery date, remarks, quote expiry. Gửi qua email test/pdf, lưu phản hồi. Bấm Confirm khi chốt giá; đánh dấu Won theo luồng đã chọn. Kiểm smart button/lead.order_ids.
- [ ] Trường bổ sung Studio hoặc ghi SO note chuẩn (nếu chưa có Studio): mã job, nguồn khách, specs (khổ, giấy, GSM, màu 1/2 mặt, cán/bế, số lượng, deadline, địa chỉ giao), dùng file sẵn, approval ref, hold reason, người xác nhận. Không nhập cùng dữ liệu nhiều module thủ công nếu có related field.

### G3. BP02 – Thiết kế và duyệt mẫu; BP03 – Thanh toán
- [ ] Project → tạo hoặc chuyển đổi 1 project “Thiết kế mẫu in – Thủy Nguyên”; company 1, billable nếu cần liên kết SO, Timesheets, Documents; không bật chia sẻ portal rộng. Stage: 01 Mới/kiểm file, 02 Đang thiết kế, 03 Chờ khách duyệt, 04 Cần chỉnh sửa, 05 Đã duyệt, 06 Hủy. Gắn stage vào đúng project; màu/sequence hợp lý; Done/Hủy fold. Không dùng stage không có project_ids.
- [ ] DV-TK01 là Service, Ordered quantities/fixed price, Create on Order = Task, Project = project chung. DV-KF01 kiểm file (0 VND hoặc mức phí đã báo) tạo task khi khách gửi file sẵn; mỗi SO chỉ một dòng tạo task (nếu nhiều dòng dịch vụ, kiểm số task và tránh trùng). Các dịch vụ giao hàng/gia công bổ sung không tự tạo task nếu đã quản lý MO.
- [ ] Confirm SO → mở Tasks smart button, xem SO Item, customer, assignee, deadline, allocated hours; tên task theo mã SO; mở nếu không tự sinh task: tạo một task thủ công và liên kết. Không chạy automation TN-A01 tạo task lần hai.
- [ ] Documents → Projects → Thiết kế mẫu in → SO-XXXX (có thể dùng folder/tag): Bản nháp, Chờ duyệt, Đã duyệt, Cũ; file naming SO-XXXX_TP-DT01_v01.pdf, v02.pdf…; không overwrite bản cũ; ghi người nhận, ngày giờ, version và bằng chứng khách xác nhận (PDF/screenshot/attachment). Chỉ chia sẻ đúng file cho đúng khách. Portal/Sign nếu đã được bật và phù hợp; duyệt quotation không phải duyệt file thiết kế.
- [ ] Ghi timesheet thiết kế/kiểm file; khách sửa → stage Cần chỉnh sửa, tăng phiên bản và gửi lại; khách approve → stage Đã duyệt và lưu approved_version, approval_date/by, evidence. Không archive cả project khi xong đơn.
- [ ] Hóa đơn từ SO (không tạo invoice độc lập): TP dùng Ordered quantities; DV-TK01 fixed price; sau duyệt, kế toán Create Invoice → kiểm tổng, tax, due date → Post theo môi trường giáo dục, gửi bản demo → Register Payment. Với trả trước một phần có thể dùng advance/down payment chuẩn, nhưng 100% tổng đơn mới được cấp phép.
- [ ] Payment: kiểm tài khoản/Journals và Outstanding để đối chiếu bank; "In Payment" không mặc nhiên là Paid. Chỉ khi đã reconciliation hoặc thủ quỹ/kế toán có bằng chứng tiền thực nhận đúng chính sách mới xác nhận thu đủ. Trường nghiệm thu: invoice hợp lệ + không reversed + residual = 0 và paid/reconciled (không dựa một invoice lẻ nếu SO có nhiều invoice).
- [ ] Thanh toán thiếu/partial → Hold, ghi số còn thiếu; nhắc sau 3 ngày từ due date đã chốt, sau 6 ngày tạo việc cho kế toán/PM đánh giá hủy (không auto cancel), lập Credit Note cho invoice posted nếu đúng, hoàn tiền rồi đối soát nếu có; hủy SO/MO/Delivery chưa thực hiện bằng hành động nghiệp vụ. Nếu hàng đã in/giao, xử lý riêng, không xóa lịch sử.
- [ ] Gate release: quản đốc chỉ bắt đầu khi SO confirmed, approved_version=current_version, kế toán xác nhận đủ, nguyên liệu được kiểm tra/reserved, chưa hủy, QC/thiết bị/tồn không hold. Chuyển “Được in” và ghi người/giờ; gửi activity tới tổ in. Nếu khách đổi file sau duyệt, reset approval và release, thông báo xưởng, điều chỉnh MO/phế phẩm nếu đã chạy và báo giá lại nếu cần.
- [ ] No-code baseline: checklist + role tổ trưởng duyệt + hoạt động; **không gọi đây là khóa cưỡng chế**. Hard gate: kiểm Studio approval rule trên nút Start/Shop Floor và Mark Done (kiểm tất cả đường thao tác, gồm batch/import); nếu không thể khóa đầy đủ trong SaaS hoặc addon không được phép, ghi hạn chế rõ. Nếu self-host/Odoo.sh/hạ tầng cho phép custom addon mới xây server-side constraint ở hành động start/produce/finish, giao hàng, không chỉ đổi màu field; test admin/worker và race condition.

### G4. BP04 – Quản lý kho NVL; BP05 – Mua
- [ ] Inventory → Configuration → Settings: UoM, Storage Locations, Routes, Delivery Methods nếu cần. Kiểm UoM hiện trùng tên Hộp/Tờ A3; không đổi UoM trên record có movement nếu rủi ro; mapping chuẩn. Odoo 19 kiểm UoM/packaging thực tế bằng giao dịch chuyển đổi mini. 
- [ ] Kho “Kho In Thủy Nguyên” (WH), giữ mã WH. Với dữ liệu demo đơn giản dùng WH/Stock là nơi procurement/receipt/MO lấy hàng; nếu dùng kho giấy/mực/bao bì/WIP sẵn thì cấu hình route/putaway, vị trí Min/Max và MO component source nhất quán. WIP là internal staging, không tự làm biến mất tồn hay tạo bút toán hai lần.
- [ ] Categories: Vật tư đầu vào (Giấy, CMYK, Decal, màng/nhũ, bao bì), Thành phẩm in (Danh thiếp, Tờ rơi/Poster/Menu, Tem, Thiệp, Biên nhận), Dịch vụ (Thiết kế, vận chuyển), Hàng bán lẻ. AVCO đề xuất cho tracked Goods; kiểm Inventory/Accounting valuation và cách ghi nhận kỳ theo Odoo 19.
- [ ] Product: Goods + Track Inventory cho NVL cần đếm và FG. Purchase raw; không sell raw trừ hàng bán lẻ riêng. Vendor pricelist, lead time theo đơn vị mua, min quantity, route Buy. Mực khảo sát cần kiểm thủ công: theo dõi ml lý thuyết nếu cân/đo được, nếu chưa thì chỉ kiểm đếm chai + nhật ký và không giả sử forecast chính xác.
- [ ] Inventory → Operations → Physical Inventory: kiểm đếm, nhập Counted Quantity đúng vị trí, lý do/phiếu kiểm, người duyệt Apply. Chỉ thiết lập opening số liệu trên bộ SKU demo mới sau khi xác nhận; không ghi đè số đang có. Khi mở đầu dữ liệu kế toán phải đồng bộ opening valuation, không cộng đôi.
- [ ] Replenishment: cấu hình Min/Max ở mục 7, Trigger Manual giai đoạn thử. Mức tồn khả dụng = on hand trừ reserved; forecast gồm incoming/outgoing đúng; ưu tiên thiếu mã GI02 & DC01 để test. Chỉ chuyển một số NVL ổn định sang Auto sau UAT; kiểm scheduler và tránh lặp RFQ.
- [ ] Purchase → Orders → Requests for Quotation: từ Replenishment hoặc thủ công, lấy ≥2 báo giá mẫu (alternatives nếu bật), so sánh giá, lead time và chất lượng; chọn vendor, confirm PO theo quyền; approval với PO vượt ngưỡng giả lập 5.000.000 VND nếu phù hợp.
- [ ] Receipt (smart button PO) → xác nhận SL thực nhận, kiểm QC giấy/Decal/màng, nhập đúng vị trí. Thiếu hàng: backorder hoặc đóng phần còn lại có lý do; không đạt: trả hàng/quality alert, không đưa hàng lỗi vào tồn sử dụng. 
- [ ] Tạo Bill từ PO dựa trên Received quantities (3-way matching nếu phù hợp và bật); đối chiếu PO, receipt, bill, giá/tax, post rồi thanh toán/đối soát. Nếu lệch, chờ xử lý trước khi post/payment. Cấm nhập duplicate vendor invoice reference.

### G5. BP06 – Sản xuất, QC, gia công, đóng gói
- [ ] Manufacturing → Configuration → Settings → Work Orders; nếu menu không có, kiểm quyền và app trước khi cài. 3 work center (mục 7); lịch làm việc, capacity, time before/after, cost/h, OEE target, thiết bị.
- [ ] FG Goods Track Inventory, Ordered quantities, BoM đúng sản phẩm và qty/UoM; bật MTO trên route nếu cần unarchive, Manufacture theo BoM (Odoo 19 có thể ẩn route); test trên SKU mới. Không gán Buy cho FG tự sản xuất. Với Card cũ, không thay đổi lịch sử; tạo mã chuẩn TP-DT01 hoặc map bản ghi chưa có giao dịch sau duyệt.
- [ ] BoM → Components, Operations (In, Gia công, Đóng gói), work center và duration; chỉ thêm công đoạn thực sự có. Set Flexible Consumption ở mức cho phép kèm cảnh báo/phê duyệt nếu có, không làm sai định mức mặc định. Kiểm BoM cost với mock.
- [ ] Confirm SO → MO & delivery theo tuyến MTO. Kiểm MO origin, link SO line và smart button (trường hiển thị tùy UI). MO có thể được lập sớm, nhưng vẫn "Hold chưa đủ điều kiện"; không cấp phép chạy trước BP03. Thiếu vật tư giữ MO, tạo replenishment Purchase; sau Receipt, Check Availability/Reserve.
- [ ] Quản đốc release; operator mở Work Order/Shop Floor → in theo **approved version**, ghi máy, thời gian bắt đầu/kết thúc, số thực in, vật tư thực dùng. Lỗi 1 tờ: ghi tiêu hao chênh hoặc scrap đúng dòng/lô, không ghi cả hai làm trừ hai lần. Gia công cắt/cán/bế theo spec.
- [ ] Quality → Control Points: 7 QC thành phẩm theo từng SKU, kiểm kích thước, màu, số lượng, nội dung, lỗi in, cắt/mép và đóng gói; 1 receipt QC theo nhóm giấy, decal, màng. QCP gắn đúng Operation/Work Order; loại Pass/Fail, 100% lượt cho demo. Rà QCP cũ trùng và point không giới hạn product; archive khi không còn chuẩn (có duyệt).
- [ ] Fail → Quality Alert, phân công, lý do, số lỗi, ảnh, rework/scrap, kiểm lại. Không nhập kho thành phẩm đạt nếu chưa pass; nếu UI không chặn hoàn tất, áp quy trình supervisor + ghi hạn chế hoặc hard gate tùy phạm vi.
- [ ] Đóng gói → số good qty, số hộp, label mã SO; Mark Done chỉ khi QC pass, ghi thực tế. Kiểm trừ NVL, nhập FG, trace MO→Delivery và cost. Nếu sản lượng không đủ, backorder có giải thích; không tự bù số lượng.

### G6. BP07 – Giao hàng; BP09 – Bảo trì
- [ ] Delivery Methods: “Nhận tại cửa hàng” fixed 0; “Viettel Post Cần Thơ (demo)” fixed 30.000 VND, dùng DV-VC01 (phí vận chuyển). Giữ carrier cũ hoặc sửa bản mới có duyệt; không gọi API hãng thật. Giá 0 hiện có phải kiểm trước khi dùng. Không thu phí hai lần (carrier add line và manual line).
- [ ] Delivery từ SO: check Customer address, delivery condition, reserved qty, QC, release; phiếu Ready chưa nghĩa là đã giao. Gửi thông báo khi đủ và sẵn sàng, một lần/phiếu; nhận tại cửa hàng có chữ ký/ghi nhận, ship có tracking giả lập và bằng chứng bàn giao. Khi thực giao, Validate số thực; partial/backorder, return theo wizard; SO delivered qty cập nhật.
- [ ] Xem pre/post stock, phiếu giao, invoice, khách; close task/đơn theo trạng thái nghiệp vụ khi delivered đủ và đối soát. Không tự cancel phiếu Done; return nếu cần.
- [ ] Maintenance → Configuration: đội Tổ Kỹ thuật–Bảo trì, member/technician, categories Máy in, Máy cắt, Máy cán. Giữ TN-M01–M04, bổ sung model/serial/địa điểm mock, vendor, workcenter nếu khả dụng; không tự ghi serial thực chưa xác minh.
- [ ] Preventive cho hai máy in mỗi 7 ngày, máy cắt/máy cán mỗi 1 tháng từ lịch làm việc sau ngày demo; đặt Duration, Technician, Recurrent nếu hỗ trợ, xác minh lần sau được tạo. Xử lý request quá hạn: rà soát tại chỗ, đóng khi có kết quả/ghi chú hoặc reschedule, không đổi thành Repaired để đẹp dashboard.
- [ ] Corrective: khi máy kẹt giấy giữa đơn, tạo request gắn máy/WO/MO hoặc tham chiếu SO, priority, stopped_at, lỗi, biện pháp, phụ tùng, thời gian kết thúc; điều phối máy thay thế hoặc đổi deadline có xác nhận khách. Repaired khi kiểm tra chạy lại; Scrap thiết bị chỉ khi quyết định đã duyệt. 
- [ ] Báo cáo downtime, số sự cố, MTTR = tổng giờ sửa / số lần sửa hoàn tất, MTBF theo định nghĩa Odoo và dữ liệu đủ kỳ; OEE chỉ đo nếu có work order timing/downtime đầy đủ. Chi phí sửa từ Bill/Expense/analytic có chứng từ, không mặc nhiên Maintenance request tự hạch toán.

### G7. BP08 – Báo cáo, kế toán phân tích, ngày chốt sổ
- [ ] Accounting → Configuration → Analytic Plans: giữ project plan hiện có; xác định plan “Nhóm khách hàng”, “Dòng sản phẩm”, “Đơn hàng” cho từng job nếu thật sự cần. Nhóm: Khách lẻ/Đại lý/DN; sản phẩm: Danh thiếp, Flyer–Poster–Menu, Tem, Thiệp, Biên nhận, Dịch vụ; đơn hàng: SO-XXXX có account/analytic key. Không cộng tổng từ các chiều phân tích khác nhau làm doanh thu gấp đôi.
- [ ] Analytic Distribution Models: tag partner ↔ 100% nhóm khách, category ↔ 100% dòng sản phẩm; kiểm rule precedence/combination và có đủ cả hai chiều khi post, không giả định tự lan sang mọi dòng giá vốn/Kho. Analytic per-order phải gắn cả doanh thu và chi phí thực có chứng từ; timesheet thuộc task/employee; chi phí mua liên quan PO/Bill; raw/MO cost dùng manufacturing cost report và phân bổ khi có căn cứ.
- [ ] Project Profitability (nếu available) phản ánh các khoản có liên kết; Sales Margin là dự kiến, không đồng nhất lãi thực. Tách expected margin, actual MO cost, design hours × hourly cost, vận chuyển thực, chi phí overhead phân bổ có giải thích. Không cộng cost work center và timesheet tổ xưởng trùng.
- [ ] Kiểm accounting Odoo 19: di chuyển kho cập nhật valuation vận hành; bút toán kế toán perpetual được ghi ở mức invoice/closing, tùy setup; không khẳng định mọi stock move tạo entry tức thời như bản cũ. Đối chiếu stock valuation report ↔ general ledger, bills to receive/invoices to issue, closing entry. Kiểm trial balance, journal entry và reconciliation. Hóa đơn demo lập trước giao cần phân biệt tiền nhận trước, doanh thu quản trị, kế toán phải rà thời điểm ghi nhận phù hợp; không coi bút toán mẫu là tư vấn thuế.
- [ ] Báo cáo cuối ngày: danh sách SO open, task chờ duyệt, unpaid/partial, MO waiting, shortage, delivery ready/overdue, invoice draft/post, aging, unmatched payment, PO chưa bill, QC failure, maintenance due. Kế toán bổ sung rồi báo chủ DN; khóa kỳ cuối tháng sau duyệt, không backdate để sửa demo.
- [ ] Dashboard cho chủ DN: số đơn/đang sản xuất/trễ, % đúng hạn, doanh thu đã ghi sổ (net tax), tiền thực thu, phải thu/trả, giá vốn, gross margin, chi phí vận hành, tồn hiện có/forecast/min, tỷ lệ QC pass, máy downtime và maintenance overdue. Tạo saved filter, pivot và Spreadsheet Dashboard nếu quyền. Mỗi tile có đơn vị, kỳ, drill-down và định nghĩa KPI ở mục 10.

## 7. Bộ master data đề xuất dùng để demo (giả lập)

**Quy ước:** VT-<nhóm><số>; TP-<nhóm><số>; DV-<nhóm><số>; prefix TN-DEMO trên description/tag. Kiểm SKU/External IDs toàn bộ (kể cả archive), tạo batch CSV import bằng Export-compatible template từ chính Odoo; không dùng ID số cứng ở DB khác. Dữ liệu dưới đây là mẫu thử mới, không phải giá thật hay tồn thực tế.

### 7.1 Nhân sự và phân quyền
| Vai trò | Người trong đồ án kiêm nhiệm (đề xuất, tùy nhóm chốt) | Quyền tối thiểu |
|---|---|---|
| Chủ DN / PM | Cao Thái Bảo | Quản lý dashboard, review/phê duyệt; admin chỉ khi cần và ghi log |
| Kinh doanh/CSKH | Vũ Lê Minh Anh | CRM/Sales User; tạo contact/quote, xem tiến độ, không post/register payment |
| Thiết kế/Project | Châu Hải Hàm | Project User/Timesheet, Documents đúng folder, không cấp quyền kế toán |
| Kho, mua, xưởng & kỹ thuật (trình diễn) | Võ Minh Quân | Inventory/Purchase, MRP/Quality/Maintenance tùy vai trò; không tự xác nhận tiền |
| Kế toán / Thu ngân | Mai Thị Hoài Linh | Accounting/Invoicing, payment/reconcile, báo cáo; không tự đổi bản thiết kế |

G0/G9: nhóm trưởng chịu A; từng owner R, người còn lại C/I. Đây là RACI bổ sung, không ghi đè phân công đang có. Trong thực tế cần 13 hồ sơ mock: 1 chủ, 2 sales, 2 designer, 1 quản đốc, 2 thợ in, 1 gia công, 1 đóng gói, 1 kho/mua, 1 kế toán, 1 kỹ thuật. Không cấp quyền admin hàng loạt; dùng test role riêng nếu có license. Test negative: Sales không đăng ký thanh toán; Designer không duyệt thu tiền; khách A không mở file khách B; thợ không đổi cost/price.

### 7.2 Contract/contact/pricing
| Nhóm | Dữ liệu | Bảng giá | Điều khoản mẫu |
|---|---|---|---|
| Khách lẻ | 4 contact mock | retail | Immediate |
| Đại lý | Đại lý Minh Tâm + 2 mock | −15% nhóm in/thiết kế đã được duyệt | Immediate |
| Doanh nghiệp | An Phát, Hưng Thịnh + 1 mock | −10% từ 10 đơn vị/dòng sản phẩm đủ điều kiện | Immediate |
| NCC | Giấy Tân Phát, Mực In Miền Tây, Decal Sao Mai, Bao Bì Phương Nam, Kỹ thuật Máy In Đại Phát (mock); bổ sung lựa chọn 2 khi demo RFQ | giá mua theo từng VT/UoM | 0/15/30 ngày giả lập tùy NCC |
| Carrier | Viettel Post (demo), nhận tại cửa hàng | 30.000/0 | không trùng phí |

Dùng contact hiện có nếu đúng định danh và được duyệt, tránh tạo bản sao; nộp đồ án dùng tên/mock và địa chỉ test.

### 7.3 UoM
Tờ, Hộp, Quyển, Bộ, Cái (đếm); ml (mực), m² (màng); chai 1 L = 1.000 ml; cuộn 50 m² = 50 m². Kiểm mua 2 chai → tồn 2.000 ml; nếu UoM riêng “Hộp 100 card” cần giữ ngữ nghĩa hộp khác với cái và BoM yield 1 hộp. Không đặt chuyển đổi đếm 1 hộp = 1 card. Xác nhận các bảng giá mua theo unit đúng.

### 7.4 17 nguyên vật liệu — giá trên đơn vị tồn và ngưỡng demo
| Code | Tên | UoM | Cost mẫu (VND) | Opening demo | Min | Max | NCC mock/lead time |
|---|---|---|---:|---:|---:|---:|---|
| VT-GI01 | Couche A3 300gsm | tờ | 1000 | 1200 | 300 | 1500 | Giấy Tân Phát/2d |
| VT-GI02 | Couche A3 150gsm | tờ | 650 | 200 | 300 | 1000 | Giấy Tân Phát/2d |
| VT-GI03 | Couche A3 250gsm | tờ | 900 | 600 | 150 | 800 | Giấy Tân Phát/2d |
| VT-GI04 | Ford A4 80gsm | tờ | 600 | 2000 | 500 | 3000 | Giấy Tân Phát/2d |
| VT-GI05 | Giấy mỹ thuật thiệp | tờ | 3000 | 500 | 100 | 600 | Giấy Tân Phát/3d |
| VT-MU01 | Mực C | ml | 500 | 2500 | 500 | 3000 | Mực In Miền Tây/3d |
| VT-MU02 | Mực M | ml | 500 | 2500 | 500 | 3000 | Mực In Miền Tây/3d |
| VT-MU03 | Mực Y | ml | 500 | 2500 | 500 | 3000 | Mực In Miền Tây/3d |
| VT-MU04 | Mực K | ml | 500 | 3000 | 600 | 4000 | Mực In Miền Tây/3d |
| VT-DC01 | Decal giấy A3 | tờ | 2500 | 30 | 100 | 400 | Decal Sao Mai/2d |
| VT-DC02 | Decal nhựa A3 | tờ | 5000 | 150 | 50 | 250 | Decal Sao Mai/3d |
| VT-MN01 | Màng cán bóng | m² | 8000 | 80 | 20 | 100 | Decal Sao Mai/3d |
| VT-MN02 | Màng cán mờ | m² | 9000 | 15 | 20 | 80 | Decal Sao Mai/3d |
| VT-MN03 | Nhũ ép kim | m² | 15000 | 15 | 5 | 30 | Decal Sao Mai/4d |
| VT-BB01 | Hộp card visit | cái | 2500 | 200 | 50 | 300 | Bao Bì Phương Nam/2d |
| VT-BB02 | Túi/bọc đóng gói | cái | 800 | 1000 | 100 | 1200 | Bao Bì Phương Nam/2d |
| VT-BB03 | Bìa/đóng quyển | cái | 1500 | 30 | 10 | 100 | Bao Bì Phương Nam/2d |

Opening chỉ áp dụng SKU test mới, kiểm 3 mã dưới Min để demo nhiều tình huống. Quy tắc Min/Max định hướng theo tiêu hao lead time + safety stock; khi có dữ liệu thật, tính Min = tiêu thụ bình quân/ngày × lead time + tồn an toàn; Max dựa chu kỳ đặt, MOQ, capacity.

### 7.5 Thành phẩm, dịch vụ, BoM và giá
**Work center:** WC-IN = 120.000/h; WC-GC = 80.000/h; WC-DG = 60.000/h. Công suất mock 1 job/slot/work center; hai máy in có thể tách 2 WC để thay máy; mục tiêu OEE mock 85–90%, không khẳng định thực tế. Operation times bên dưới là phút/đơn vị BoM; kiểm lại duration khi tăng số lượng. 
| Thành phẩm | Yield/đơn vị bán | Components cho 1 yield (số lượng mock) | In/GC/ĐG phút | Giá niêm yết đề xuất |
|---|---|---|---|---:|
| TP-DT01 Card visit | 1 hộp 100 chiếc | GI01 5 tờ; MU01–04 mỗi 2ml; BB01 1 | 2/2/1 | 39000 |
| TP-TR01 Tờ rơi | 1 tờ A3 | GI02 1; MU01–04 mỗi 0,2ml | 0,3/0,2/0,1 | 4500 |
| TP-PS01 Poster A3 | 1 tờ | GI03 1; MU01–04 mỗi 0,4ml | 0,5/0,3/0,2 | 8000 |
| TP-MN01 Menu cán bóng A3 | 1 tờ | GI03 1; MU01–04 mỗi 0,5ml; MN01 0,13m² | 0,6/0,6/0,2 | 12000 |
| TP-TN01 Tem decal A3 | 1 tờ | DC01 1; MU01–04 mỗi 0,5ml | 0,6/0,5/0,2 | 12000 |
| TP-TH01 Thiệp cưới ép kim | 1 bộ 10 thiệp | GI05 5 tờ; MU01–04 mỗi 1ml; MN03 0,05m²; BB02 1 | 2/3/1 | 60000 |
| TP-BN01 Biên nhận | 1 quyển 50 tờ | GI04 50; MU04 2ml; BB03 1 | 3/2/1 | 70000 |

BoM mẫu: 7 BoM, 37 component lines (nhóm MU01–04 tách thành 4 dòng), 21 operation nếu cả ba công đoạn có thật. Giá bán chỉ là ví dụ kiểm thử, cần tính lại sau BoM cost. Card mẫu: raw 5.000 + mực 4.000 + hộp 2.500 + work center (4.000 + 2.667 + 1.000) ≈ 19.167/hộp, chưa tính overhead phụ; đại lý 33.150, margin dự kiến ~42,2%. Với mọi SKU tính cost đầy đủ trước duyệt. Công thức giá niêm yết để đạt margin mục tiêu 22% sau giảm 15%: giá ≥ cost / [(1−0,15) × (1−0,22)] = cost/0,663. Rà lại thời gian theo batch thật, không dùng giá này nếu cost tính thực vượt ngưỡng.

| Dịch vụ | Giá test | Invoicing | Create on Order |
|---|---:|---|---|
| DV-TK01 Thiết kế mẫu in (gói) | 80000 | Ordered quantities/fixed price | Task trong project chung |
| DV-KF01 Kiểm file có sẵn | 0 hoặc giá đã duyệt | Ordered quantities | Task nếu thay cho DV-TK01 |
| DV-VC01 Phí vận chuyển | 30000 | Ordered quantities | Nothing; dùng delivery product |
| DV-CS01 Sửa thêm ngoài phạm vi (tùy chọn) | Báo giá riêng | Fixed/giờ theo thỏa thuận mới | Không tạo trùng task |

## 8. Thiết kế automation cần thiết và tích hợp

Tất cả rule phải có owner, model, trigger, điều kiện trước/sau, idempotency (cờ sent/activity tồn tại), thông báo, test dry-run. Không kích hoạt cho legacy/demo ngoài scope; giới hạn company 1 và tag batch mới. Chỉ phát sinh email tới địa chỉ test.

| ID | Trigger chuẩn | Điều kiện | Hành động mong muốn | Cách thực hiện |
|---|---|---|---|---|
| TN-R01 | +3 ngày từ quote_sent_at | SO sent, chưa trả lời, chưa gửi nhắc | Schedule activity cho sales | Date field riêng hoặc activity đặt khi gửi; không Last Updated |
| TN-R02 | Hết hạn/lần nhắc 2 | SO vẫn sent, không có phản hồi | Tạo activity review Lost/hủy | Không tự cancel; owner xử lý |
| TN-R03 | Confirm SO | DV-TK01/KF01 và job mới | Tạo task đúng 1 lần | Native Create on Order (không automation trùng) |
| TN-R04 | Stage Chờ khách duyệt +3 ngày từ demo_sent_at | Đúng project, chưa approval version hiện tại | Nhắc sales follow-up | Date field theo phiên bản hoặc activity |
| TN-R05 | Stage Đã duyệt | Đúng project, SO confirmed, file approved | Activity kế toán Create Invoice | Không tự post invoice |
| TN-R06 | +3/+6 ngày từ invoice due date | Posted out invoice, còn residual, không reversed/đã hủy | Email test/lịch review | Payment follow-up chuẩn hoặc activity; không auto credit/cancel |
| TN-R07 | Thay đổi payment/approval/materials/hold | SO confirmed, thu đủ verified, current file approved, vật tư đủ | Đề xuất release, activity tổ trưởng | Native/manual checkbox trước; khóa cứng cần kiểm khả năng |
| TN-R08 | Mẫu mới/đổi spec/hủy/hoàn tiền | Job đã release nhưng có thay đổi trọng yếu | Gỡ release, hold, báo quản đốc/kế toán | Task rule/kiểm thủ công; không tự hoàn trả |
| TN-R09 | MO hoàn tất + QC pass + Delivery Ready | Release hợp lệ, ready đủ lượng, chưa notify | Activity CSKH/Email test | Không dùng stage cũ 62; chuyển từ chứng từ thật; check one-time |
| TN-R10 | Ngày trước hạn giao 1 ngày | Delivery chưa Done, deadline hợp lệ | Activity quản lý | Saved filter + activity, hoặc automation theo date |
| TN-R11 | Forecast dưới Min | NVL active + Buy + vendor | Đề xuất RFQ | Native reordering, manual trước |
| TN-R12 | Ngày maintenance | Preventive đến hạn | Request/recurrence | Native Maintenance tùy cấu hình |
| TN-R13 | Payment/PO/Invoice/QC lỗi | Bất thường hoặc chênh lệch | Danh sách ngoại lệ | Saved filters/báo cáo cuối ngày |

Nếu không có quyền Studio: dùng Sales Activities, Project stage, Documents tag, payment follow-up và saved filter. Đánh dấu không tự động ở báo cáo. Trường x_ tùy chỉnh chưa tồn tại, phải tạo và đọc lại technical name/chọn kiểu đúng trước khi dùng domain; không copy ID stage từ DB cũ. Với automation actual, test rule chỉ một record trước khi bật.

### Ma trận tích hợp cần chụp và kiểm
| Nguồn | Đích | Khóa/trường logic | Bằng chứng |
|---|---|---|---|
| Contacts/CRM | Sales | partner_id, pricelist_id, opportunity_id | Smart button quotation từ lead |
| Sales | Project | SO item/service Create on Order, partner, task | SO Tasks → task |
| Task | Documents/Timesheets | project/task + file version; employee/date/hours | approved PDF, task timesheets |
| SO | Accounting | invoice_ids/invoice_origin, invoice lines link SO | create invoice từ SO |
| Invoice | Payment | matched payment/reconciliation, residual | Posted, Paid, payment record |
| SO | MRP/Inventory | origin, sale_line_id/MTO chain, stock moves | MO/delivery smart button |
| BoM/MO | Inventory/Purchase | components, qty, stock rule, shortage, RFQ | Replenishment → PO |
| PO | Receipt → Bill | PO line, received quantities, purchase references | 3 chứng từ, qty matched |
| MO/WO | Quality/Maintenance | product, workcenter, WO, QC check | pass/fail, request gắn |
| MO | Delivery | thành phẩm reserved cho SO, QC | delivery Ready, mô tả nguồn |
| Tất cả | Analytics/Reports | công ty, date, product, partner, analytic key | P&L/stock/margin/dashboards có drill down |

## 9. Kịch bản UAT và tiêu chí nghiệm thu

### UAT01 — đơn chuẩn xuyên suốt (Happy path)
Đại lý Minh Tâm (mock), gửi yêu cầu 5 hộp card visit + 1 gói design, giao Viettel Post. Dùng price mẫu mục 7, discount 15% chỉ hàng & thiết kế, không discount phí ship. 
1. Opportunity → quote: 5×33.150 + 68.000 + 30.000 = **263.750** VND trước thuế. Nếu thuế giả lập đồng nhất 8%, thuế 21.100, total **284.850** VND. Xác minh UI từng dòng, chính sách tax test và làm tròn.
2. Confirm SO từ CRM → task duy nhất, MO 5 hộp phát sinh/linked trong phương án MRP; delivery waiting; ghi mã thực tế, không lấy mã cũ minh họa. 
3. Designer tải v01, khách yêu cầu 1 lần chỉnh, v02 approve, ghi 0,5 giờ dự kiến/actual tùy test; file v02 duyệt mới là file xưởng dùng.
4. Thử start trước tiền — phải Hold theo checklist; nếu chưa có hard gate thì ghi rõ điều kiện quy trình không phải khóa phần mềm. Create invoice từ SO, Post, Register Payment 284.850, reconcile test để Paid (hoặc quy trình kế toán xác nhận thực nhận). Xác minh thanh toán không làm phát sinh thêm task/MO.
5. Kiểm vật tư BoM 5 hộp: GI01 25 tờ, mỗi mực 10ml, BB01 5. Đủ stock reserve; release, operator thực hiện work order với thời gian test. QC Pass; xưởng nhập 5 hộp. 
6. Delivery Ready thông báo khách đúng một lần, carrier phí 30.000, tracking demo; xác minh giao 5 hộp và stock FG về mức phù hợp, không giảm NVL lần hai. 
7. Đối chiếu SO/Invoice/Payment/Task/MO/Delivery; invoice residual 0, delivered 5, QC pass, file v02 và cost report, analytics. Dự kiến direct cost card ≈ 95.835 + giờ thiết kế (0,5h×80.000=40.000) + ship thực giả định 30.000 = 165.835; margin quản trị ≈ 97.915/263.750 ≈ 37,1% trước overhead, tùy actual/cost. Không coi là P&L chính thức.

### Bảng UAT
| Case | BP | Tình huống | Kết quả bắt buộc / minh chứng |
|---|---|---|---|
| UAT01 | 01–09 | Happy path trên | Một bộ chứng từ liên kết đúng, hoàn tất |
| UAT02 | 01 | 3 nhóm khách cùng SKU; doanh nghiệp 9/10 đơn vị; giá sàn | Giá đúng, phí giao không giảm, margin cảnh báo |
| UAT03 | 02 | File v01 fail review, v02 approve, v03 sau approve | Hold reset, file cũ còn, chỉ v03 approved được dùng |
| UAT04 | 03 | 0%, 50%, 100% (incl. in_payment) | 0/50/tiền chưa xác minh không release; đủ sau xác minh mới release |
| UAT05 | 03 | Quá hạn 3/6 ngày, hủy trước in | Một nhắc hợp lệ; Credit Note/refund/reconcile đúng nếu có; MO/delivery chưa thực hiện cancel |
| UAT06 | 04,05 | Decal thiếu Min / không đủ reserve | RFQ đúng vendor/qty; PO receipt/bill linked; tồn tăng đúng; MO resume |
| UAT07 | 05 | NCC giao thiếu/sai loại | QC fail hoặc backorder/return; bill theo received; không approve lệch |
| UAT08 | 06 | Hỏng 1 tờ, reprint | Ghi actual extra hoặc scrap, QC alert fail→pass, giá vốn/tồn đúng, không trừ đôi |
| UAT09 | 07 | Nhận tại cửa hàng & ship; partial delivery | Phí 0/30k, actual qty và backorder, đúng địa chỉ, một notification |
| UAT10 | 07 | Khách phản hồi lỗi sau giao | Return/quality complaint theo case, credit note nếu hợp lý; giữ lịch sử |
| UAT11 | 09 | Máy kẹt giữa job / lịch định kỳ | Request có thiết bị/time/job, đổi máy/lịch, closed và recurring đúng |
| UAT12 | 08 | Đối chiếu P&L và kho | Invoice/payment/revenue/cost/stock valuation theo chứng từ; không cộng đôi analytic |
| UAT13 | all | Kiểm phân quyền | Các role không vượt quyền, portal khách khác không truy cập |
| UAT14 | all | Chạy automation/update lặp lại | Không spam, không sinh task/RFQ/MO/invoice lần hai |
| UAT15 | all | Cross-company | Không tạo/sửa chứng từ ở My Company; report/company scope đúng |

**Mẫu log UAT:** ID, ngày giờ, tester, data key (SO/PO/MO...), Preconditions, Steps, Expected, Actual, Pass/Fail, lỗi, ảnh/link, owner, retest ngày. Pass tiêu chí bắt buộc khi tất cả P0 đạt, không có lỗi mất dữ liệu, sai sổ, bypass release hay trừ tồn đôi. Nếu hard gate ngoài khả năng SaaS: UAT04 ghi pass nghiệp vụ thủ công và limitation kỹ thuật riêng, không đánh dấu pass khóa cứng. Mỗi case chạy trên record mới độc lập; không thay ngày/giá trị posted để ép kết quả. 
### Bộ ảnh/video cho báo cáo
- 01: Org chart, company, user roles (che thông tin nhạy cảm); ảnh settings từng app và danh mục.
- BP01: pipeline, contact/pricelist, quote, SO link.
- BP02: project Kanban, task v01/v02, approval evidence, timesheet + smart button.
- BP03: invoice, register payment, Paid/reconcile, partial hold; credit note nếu case.
- BP04: tồn trước/sau, Replenishment thiếu SKU, rule Min/Max.
- BP05: RFQ so sánh, PO, receipt, vendor bill & QC/partial.
- BP06: BoM, work center, MO từ SO, work orders, QC fail/alert, consume, sản lượng/giá thành.
- BP07: Delivery ready, carrier/pickup, validate, delivered qty.
- BP08: P&L, aging, analytic, stock valuation/closing, dashboard/drill-down.
- BP09: equipment, preventive calendar/recurrent, corrective và downtime.
- Mỗi hình có nhãn BPxx_01… và caption dưới ảnh, mã chứng từ xuyên suốt; bảng đánh số phía trên. Thu video 5–10 phút, có PDF/screenshot backup nếu mạng gián đoạn.

## 10. KPI và báo cáo vận hành

| KPI | Cách tính / nguồn dữ liệu | Mục tiêu demo (giả định) |
|---|---|---|
| Đơn cần xử lý | SO confirmed chưa giao đủ, task/MO status | Xem từng stage |
| Báo giá → Chốt | Won opportunities / opportunity đủ kỳ | Baseline, không bịa tăng trưởng |
| Lead time | Từ nhận order/chốt giá tới giao Done | Theo ngày, mục tiêu giảm so baseline đo |
| Đúng hạn | SO giao đủ trước/sát promised date / SO giao đủ | ≥95% thử |
| Duyệt mẫu lần đầu | Approved without revision / mẫu duyệt | Đo % nếu có history |
| Gate pass | Job start đã đủ approval/paid/material / job start | 100% |
| Tỷ lệ QC đạt | QC pass / tổng QC, tách kiểm lần đầu | ≥95% test theo case |
| Hao hụt | (actual−planned) / planned theo VT/UoM | Theo SKU; không gộp ml với tờ |
| Tồn dưới Min | SKU forecast dưới mức rule + replenishment | Không hết vật tư thiết yếu |
| Doanh thu thuần | Invoice posted sale trừ credit note, chưa VAT, theo kỳ xác định | Drill-down |
| Tiền đã thu | Payment/reconciled cash/bank theo kỳ, không gồm refund nhầm | Đối chiếu |
| Công nợ | Aged receivable/payable residual theo kỳ | Unpaid/partial rõ |
| Lợi nhuận gộp | Doanh thu thuần − giá vốn đã xác định | Tách khỏi Opex |
| Job margin | Revenue job − raw/work center/giờ thiết kế/ship/overhead phân bổ | ≥22% sau đại lý nếu khả thi |
| Downtime/MTTR | Tổng giờ máy dừng, thời gian sửa/lần repair | Dữ liệu maintenance |
| OEE | availability × performance × quality nếu có đủ telemetry/WO | Không báo số giả |

Mục tiêu gợi ý không phải kết quả thực nghiệm. Với khảo sát 15–30 đơn/ngày, khi có dữ liệu đo thực mới so sánh thời gian tìm hồ sơ (hiện 15–30 phút) và tiến độ. Đặt filter từng kỳ/company, chỉ tính giao dịch theo scope demo trong báo cáo demo; không lẫn legacy.

## 11. Phương án rút gọn nếu giảng viên không yêu cầu Manufacturing

Vẫn trình diễn BP01–BP09 nhưng BP06 dùng Project với luồng: Chờ tiền → Chờ vật tư → Sẵn sàng in → Đang in → QC → Gia công → Đóng gói → Sẵn sàng giao → Hoàn tất. Dùng 1 task/order hoặc subtask có thứ tự, Timesheets, Checklist QC bằng task, inventory chuyển/ghi tiêu hao có lý do, kho hàng thành phẩm/phiếu giao nếu theo dõi vật lý đúng. Bảo trì không cần work center; gắn thiết bị + SO/task. **Trong mô hình này không tuyên bố BoM, MTO/MO, OEE, costing tự động hay tích hợp QC theo work order nếu không triển khai.** Nếu không ghi nhận FG theo MO cần thiết kế phương pháp hàng dịch vụ và phiếu giao/ghi nhận tồn phù hợp; không dùng inventory adjustment để giả lập sản xuất hàng ngày mà không có kiểm soát. MRP là phương án nâng cao khớp phần cuối HUB; quyết định phạm vi phải được phản ánh thống nhất ở chương 1, BPMN, thư viện dữ liệu, demo.

## 12. Bảo mật, backup, vận hành, rollback
- Mỗi người tài khoản riêng, quyền tối thiểu, quản trị tạm thời có kiểm soát; hạn chế admin/Studio. Không đưa mật khẩu, API key, thông tin khách, giấy tờ thuế và tài khoản thật lên tài liệu; dùng xác thực mạnh/2FA nếu nền tảng hỗ trợ.
- Tách company, khách/portal, quyền Documents và các thư mục; test chia sẻ chỉ đúng approved file, thu hồi link khi cần; không public folder. Chatter lưu dấu vết thay đổi, không khẳng định mọi trường có audit nếu chưa kiểm.
- Cloud Odoo education phù hợp đồ án vì không duy trì server riêng; khả năng backup/duplicate/restore tùy quyền và phiên bản. Export baseline và backup theo chức năng platform; test restore nếu có quyền, bảo vệ file. Nếu production cần kế hoạch backup, restore test, RPO/RTO và DR do DN phê duyệt; không mặc định archive là backup.
- Rollback: tắt automation mới, revert cấu hình có log, archive dữ liệu master mới chưa có sử dụng; chứng từ posted/Done thì dùng thủ tục kế toán/kho chuẩn (credit note, reverse, return, cancel khi hợp lệ) với duyệt, không xóa. Nếu đã thay COA/valuation thì kế toán đánh giá trước khi rollback.
- Triển khai thực tế: pilot 1 nhóm khách/1 loại sản phẩm vài ngày, nhập song song và đối chiếu, đào tạo role, sign-off, cutover; không nhập toàn bộ lịch sử trước khi chuẩn hóa danh mục. Odoo không thay đổi nghiệp vụ thiết kế/in chuyên môn ngoài việc chuẩn hóa dữ liệu, truy vết và bàn giao.
- Tiêu chí bàn giao: có cấu hình documented, password/key do owner quản lý, danh sách module/version, master list/import templates, mapping, lịch automation, SOP, testcase, hướng dẫn, ảnh, báo cáo và danh sách giới hạn.

## 13. Backlog công việc và Definition of Done
| ID | Công việc | Mức | Người R (đề xuất) | Done khi |
|---|---|---|---|---|
| T01 | Snapshot/export/company/automation review | P0 | Quân + Bảo | Có baseline và xác nhận phạm vi |
| T02 | Organization, user roles, permissions | P0 | Bảo | Test role/cross-company |
| T03 | Canonical products/UoM/category/pricelist/vendors | P0 | Quân + Minh Anh | Mapping và giá/cost/min đúng |
| T04 | CRM, quote/SO, notifications | P0 | Minh Anh | UAT02 và CRM link pass |
| T05 | Project, Documents, evidence, timesheets | P0 | Hải Hàm | UAT03 pass |
| T06 | Invoice/payment/release and reversal | P0 | Hoài Linh + Bảo | UAT04/05 pass, audit |
| T07 | Stock/reorder/PO/receipt/bill | P0 | Quân + Hoài Linh | UAT06/07 pass |
| T08 | BoM, WC, MTO, QC/actual | P0 nếu MRP | Quân + Hải Hàm | UAT08 và MO link pass |
| T09 | Delivery & returns | P1 | Minh Anh + Quân | UAT09/10 pass |
| T10 | Maintenance | P1 | Quân | UAT11 pass |
| T11 | Analytic/P&L/dashboard | P1 | Hoài Linh | UAT12 pass |
| T12 | Automation, UAT & role test | P0 | cả nhóm; Bảo A | UAT01–15 + bug log |
| T13 | Sửa báo cáo/BPMN, ảnh, SOP, video | P0 | cả nhóm | Phạm vi và bằng chứng thống nhất |

Sau mỗi giai đoạn: lưu config log (ai, khi nào, vật thể, before/after, lý do, test, rollback). P0 lỗi nghiêm trọng phải sửa trước P1. P2 chỉ làm sau happy path ổn định.

## 14. Nội dung cần bổ sung cho báo cáo đồ án
1. Giới thiệu: lý do, mục tiêu định lượng, giới hạn, sơ đồ tổ chức, stakeholder; bảng BP01–09 in-scope và MRP optional/nâng cao.
2. Tổng quan ERP/Odoo: module, dữ liệu tập trung; nêu hiệu quả kỳ vọng, không thổi phồng kết quả trước UAT.
3. BPMN General + từng BP: chọn phiên bản sửa, bỏ hình cũ/trùng; mỗi BP có AS-IS/TO-BE, role, step, master/transaction data + technical name đã kiểm bằng Odoo, integration, ngoại lệ, ảnh và kết quả UAT. Sửa BP08 mục 3.9, BP09 3.10.
4. Phương pháp triển khai/hạ tầng: cloud education, lộ trình, migration, quyền, pilot.
5. An ninh, an toàn thông tin, backup & recovery; luồng phê duyệt thanh toán/file.
6. RACI/Gantt thực tế, % đóng góp do nhóm thống nhất, không tự gán.
7. Kết luận: giải quyết chậm tiến độ, file nhầm, tồn thiếu, sai invoice; giới hạn sản xuất giả lập, hard gate, thuế, Zalo, chi phí, bảo trì; bài học từ hệ thống cũ.
8. Phụ lục bộ test, data dictionary, mapping, automation, ảnh/caption, nguồn tham khảo; giữ mã SO thật từ demo mới.

## 15. Điểm chốt trước khi bắt đầu thực hiện trên database

- **Chốt 1:** Dùng MRP+Quality làm bản đầy đủ theo HUB cuối, hay bỏ MRP theo góp ý giảng viên? Khuyến nghị bản đầy đủ, nhưng phạm vi chính có thể giảm.
- **Chốt 2:** Có được tạo bản sao/DB test không, hay bắt buộc dùng database giáo dục hiện hữu? Nếu không có clone, cần quy ước dữ liệu mới và approval chỉnh rule đang active.
- **Chốt 3:** Thanh toán ngay 100% mọi nhóm (bám khảo sát) hay có tín dụng/cọc riêng? Khuyến nghị tất cả trả trước 100% mới in.
- **Chốt 4:** Xác nhận giá, số lượng, UoM, định mức, lịch demo chỉ là mock, tax/localization do kế toán/nhóm quyết định; không ghi đè dữ liệu thật.
- **Chốt 5:** Quyền admin và khả năng hard gate/Studio, phạm vi các thao tác MCP; cần xác nhận trước các thay đổi trên Odoo. 
- Sau chốt, bắt đầu T01: kiểm lại live data, backup/export và lập bảng mapping; tuyệt đối chưa chạy sản xuất/hóa đơn mới nếu các rule 3/5 phút chưa được cô lập.

## 16. Tài liệu kỹ thuật Odoo tham chiếu
Hướng dẫn Odoo 19, kiểm tên menu theo UI/phiên bản thực tế:
- Sales và quotation: https://www.odoo.com/documentation/19.0/applications/sales/sales/sales_quotations.html
- Service liên kết task/project: https://www.odoo.com/documentation/19.0/applications/sales/sales/invoicing/time_materials.html
- Reordering: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/reordering_rules.html
- MTO: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/mto.html
- Routes: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/use_routes.html
- Quality control points: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/quality/quality_management/quality_control_points.html
- Payments: https://www.odoo.com/documentation/19.0/applications/finance/accounting/payments/online.html
- Accounting inventory valuation: https://www.odoo.com/documentation/19.0/applications/finance/accounting/get_started/inventory_valuation.html
- Odoo 19 valuation changes: https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/product_management/inventory_valuation/using_inventory_valuation.html
- Automation: https://www.odoo.com/documentation/19.0/applications/studio/automated_actions.html

**Kết luận:** triển khai thành công không phải tạo nhiều bản ghi rời rạc; đó là hoàn thành một SO mới có dữ liệu liên kết, đúng file, đúng tiền, đúng vật tư, đúng QC, đúng giao hàng và báo cáo đối soát được. Sau khi happy path đạt, mở rộng dần các SKU và ngoại lệ.

---

# PHẦN II — ĐỐI CHIẾU YÊU CẦU GIẢNG VIÊN VÀ RUNBOOK THỰC THI DÀNH CHO AI
**Bổ sung phiên bản 2.0, 18/12/2026.** Căn cứ mới: **Hướng dẫn Triển khai Đồ án Hệ thống ERP.pdf** (3 trang), bổ sung cho PROJECT HUB và khảo sát doanh nghiệp. Phần I vẫn là thiết kế nghiệp vụ/master data. Phần II là chỉ dẫn thao tác, đầu ra và tiêu chí kiểm chứng cho AI. Các mốc “đã có” ở mục 3 là snapshot lần đọc trước, không được dùng như trạng thái live khi bắt đầu thực thi.

## 17. Ma trận truy vết yêu cầu giảng viên → hệ thống → bằng chứng
Yêu cầu bắt buộc chỉ được đánh dấu ĐẠT khi có minh chứng thực tế, không phải khi đã có kế hoạch. Các mục khuyến khích không phải điều kiện bắt buộc; nhóm 5 người chịu trách nhiệm kiểm tra và ký xác nhận. Trích ý từ PDF; phần lớn đã có trong plan, các cột dưới đây bổ sung cách kiểm chứng và sản phẩm đầu ra.

| ID | Yêu cầu theo PDF | Cách đáp ứng | Minh chứng và tiêu chí nghiệm thu | Người/AI |
|---|---|---|---|---|
| REQ01 | Nhóm 05 sinh viên, doanh nghiệp cụ thể; khảo sát thực tế được cộng điểm (tr.1) | DNTN In Thủy Nguyên; dùng hồ sơ khảo sát hiện có và dữ liệu số hóa | Hồ sơ phỏng vấn, sơ đồ hiện trạng, mục tiêu, mapping vấn đề→giải pháp; không công bố dữ liệu nhạy cảm | AI tổng hợp, nhóm/doanh nghiệp xác nhận |
| REQ02 | Nền tảng ERP (tr.1) | Odoo Education trên database nhóm; kiểm version và apps | Screenshot company/app/version; môi trường test hoặc namespace test được duyệt | AI |
| REQ03 | Phạm vi, nỗi đau và quy mô, cơ cấu tổ chức (tr.1) | BP01–09, 15–30 đơn/ngày theo khảo sát, 10 phòng/tổ đề xuất; MRP tùy xác nhận | Scope in/out, AS-IS → TO-BE, ảnh org chart, phân biệt nhân sự thực/mock | AI + nhóm duyệt |
| REQ04 | BPMN và đặc tả từng nghiệp vụ (tr.1) | Kiểm General, BP01–09 trong BPMNs.drawio; đối chiếu hệ thống sau cấu hình | BPMN có actor, gateway, sự kiện, luồng/tín hiệu liên kết, normal & exception; không có bước “tự động” nếu làm thủ công | AI sửa bản sao sơ đồ/tài liệu nếu được giao, nhóm duyệt |
| REQ05 | Tích hợp quy trình (tr.1) | CRM→SO→Task→Approval→Invoice→Payment→MO/QC→Delivery; kho→Purchase→Receipt→Bill | Chụp smart button/record IDs từ cùng SO, PO; đối chiếu nguồn/đích/chứng từ và quy tắc sinh tự động | AI |
| REQ06 | Tình huống ngoại lệ và cách xử lý (tr.2) | Test bắt buộc UAT02–11, thêm lỗi hạ tầng/quyền, kiểm database sau xử lý | Expected/actual, ảnh trước–sau, trạng thái, số lượng/tiền đối soát; lỗi thực tế có bug log | AI |
| REQ07 | Đề xuất tối ưu hóa quy trình (tr.2) | Tập trung pipeline, giá tự động, kiểm phiên bản, release gate, min/max, BOM, QC, dashboard | Bảng hiện trạng→giải pháp→KPI và đo thử; không tuyên bố cải thiện thực tế nếu chưa đo | AI + nhóm |
| REQ08 | Mẫu báo cáo cho người dùng và quản lý từng nghiệp vụ (tr.2) | Mục 19.3, saved filters, pivot/report, dashboard và drill-down | Với mỗi BP có ít nhất 1 báo cáo tác nghiệp và 1 góc nhìn quản lý (có thể cùng report lọc khác nhau); kỳ/ngày/company/đơn vị rõ | AI |
| REQ09 | Dữ liệu: đặc tả trường/thuộc tính từng module, Master và Transaction (tr.2) | Mục 18 + xác minh schema live, export và data dictionary thực tế | Tên kỹ thuật, label, kiểu, bắt buộc, quan hệ, nguồn và validation; ít nhất các model nghiệp vụ chính; trường tùy biến gắn đúng quyền | AI |
| REQ10 | Chụp màn hình cấu hình và thao tác thật (tr.2) | Mục 9, 19.2, 21 | Từng BP có ảnh cấu hình, thao tác/ngoại lệ, kết quả/báo cáo; chụp UI thật Odoo, không tạo ảnh giả; che thông tin nhạy cảm | AI thao tác và chụp; nhóm kiểm |
| REQ11 | Tư vấn mô hình triển khai Cloud/On-prem/Hybrid, hạ tầng, ưu nhược điểm (tr.2) | Mục 20.1 | Kiến trúc đề xuất Odoo Education cloud, so sánh 3 phương án và sơ đồ/trách nhiệm, giới hạn nền tảng | AI |
| REQ12 | Lộ trình và phương pháp Waterfall/Scrum (tr.2) | Mục 5 + 20.2 | Sprint/backlog, milestone, Definition of Done, RACI, log thay đổi và nghiệm thu; giải thích lý do chọn | AI + nhóm |
| REQ13 | Authorization theo role/group (tr.2) | Mục 7.1, 12, 20.3 | Ma trận quyền + ảnh settings/group + test positive/negative; không tuyên bố bảo mật nếu chưa test từng role | AI + admin |
| REQ14 | Chính sách mật khẩu và Audit Trail (tr.2) | Mục 20.3, kiểm giới hạn SaaS | Chính sách đề xuất và bằng chứng cơ chế actual; thử đổi trường tracked/chatter; trường không log ghi rõ hạn chế | AI + admin |
| REQ15 | Backup và hệ thống dự phòng (tr.2) | Mục 12 + 20.4 | Export, log backup, RPO/RTO mục tiêu, phương án restore, bài kiểm tra nếu được quyền; không giả mạo backup/DR | AI + admin |
| REQ16 | Phân công và % đóng góp 5 thành viên (tr.3) | RACI hiện có + backlog mục 13 | Bảng 5 người, công việc, bằng chứng, % tổng 100 do nhóm thống nhất; không tự gán tỷ lệ | AI chuẩn bị bảng và tính; nhóm xác nhận |
| REQ17 | Kiến thức, ưu/nhược, yếu tố thành công, bài học, phát triển (tr.3) | Mục 19.4 | Chương đánh giá gắn kết quả test/cấu hình, nêu giới hạn và bài học quản trị thay đổi, làm sạch, tích hợp FI | AI |
| REQ18 | Báo cáo in định dạng luận văn Khoa HTTT (template GV) (tr.3) | Dùng “Copy of TEMPLATE BÁO CÁO ĐỒ ÁN.docx” sau khi xác minh template | Báo cáo hoàn chỉnh, mục lục, caption, thuật ngữ, danh mục bảng/hình, nguồn, check in/PDF | AI (chỉ khi được yêu cầu tạo báo cáo) + nhóm |
| REQ19 | Thuyết trình 10 phút, demo ERP, Q&A (tr.3) | Mục 19.5 | Rehearsal 10 phút; ưu tiên case tích hợp, tùy chỉnh/gate, QC fail, thiếu NVL; video/ảnh dự phòng | AI chuẩn bị, nhóm thuyết trình |
| OPT01 | Khuyến khích khảo sát/tư vấn/triển khai thực tế (tr.1,3) | Dùng phỏng vấn, pilot; xin feedback chủ DN | Biên bản hoặc xác nhận thực tế nếu có, không giả chữ ký/điểm cộng | Nhóm |
| OPT02 | Lập trình/customization, hosting online (tr.3) | Chỉ dùng Studio/automation nếu Odoo Education cho phép; custom addon chỉ trên hạ tầng được duyệt | Rule config và UAT hard gate; nếu không thể, nêu prototype và limitation | AI |
| OPT03 | AI, BI, automation, ML/DL, Big Data (khuyến khích, tr.3) | Ưu tiên AI hỗ trợ vận hành, dashboard/BI, workflow automation. ML/DL/Big Data để hướng phát triển nếu chưa đủ dữ liệu | 1 demo có ý nghĩa: cảnh báo đơn trễ/thiếu NVL và đề xuất thao tác từ dữ liệu đã lọc, người duyệt; không bịa model accuracy | AI |

### Phạm vi chuyển đổi theo nỗi đau
| Hiện trạng xác nhận từ khảo sát | Quy trình mục tiêu | Đo trước/sau (chỉ báo cáo kết quả đo thật) |
|---|---|---|
| Báo giá và theo dõi qua nhiều kênh, nhiều giá | BP01: một CRM pipeline + pricelist | Thời gian tra giá/lập báo giá; số cơ hội không phản hồi |
| Lưu file cục bộ, nguy cơ in nhầm bản | BP02: task + version/evidence | Tỷ lệ đơn có version duyệt; thời gian tìm hồ sơ |
| Chuyển giao thanh toán/in bị chậm hoặc sai | BP03: kế toán xác nhận + gate release | Số đơn bắt đầu khi chưa thu đủ; thời gian từ payment đến release |
| Kho kiểm thủ công, thiếu vật tư, mua chưa đồng bộ | BP04/05: forecast, Min/Max, RFQ→Receipt→Bill | Số thiếu vật tư, chênh tồn kiểm kê; lead time nhập |
| Khó xác định tiến độ và lỗi in | BP06: MO/WO/QC hoặc task nếu out-of-scope MRP | Đơn trễ/good qty/QC first-pass/hao hụt |
| Giao hàng nhầm hoặc không biết đã giao | BP07: delivery linked, tracking, actual qty | % giao đủ đúng hạn và thời gian tìm phiếu |
| Tính doanh thu, chi phí thủ công | BP08: analytic, report, reconciliation | Thời gian chốt báo cáo, số chứng từ lệch |
| Máy lỗi làm gián đoạn đơn | BP09: lịch/lỗi/gắn job | Downtime, preventive overdue, MTTR |

## 18. Từ điển dữ liệu — đặc tả phải tự kiểm chứng qua AI
Các tên kỹ thuật dưới đây là ứng viên điển hình cho Odoo; tên/kiểu/selection/readonly phụ thuộc phiên bản, Apps và quyền. AI bắt buộc gọi danh sách model và schema live trước khi lọc/tạo/sửa, không tự gán technical name, numeric ID hoặc selection chưa xác thực. Đặc tả bắt buộc của giảng viên phải được xuất sau triển khai thành bảng thực tế: BP | model | nhãn | field | type | relation | required | readonly | default/selection/UoM | validation | source | mẫu | bằng chứng. Không ghi required dựa trên suy đoán; lấy từ schema/UI hoặc test hợp lệ. Trường “x_*” chỉ là logical spec, chưa tồn tại; tạo qua Studio nếu quyền cho phép và xác minh tên thật.

### 18.1 Master data / Configuration
| BP | Model | Trường trọng yếu (ứng viên, lấy schema live để chốt) | Quy tắc nghiệp vụ |
|---|---|---|---|
| All | res.company | name (text), partner_id (M2O), currency_id (M2O), address/country/localization liên quan | Company 1 là scope đã đọc; xác nhận đúng trước ghi; VND |
| All | res.users, res.groups, hr.employee, hr.department, hr.job | user.name, login, company_ids, permission groups theo bản cài; employee.name/user_id/department_id/job_id/parent_id/work hours/hourly cost; department.parent_id/manager_id | 5 user, group least privilege; hồ sơ giả lập không nhất thiết có login |
| 01/05/07 | res.partner, res.partner.category | name, is_company, parent_id, type (invoice/delivery), phone/email, street/city, category_id, property_product_pricelist, payment terms/receivable/payable property | Tag theo nhóm khách/NCC; không giả thông tin thật; xác minh property theo company |
| 01/06 | product.template, product.product | name, default_code, type, is_storable/Track Inventory, sale_ok, purchase_ok, list_price, standard_price, categ_id, uom_id, invoice_policy, service_tracking, route_ids, seller_ids | SKU unique cả archive; variant liên kết template; goods vs service; fixed price, không tạo trùng task |
| 01 | product.pricelist, product.pricelist.item | name, currency_id, company_id; pricelist_id, applied_on, product/category, min_quantity, compute_price, price_discount hoặc fixed_price | Ưu tiên rule chính xác; loại trừ ship; kiểm 9/10 |
| 01 | crm.stage, crm.team, crm.tag, crm.lost.reason | name, sequence, is_won, team_id/visibility | Stage chốt giá triển khai nhất quán; lý do loss |
| 02 | project.project, project.task.type, project.tags, documents.tag | name, company_id, allow_timesheets, billable và visibility tùy edition; stage.name/sequence/project_ids | 1 project design, stage gắn đúng project; phiên bản file rõ |
| 04 | uom.uom, product.category, stock.warehouse, stock.location, stock.route, stock.warehouse.orderpoint | UoM ratio/cách đóng gói; category.parent_id/costing/valuation; WH code; location.usage/location_id; orderpoint.product_id/location_id/product_min_qty/product_max_qty/trigger/route/vendor fields | Cùng UoM cho purchase/stock/BoM; location đúng; min≤max; Manual trước |
| 05 | product.supplierinfo | partner_id, product_tmpl_id, product_id, min_qty, price, delay, currency_id, company_id | NCC active; giá mua đúng UoM và tiền tệ; ít nhất một NCC/SKU |
| 06 | mrp.bom, mrp.bom.line, mrp.workcenter, operation model (khám phá model live) | BoM.product_tmpl_id/product_qty/product_uom_id/code/bom_line_ids/operation_ids; component.product_id/product_qty/product_uom_id; WC.name/code/costs_hour/capacity; operation.workcenter_id/duration/sequence | 1 yield rõ; không trùng định mức; demo 7 BoM/37 component lines/21 operations nếu chọn MRP |
| 05/06 | quality.point, quality.alert.team | title, products/category, operation type, operation/WO, test type, frequency, team_id | QCP đúng SKU/receipt/WO, Pass-Fail, không trùng |
| 07 | delivery.carrier | name, product_id, delivery_type, fixed_price, company_id | Pickup 0, ship mẫu 30.000; không tạo phí hai lần |
| 03/08 | account.account, account.journal, account.tax, account.payment.term, account.analytic.plan, account.analytic.account, account.analytic.distribution.model | code/name/account_type, journal.type/code, tax.amount/type_tax_use; payment term lines; analytic.plan_id, distribution model partner/category/product + analytic_distribution | Kiểm localization và chart thực; tax test do nhóm chốt; từng chiều allocation 100%; không lẫn company |
| 09 | maintenance.equipment, maintenance.equipment.category, maintenance.team, maintenance.stage | name, category_id, maintenance_team_id, technician_user_id, serial/model (mock), workcenter field nếu có; stage/sequence | Giữ 4 máy; người chịu trách nhiệm, lịch, liên kết WC khi có MRP |

### 18.2 Transaction data / Chứng từ
| BP | Model | Trường trọng yếu (ứng viên) | Nguồn/destination và validation |
|---|---|---|---|
| 01 | crm.lead | name, partner_id, user_id, team_id, stage_id, type, expected_revenue, tag_ids, order_ids | lead từ yêu cầu; tạo SO qua opportunity, order_ids có chứng từ |
| 01 | sale.order, sale.order.line | name, partner_id, opportunity_id, pricelist_id, date_order, validity_date, commitment_date, state, order_line, invoice_ids, amount_untaxed/tax/total; line.product_id/product_uom_qty/product_uom/price_unit/discount/tax_ids/qty_delivered | Confirm qua UI; price đúng tag; commitment_date và payment theo khảo sát; trạng thái tự hệ thống |
| 02 | project.task, documents.document, ir.attachment, account.analytic.line (timesheet) | task.name/project_id/stage_id/partner_id/user_ids/sale_line_id/allocated_hours/date_deadline; document.name/folder_id/tag_ids; attachment.res_model/res_id; timesheet.employee_id/project_id/task_id/date/unit_amount + description | 1 task/order, 2 version file, evidence customer; timesheet ≤/≠ allocated hợp lý; tài liệu mock |
| 03 | account.move, account.move.line, account.payment | move.move_type/partner_id/invoice_origin/invoice_line_ids/invoice_date/invoice_date_due/amount_total/amount_residual/payment_state/state; line.product_id/quantity/price_unit/account_id/tax_ids/analytic_distribution; payment.partner_id/amount/date/journal_id/payment_type/state | Tạo từ SO/PO và action chuẩn; link invoice lines, payment match; partial/paid; credit note bằng wizard; không sửa computed |
| 04/05/07 | stock.quant, stock.picking, stock.move, stock.move.line, stock.scrap | product_id, location_id, quantity/reserved/forecast; picking.picking_type_id/origin/sale_id/purchase_id/state/partner_id/carrier; move.product_id/product_uom_qty/quantity/location_id/location_dest_id/state; scrap.qty/location | Read-only quant/forecast, physical inventory wizard; receipt/delivery actual qty, backorder/return; giữ trace |
| 05 | purchase.order, purchase.order.line | partner_id/date_order/date_planned/state/order_line/amount_total; line.product_id/product_qty/price_unit/taxes/qty_received/qty_invoiced | RFQ→PO chọn NCC; receipt qty đúng; vendor bill từ PO theo received; không double bill |
| 06 | mrp.production, mrp.workorder | MO.product_id/product_qty/bom_id/origin/sale_line_id/move_raw_ids/move_finished_ids/state; WO.production_id/workcenter_id/state/duration/qty | Tự sinh MTO nếu có; release trước start; actual/Scrap/QC; Mark Done qua UI |
| 05/06 | quality.check, quality.alert | product_id/point_id/picking_id/workorder_id/quality_state; alert.name/team_id/stage_id/product_id/description | Fail tạo alert và hold; rework/re-test; không xóa fail |
| 07 | stock.picking và stock.move | origin, sale_id, partner_id, carrier_id, tracking_ref nếu có, state, move_ids, actual qty, scheduled_date/date_done | Ready ≠ Done; pickup/ship; verify address/quantity; return bằng wizard |
| 08 | account.analytic.line, account.move.line, account.report | account_id/date/amount/unit_amount, move_line liên kết; account_id/debit/credit/balance/analytic_distribution | Báo cáo theo company/kỳ; posted vs draft; cost đúng nguồn, không double count |
| 09 | maintenance.request | name, equipment_id, maintenance_team_id, maintenance_type, schedule_date, duration, stage_id, workcenter_id/production_id nếu có, close date, description | Preventive/corrective; record sự cố ngay; completion đúng thực tế |
| All | mail.activity, mail.message, base.automation | model/res_id, activity_type_id, user_id/date_deadline/summary; chatter tracked update; automation.model_id/trigger/date/range/filter/actions được xác minh | Follow-up một lần/sự kiện, company scope; không dùng write_date làm mốc sent; log actual |

### 18.3 Dữ liệu tùy chỉnh logic (chỉ khi nền tảng cho phép)
- Job reference (Text, unique logic), specification (structured text/field), artwork_version_current (Text), artwork_version_approved (Text), proof_ref (Attachment/Link), approved_at (DateTime), approved_by (User/Contact theo mô hình), payment_verified_at (DateTime), payment_verified_by (User), material_status (Selection), release_state (Selection Hold/Ready/Released/Revoked), released_at/by, hold_reason (Text), notified_ready_at (DateTime), tracking number, promised date.
- Chủ thể dữ liệu là SO/job/task đã liên kết, không tạo một bản ghi riêng cho mọi field nếu Odoo native đã có. Ưu tiên native và related field đọc; ghi ở nguồn chính. Tách “approved version” khỏi “quotation accepted”. Chỉ kế toán/quản đốc được xác nhận trường liên quan; không dùng checkbox mở khóa cho mọi user.
- Hạn chế SaaS: nếu không có Studio/authorization đủ mạnh, dùng checklist/activity/chatter với format chuẩn [SO][VERSION][APPROVED][PAYMENT][MATERIAL][RELEASE]; báo cáo đây là kiểm soát thủ công, không giả là hệ thống khóa kỹ thuật. Không đưa code Python không kiểm chứng vào automation hoặc chạy shell trên SaaS.

## 19. Báo cáo, BPMN, ngoại lệ, minh chứng và thuyết trình

### 19.1 Checklist BPMN theo từng BP
AI kiểm tra BPMN bản mới và tài liệu PROJECT HUB sau khi UAT, không chỉ sửa tên module. Giữ file BPMNs.drawio gốc, nếu được giao tạo bản revised có version. Mỗi diagram: start/end event, pool doanh nghiệp/khách/NCC, lane role, tên task động từ, gateway điều kiện cụ thể, message flow qua pool, quy tắc ngoại lệ, data object/record chính, entry/exit state, điểm liên kết BP khác. Nếu thực hiện manual hãy biểu diễn manual/user task; service task chỉ khi đã chạy thực tế. General phải thống nhất thời điểm Confirm SO, design approval, payment, MTO/MO hold, receipt/replenishment, QC và delivery.
| BP | Ngoại lệ tối thiểu cần vẽ/đặc tả | Tối ưu đề xuất |
|---|---|---|
| 01 | Khách không phản hồi, sửa báo giá, giá sai nhóm | Pricelist, activity 3 ngày, Lost reason |
| 02 | File khách lỗi, khách yêu cầu sửa, đổi phiên bản sau duyệt | Version, Chatter/Documents, approval evidence |
| 03 | Chưa/thiếu tiền, in_payment, hủy, refund | Invoice từ SO, reconcile, hold/release có người duyệt |
| 04 | Tồn thiếu, lệch kiểm kê, hao hụt | Min/max, forecast/reservation, kiểm đếm |
| 05 | NCC báo giá khác, giao thiếu/lỗi, lệch bill | RFQ so sánh, receipt QC, 3-way match |
| 06 | Thiếu vật tư, máy hỏng, QC fail, làm lại | MTO/BoM, actual consumption, alert/rework, gate |
| 07 | Giao thiếu, sai địa chỉ, trả hàng | Delivery address/actual qty, tracking, backorder |
| 08 | Chứng từ nháp, hóa đơn sai/không đối soát, analytic thiếu | Exception filter, per-order analytic, report reconciliation |
| 09 | Bảo trì quá hạn, sửa không được, đổi máy/dời giao | Lịch recurrent, corrective, owner, downtime |

### 19.2 Chuẩn bằng chứng và thư mục đầu ra
Chỉ lưu bằng chứng thật sau mỗi checkpoint, theo phạm vi dữ liệu test. Screenshot UI thật có URL/record name và trạng thái; không dùng ảnh minh họa AI giả làm bằng chứng Odoo. Tạo thư mục công việc riêng “Odoo_Execution” (hoặc thư mục test do user chỉ định). AI quản lý:
- 00_context: manifest môi trường/phiên bản/user/company/permission, quyết định scope; baseline export và ảnh trước sửa, không chứa token/password.
- 01_master_data: bảng mapping SKU, master list import/export, schema/field dictionary, validation summary.
- 02_config: app/settings/role, stage, stock, routing, BoM, QC, carrier, analytic, maintenance; config change log.
- 03_transactions: SO/Task/MO/PO/Receipt/Bill/Invoice/Payment/Delivery/maintenance ledger; ID + URL từ tool response/UI.
- 04_evidence/BP01…BP09: ảnh theo mã REQ/BP/UAT, trước–sau, cấu hình, thao tác và báo cáo; screenshot chỉ lưu khi được phép. 
- 05_uat: checklist expected/actual, fail/blocked, bug tracker, retest, nghiệm thu; không tự “PASS” nếu bước chưa chạy.
- 06_reports: dashboard exports, field dictionary, traceability, SOP, BPMN revised nếu được yêu cầu, tài liệu hạ tầng/bảo mật, slide và video nếu user yêu cầu.
- 07_handover: changelog, trạng thái còn thiếu/blocked, hướng dẫn tiếp tục, RACI đã xác nhận, backup/restore plan và điểm còn cần người duyệt.
Ví dụ tên: BP03_UAT04_S000XX_payment_partial_before.png, BP03_UAT04_S000XX_paid_after.png; mỗi ảnh ghi ID, timestamp, action, description, caption. File riêng chứa dữ liệu thật không public; nếu platform không cho tải ảnh thì ghi link/record và yêu cầu người quản trị cung cấp đúng ảnh, không tự dựng.

### 19.3 Báo cáo theo nghiệp vụ (mỗi BP có mẫu và số liệu thật test)
| BP | Báo cáo tác nghiệp | Báo cáo quản lý | Kiểm chứng |
|---|---|---|---|
| 01 | CRM Pipeline, activities overdue, quote sent/open | Win rate, sales analysis theo kênh/nhóm khách | Lọc company, kỳ, record UAT; drill lead/SO |
| 02 | Kanban theo stage, task chờ duyệt/quá hạn, version status | Timesheet/pivot giờ thiết kế, tỷ lệ sửa và deadline | Có task/approved doc thực; nếu KPI revision chưa có field thì tính từ log |
| 03 | Customer invoices unpaid/partial/in_payment, payment list | Aged Receivable, cash collected/đơn đủ tiền, release hold | Residual/posted/reconciled, phân biệt doanh thu và tiền |
| 04 | On-hand, Forecast, Replenishment, Stock Moves | Tồn dưới Min, giá trị tồn và hao hụt theo VT | Kiểm số đầu–cuối; không cộng khác UoM |
| 05 | RFQ/PO status, receipts to process, bills to receive | Purchase Analysis theo NCC, lead time, chi phí mua | PO/receipt/bill qty; loại draft khi cần |
| 06 | MO/WO progress, material availability, QC checks | Manufacturing Analysis/cost, first-pass, rework, OEE nếu dữ liệu đủ | MO linked SO, work order time, good qty |
| 07 | Outgoing Transfers ready/backorder, delivery tracking | % giao đủ đúng hạn, phí ship, returns | Date done và promised date, qty |
| 08 | Journal items, invoice/vendor bill/reconciliation | P&L, Trial Balance, Aged AP/AR, stock valuation, analytic | Posted, scope demo, reconcile theo kỳ |
| 09 | Maintenance calendar, requests overdue, corrective | Equipment downtime, MTTR, preventive compliance | Request start/end/lịch; không bịa OEE/MTBF nếu thiếu dữ liệu |
AI tạo saved filter/pivot/dashboard native nếu quyền; nếu chỉ xuất CSV/report thủ công thì báo đúng hạn chế. Thiết kế dashboard chủ DN theo nhóm doanh thu & tiền, tồn kho, tiến độ giao, QC, thiết bị. Chỉ số phải có kỳ, đơn vị, nguồn và drill-down, tách dữ liệu legacy.

### 19.4 Đánh giá và kết luận (chỉ hoàn thiện sau khi thực nghiệm)
- Kiến thức áp dụng: master/transaction data, BOM/MRP và capacity (nếu có), procurement & stock, order-to-cash, procure-to-pay, FI/analytic, integration, BPMN, authorization và lifecycle.
- Ưu điểm: một mã đối chiếu, giảm nhập lặp, minh bạch file/tiền/vật tư, kho và kế toán đồng bộ, quản lý theo báo cáo; liên hệ minh chứng UAT.
- Nhược điểm: nhập liệu và dữ liệu định mức cần chuẩn hóa; tích hợp kênh Zalo không mặc định; Odoo Education/Studio/rights; các bước duyệt có thể thủ công; dữ liệu mô phỏng, không chứng minh hiệu quả tài chính thực.
- Yếu tố thành công: owner nghiệp vụ, dữ liệu sạch, training, change management, phân quyền, pilot, tài chính duyệt, hỗ trợ vận hành.
- Bài học: không xây module biệt lập, không sửa state bằng dữ liệu, không trùng SKU, không tự giả định paid, actual cost khác expected, automation phải dùng đúng trigger.
- Phát triển: portal/phê duyệt chứng từ, BI, barcode, AI hỗ trợ truy vấn tiến độ và cảnh báo, kiểm soát server-side, tích hợp Zalo/ship khi có quyền. ML/DL dự báo thiếu vật tư chỉ khi có lịch sử đủ lớn, đánh giá ngoài mẫu và human review.

### 19.5 Kịch bản báo cáo và demo (10 phút trình bày)
1. 0:00–1:00: doanh nghiệp, nỗi đau, scope, sơ đồ tổ chức.
2. 1:00–2:00: BPMN tổng thể và mối liên kết, sơ đồ kiến trúc cloud.
3. 2:00–3:00: data master và control: pricelist, design version, quyền, BoM.
4. 3:00–7:00: demo SO mới/case đã chuẩn bị; CRM→SO→design v01/v02→invoice payment gate→MO/QC→delivery. Ưu tiên ngoại lệ partial/đổi phiên bản, QC fail hoặc thiếu nguyên liệu; chạy thao tác thật với chứng từ mock đã chuẩn bị, không giả trình diễn.
5. 7:00–8:30: trace kho/mua/kế toán, report/drill-down, maintenance; highlight automation đã chạy.
6. 8:30–9:30: kết quả UAT thật, ưu/nhược, bảo mật/backup; mức hoàn thành.
7. 9:30–10:00: bài học, phát triển, chuyển Q&A. Chuẩn bị video ngắn và ảnh thay thế nếu mạng hỏng. Tuân thủ thời lượng 10 phút yêu cầu file PDF, thời gian demo/Q&A thêm chỉ nếu giảng viên quy định khác.

## 20. Phương pháp, hạ tầng, bảo mật và dự phòng (bổ sung bắt buộc)
### 20.1 So sánh phương án hạ tầng
| Mô hình | Ưu điểm | Nhược điểm/rủi ro | Đề xuất |
|---|---|---|---|
| Cloud SaaS (Odoo Education hiện tại) | Truy cập trực tuyến, không cần quản PostgreSQL/server, nhóm dùng chung, triển khai nhanh; hợp demo | Phụ thuộc internet/platform; quyền backup/custom addon/Studio/API tùy edition/quyền; không mặc định SaaS cho tùy chỉnh server | Chọn cho đồ án; kiểm quyền trước, dữ liệu mock, backup theo chức năng có sẵn |
| On-premise/BeSpoke | Kiểm soát dữ liệu, hạ tầng, phát triển addon và phục hồi | Cần cấu hình máy chủ, OS, PostgreSQL, reverse proxy/TLS, backup/cập nhật, giám sát, kỹ năng vận hành và chi phí | Phương án mở rộng khi doanh nghiệp cần tự quản |
| Hybrid | Kết hợp cloud ERP và hệ thống nội bộ in/file; tận dụng hệ thống sẵn có | Tích hợp đồng bộ, quyền chia sẻ file, tính sẵn sàng mạng và quản lý hai hệ thống phức tạp | Chỉ khi DN có yêu cầu, không bắt buộc đồ án |

Kiến trúc logic: trình duyệt thiết bị sales/design/kho/xưởng/kế toán/quản lý → HTTPS → Odoo SaaS (Apps, group permissions, automation, database/filestore do platform quản lý) → báo cáo/portal giới hạn. Zalo/ship/e-invoice là hệ thống ngoài, chưa tích hợp nếu chưa có connector đã xác minh. Không công bố dữ liệu thật trên bản demo. Hạ tầng người dùng: máy tính có trình duyệt cập nhật, kết nối internet ổn định; xưởng có thiết bị truy cập, mạng dự phòng nếu phù hợp; thiết bị in không cần kết nối điều khiển trực tiếp. Với triển khai production đánh giá tải 15–30 đơn/ngày, dung lượng file thiết kế, mạng xưởng, chi phí license và retention trước chọn sizing; không cam kết SLA/hạ tầng Odoo không kiểm chứng.

### 20.2 Phương pháp triển khai
Chọn **Scrum/iterative có các cổng nghiệm thu kiểu Waterfall**: requirements/scope baseline trước, sau đó từng sprint cấu hình và demo, phản hồi rồi hoàn thiện. Waterfall thuần thích hợp với yêu cầu ổn định nhưng rủi ro phát hiện liên kết muộn; iterative phù hợp dữ liệu khảo sát còn điều chỉnh. Sprint 1 G0–G2 (master/security); sprint 2 G3–G4 (order-to-cash, procurement); sprint 3 G5–G7 (manufacturing/QC/delivery/finance/maintenance); sprint 4 G8–G9 (test/handover). Nhóm trưởng product owner/acceptance đại diện, thành viên làm theo RACI, AI là công cụ thực thi, không thay thế trách nhiệm học tập. Mỗi sprint: backlog, mục tiêu, preflight, triển khai, regression, review, xác nhận và retro. 
**Phân công và tỷ lệ:** RACI mục 13 là đề xuất. AI tạo bảng tổng hợp từ commit/config log/evidence (trọng số công việc do nhóm xác nhận), 5 dòng thành viên; % = điểm công việc được chấp nhận của cá nhân / tổng điểm được chấp nhận ×100, làm tròn có điều chỉnh tổng 100. Không tự bịa giờ/công lao, không ghi AI là sinh viên.

### 20.3 Ma trận authorization và an toàn dữ liệu
R=đọc; C=tạo; U=cập nhật trong phạm vi; A=action duyệt nghiệp vụ; –=không cấp. Actual group/record rules tùy phiên bản; kiểm qua role thật hoặc staging, không tự cấp admin. Bảng là quyền mục tiêu nguyên tắc, không khẳng định Odoo native granular đủ từng ô.
| Role | CRM/SO | Task/Document | Invoice/Payment | Stock/Purchase | MO/QC | Maintenance | Report/Settings |
|---|---|---|---|---|---|---|---|
| Sales/CSKH | RCU; Confirm SO được giao | R tiến độ, U giao tiếp; không duyệt thay khách | R trạng thái thanh toán, không post/pay | R availability/delivery cần thiết | R tiến độ | – | R sales |
| Designer | R spec khách được giao | RCU file/task; ghi approval evidence, không payment | – | R thông tin material nếu cần | R approved version | – | R own task |
| Kế toán | R SO/invoice source | R approval/release info | RCU+A post/pay/reconcile theo role | R PO/Receipt, A bill | R cost | R chi phí có chứng từ | R báo cáo finance |
| Kho/mua | R SO delivery | R spec cần thiết | – hoặc R trạng thái phù hợp | RCU+A nhận/giao/PO theo quyền duyệt | R component | – | R stock/purchase |
| Tổ in/Quản đốc | R order approved | R approved file, U progress/timesheet | R confirmed status, không đổi | R material | RCU+A start/QC/finish chỉ nếu gate | RCU request | R production |
| Kỹ thuật | –/R job ref | R liên quan máy | – | – | R downtime | RCU+A repair theo role | R maintenance |
| Chủ DN/PM | R tất cả scope, A phê duyệt phù hợp | R/A | R report; không tự sửa chứng từ của kế toán | R/A PO vượt ngưỡng | R release/QC | R | R dashboard |
| Admin kỹ thuật | Configuration khi được giao, không dùng thường xuyên để bypass nghiệp vụ | Configuration | Không post/payment thay kế toán mặc định | Configuration | Configuration | Configuration | Settings & Groups |
| Portal khách | R quotation/order của mình | R file được chia sẻ riêng; phản hồi/duyệt theo cơ chế thật | R invoice của mình nếu portal bật | – | – | – | – |

Chính sách mật khẩu **đề xuất**: tối thiểu 14 ký tự, ưu tiên passphrase dài hoặc mật khẩu ngẫu nhiên duy nhất, MFA/2FA khi hỗ trợ, không chia sẻ tài khoản, không lưu mật khẩu trong report/code, thu hồi quyền khi rời nhóm; thay khi nghi bị lộ, không cam kết Odoo cưỡng chế độ phức tạp nếu chưa test. Kiểm account policy và MFA actual bằng admin UI; không thay password user khác nếu chưa được phép. Dữ liệu test không có số tài khoản/MST thật; hạn chế public sharing, chia sẻ link theo khách; kiểm company scope.
**Audit Trail:** mặc định kiểm create_uid/create_date/write_uid/write_date trên record (nếu có quyền đọc) và Chatter tracking của trường đã bật; ghi before/after/action/actor/timestamp/test IDs trong changelog AI. Test tối thiểu một sửa đơn draft, stage task, payment post/reconcile và attendance authorization bằng chức năng hợp lệ. Không khẳng định có nhật ký đầy đủ mọi field hay log bất biến; nếu cần addon audit hoặc nền tảng hỗ trợ, đánh giá riêng và nêu hạn chế. 
**Negative test:** user sales không thực hiện payment; designer không sửa journal; kho không sửa file duyệt/margin; portal A không mở file B; cross-company không tạo record tại ID 2. Nếu chỉ có admin account, ghi BLOCKED (không thử bằng admin rồi kết luận role khác an toàn); đề nghị người có role đăng nhập tạo chứng cứ. Không tự lấy mật khẩu/keys qua UI.

### 20.4 Backup/DR và business continuity
- Trước từng batch P0: export file danh mục, chứng từ liên quan, ảnh settings và manifest IDs; nếu platform có duplicate/backup và quyền, ưu tiên snapshot test. Phân lớp export ≠ full backup database/filestore; không xem export CSV là phục hồi toàn vẹn.
- Đề xuất production: backup database + attachment/filestore theo chính sách nhà cung cấp/hạ tầng có xác minh; bản sao mã hóa, quyền truy cập giới hạn, retention đề xuất 30 ngày và kiểm khôi phục định kỳ; RPO mục tiêu ≤24h, RTO mục tiêu ≤4h cần DN/nhà cung cấp xác nhận, không phải SLA đã có. Với dữ liệu demo: snapshot/export trước và sau sprint; ảnh/video/tài liệu offline khi mất mạng; không tạo invoice offline rồi nhập trùng.
- Hệ thống dự phòng: thiết bị/mạng thay thế, quy trình ghi tạm yêu cầu giấy/Excel có ID duy nhất khi hệ thống gián đoạn; sau phục hồi nhập có đối chiếu, tránh trùng. Test restore chỉ trong môi trường riêng được cấp quyền; không overwrite DB đang hoạt động để thử.
- Chứng minh: backup log gồm thời điểm, scope, người thực hiện, checksum nếu xuất được, nơi lưu hợp lệ, expiry, test restore result. Nếu không có quyền snapshot/restore, nêu BLOCKED và kiến nghị admin, không tạo bằng chứng giả.

## 21. RUNBOOK THỰC THI CHO AI — đây là phần phải đọc trước khi thao tác Odoo
### 21.1 Mục tiêu của AI executor
AI đóng vai triển khai viên ERP: tự tìm model/menu, chuẩn bị dữ liệu, thực hiện cấu hình/transaction được phép, đọc lại và test, thu minh chứng, lưu checkpoint. Người dùng không cần tự nhập từng bản ghi nếu công cụ hỗ trợ; chỉ cần phê duyệt phạm vi, quyết định nghiệp vụ, quyền truy cập, xác nhận bắt buộc của công cụ hoặc bước không thể tự động hóa. Đây không phải cam kết thực hiện 100% vô điều kiện: Odoo Education, MCP và tài khoản hiện tại có thể hạn chế module/permission/browser action. Nếu bị chặn, AI mô tả đúng blocker, cách làm UI/đầu vào còn thiếu và không gọi thành công.

### 21.2 Cổng khởi động và quyền thực thi
- Khi user yêu cầu “thực hiện plan”, mở đúng file **phiên bản mới nhất**, đọc source PDF/HUB/mapping, lưu manifest scope. Khởi động chỉ đọc ban đầu; xác minh người dùng, active DB, company, timezone, version/Apps, quyền thực và môi trường. Gọi công cụ initial context bắt buộc của connector đúng một lần theo quy định phiên làm việc, không lặp trong cùng conversation. 
- Xác nhận gói quyết định một lần trước khi ghi: **MRP đầy đủ (đề xuất) / Project-only; company ID1 và clone/test/namespace; demo 100% trước in; mock data/catalog giá/thuế; quyền sửa/tắt rule active và xử lý legacy; giới hạn email/payment/backup.** Nếu thiếu quyết định thì dừng đúng cổng và hỏi gộp, không hỏi lặt vặt sau mỗi record khi đã đủ scope. Quyết định đã xác nhận ghi vào manifest.
- Trình bày batch trước mutation: model, record(s), current→proposed, công ty, số lượng, quan hệ, rủi ro, cách rollback, UAT. Tuân thủ yêu cầu confirmation của connector cho create/update, không dùng cách khác để né xác nhận bắt buộc. Một sự đồng ý về scope không tự động thay thế xác nhận của tool/phê duyệt rủi ro cụ thể.
- **Không tự xóa, reset DB, sửa/hủy chứng từ cũ posted/done, hoàn tiền thật, gửi email thật ra ngoài, đổi quyền admin, kết nối provider/API hãng, cài module không rõ nguồn, thay COA/tax đang dùng, hoặc bật automation destructive.** Bắt buộc user/owner xác nhận riêng khi cần; ưu tiên dữ liệu mock mới.
- Không yêu cầu mật khẩu/API key trong chat; dùng connector đã cấp hoặc giao diện có login hợp lệ, thao tác manual takeover nếu sign-in/secret cần người dùng. Khi thiếu quyền, ghi BLOCKED và tiếp tục phần độc lập an toàn nếu có. Không thử bypass security.
- **Không thực hiện ngay trong lúc lập kế hoạch**. Người dùng cần yêu cầu thực thi; trạng thái ban đầu NOT_STARTED cho mọi batch.

### 21.3 Chọn công cụ và cách thao tác
| Việc | Ưu tiên thực hiện bằng | Điều kiện/kiểm chứng |
|---|---|---|
| Xác minh context | Odoo MCP initial context | Company/active user/timezone; scope chỉ ID1 + shared records đúng |
| Khám phá model | get_models; get_fields | Chỉ dùng model/field returned, đúng type/relation/readonly; không invent |
| Đọc, đối chiếu, count | search với domain rõ + explicit fields, phân trang; read_group | Tá tạo record mapping từ ID thật; limit, filter company, active/archived, compare pre/post |
| Master data đơn giản | MCP create_records/update_records khi schema writable, quan hệ verified, cần confirmation; UI import nếu hợp | Trước create search đúng key; update domain hẹp theo ID/company; đọc lại sau confirmation |
| Cài Apps / Settings toggles / wizard / import / file upload | Browser UI của đúng Odoo nếu quyền; dùng giao diện Settings/Apps, menu thật | Không trực tiếp set transient/system state bằng MCP; inspect UI trước click; kiểm kết quả thật |
| Confirm quotation/PO/MO, Post Invoice, Register Payment, Reconcile, Validate Receipt/Delivery, Backorder/Return/Mark Done, QC | Browser UI/nút nghiệp vụ chuẩn | Không sửa trực tiếp state, qty_delivered, payment_state, residual, stock.quant.quantity, computed/move states bằng MCP |
| Studio / Automation / custom fields | UI Studio/Settings được phép, kiểm docs/edition và quyền | Native trước; xác minh field thật và trigger; rule bật có scope, idempotent; không nhúng code nguy hiểm |
| Reports & screenshots | UI report/pivot/export; screenshot thật | Lọc company + date + namespace, che thông tin nhạy cảm; ảnh thật, link record thật |
| Upload/output files | Workspace/Library riêng, không nhúng secret | Log thực thi và file manifest, link chính xác; không thay file gốc ngoài scope |

**Lưu ý giới hạn connector:** khả năng đọc/tạo/cập nhật record không đồng nghĩa hỗ trợ mọi event/method, install/app, upload file, backup, action hay custom Python. Browser là fallback khi MCP không có action phù hợp. AI phải kiểm capabilities thực ở phiên làm việc, không copy tool names/IDs cứng. Nếu cả hai đều không có quyền/capability, BLOCKED + next-step cụ thể.

### 21.4 Quy trình idempotent cho từng batch
1. READ: lấy schema → search key chính xác active/archived + company (kiểm shared) → build mapping → so sánh giá trị hiện tại, quan hệ và expected.
2. PLAN: phân loại SKIP (đã đúng), CREATE, UPDATE, BLOCKED, REVIEW_DUP (trùng/ambiguous); kiểm dependency; ghi before state/IDs.
3. APPROVE: gom batch hợp lý, trình preview, xin phép theo gate/tool; ghi approval. Không cập nhật hàng loạt với domain rỗng; không trộn company.
4. APPLY: chạy thử 1–3 record tạo/sửa; đọc lại đối chiếu. Nếu pass, tiếp tục chunk nhỏ đủ hiểu (khuyến nghị 5–10 record theo tool limits); record relation do AI lookup, không dùng tên ambiguously.
5. VERIFY: search/get fields lại; check counts, unique key, relations, expected value và hậu quả nghiệp vụ; chạy testcase/nút UI; lưu record link và ảnh.
6. CHECKPOINT: cập nhật ledger, UAT, config log. Nếu bị timeout/uncertain, đọc lại trạng thái và mapping trước khi retry; không re-submit nếu chưa xác định kết quả. Nếu lỗi, dừng batch có liên quan, rollback thủ tục chuẩn sau phê duyệt, sửa logic, retest.
7. RESUME: đọc checkpoint mới nhất + current state, tiếp tục ID đầu tiên chưa VERIFIED; không chạy lại step đã tạo hoặc post. Không đánh dấu DONE từ lời nói/tool response thành công chung; kiểm kết quả nghiệp vụ.

### 21.5 State machine và đầu ra đọc được bằng máy
Mỗi task/batch chỉ có một trạng thái: NOT_STARTED → DISCOVERED → PLANNED → AWAITING_APPROVAL → EXECUTING → VERIFYING → VERIFIED; hoặc BLOCKED/FAILED/ROLLED_BACK/SKIPPED_ALREADY_CORRECT. Với các bước nghiệp vụ chưa thể làm, ghi PARTIAL cùng việc đã/sẽ chưa làm; không tự biến thành VERIFIED.
AI lưu JSONL/CSV/Markdown ledger trong thư mục tiến độ, các cột bắt buộc:
run_id, batch_id, BP, requirement_id, company_id, model, logical_key, record_id, record_url, before_summary, intended_change, actual_after, status, approval_ref, evidence_path, test_id, timestamp_local, error_or_blocker, retry_count, next_step.
Không lưu credential, API key, raw customer private details hay secret. Lưu manifest batch các record thao tác và bảng mapping canonical_key→ID. Nếu ID bị thay đổi, refresh chỉ qua query. Với screenshot, record_url do tool/UI trả, không đặt ID đoán. 
**Hiển thị tiến độ người dùng:** sau mỗi milestone ghi số verified/blocked/total, những mục cần quyết định, bước tiếp; khi xong xuất acceptance report theo REQ01–19, UAT01–15 (Pass/Fail/Blocked/Not Run), ảnh thật và các module đã config. Nếu plan dài chia nhiều phiên; trạng thái trên file là nguồn tiếp tục, không dựa trí nhớ chat.

### 21.6 Hàng đợi tác vụ AI — dependency và nghiệm thu (chạy đúng thứ tự)
| Batch | Dependency | AI thao tác cụ thể | Kết quả bắt buộc để tiếp tục |
|---|---|---|---|
| AI-00 | User giao thực hiện | Đọc plan v2/PDF/HUB; xác minh DB, user, company, version, Apps/Studio/quyền; rà lại legacy và lấy schema | Manifest, current-state report, scope được chốt, không mutation |
| AI-01 | 00 + approval | Export baseline theo model/ảnh; kiểm clone/backup; xác minh rule 7 cái live (không giả còn đúng 7); trình ảnh/ảnh hưởng, disable rule gây rủi ro nếu user duyệt | Backup/export log; không email/cancel ngoài ý muốn; mapping legacy |
| AI-02 | 01 | Company info được phép, localization/journal/tax settings kiểm; users/employees/dept/job/role; cấu hình Org | Company đúng; org chart; test role hoặc blocker; không sửa lịch sử |
| AI-03 | 02 | UoM, product cats, asset/partner tags; kiểm trùng archived; partner/pricelist và supplier list; validate | Canonical keys, giá và contact đúng, vendor mapping |
| AI-04 | 03 | CRM team/stages/source/lost, Sales config/template; 10 khách mẫu/3 bảng giá nếu được duyệt, test price 9/10 | CRM pipeline; quote test đúng price và lead→SO (chưa post trong baseline) |
| AI-05 | 03 | 17 NVL, 7 FG, dịch vụ và routes, cost, tax mock; kiểm product/template variant; không trùng SKU | Data dictionary + export; FG ordered qty; đúng goods/services |
| AI-06 | 04,05 | Project chung, 6 stage liên kết, task generation, Documents/tag/version, employee/time; thử SO test sinh đúng task | BP02 proof; native link; không có task trùng; approval workflow |
| AI-07 | 02,05 | Warehouse/location routes, initial count bằng UI, vendor prices đủ, manual Min/Max, purchase RFQ and approval policy | UoM/MinMax kiểm; tồn baseline và forecast; không chạm quant legacy |
| AI-08 | 05,07 | MRP path: 3 WC, 7 BoM/operations, QC points/tối ưu duplicates; MTO test link; Project-only path: task stage/consumption policy | MO link đúng nếu MRP; actual BoM cost; QC setup. Không bật MTO cho legacy |
| AI-09 | 06,08 | Invoice policy, accounting payment/approval, field/automation gate; test draft invoice/link và unpaid hold; check quyền button | Native/human gate có bằng chứng, hard gate chỉ pass khi chặn đủ đường thao tác; ghi limitation |
| AI-10 | 07,08 | Carrier/pickup, delivery workflow, maintenance team/equipment/preventive/corrective; analytic plans/distribution và report configs | Phân hệ BP07–09 setup; lịch overdue được review; không gửi provider thật |
| AI-11 | 04,06,07,09,10 | Tạo automation mới từng rule/test record, guard company/tag/idempotency/time; test action; không tự hủy/post | Rule receipts/screenshots; pass one-time; no real email; chỉ activate scope mock |
| AI-12 | 09–11 | Chạy UAT01 happy path từng hành động UI, đọc lại SO, task, invoice/paid, MO/WO/QC, delivery; PO/bill nếu thiếu | Trace ledger 1 SO xuyên suốt, số tiền/qty/ID chính xác, đầy đủ cấu hình/thao tác/kết quả |
| AI-13 | 12 | Chạy UAT02–11, UAT14; bao gồm REFUND/Credit Note/Return chỉ mock có xác nhận, fail→alert/retest; lập bug log | Từng case expected/actual, tình huống ngoại lệ thật, no double consumption/automation |
| AI-14 | 12,13 | UAT12,13,15; tạo saved filters/pivot/dashboard; đối soát accounting, stock, job margin; test role và cross-company; backup/checkpoint | Báo cáo người dùng/quản lý từng BP; số liệu drill-down; negative tests |
| AI-15 | 14 | Đối chiếu REQ01–19, BPMN/AS-IS/TO-BE, field dictionary actual, screenshots, security/backup/hạ tầng; cập nhật RACI chưa có %; chuẩn bị demo/QA theo yêu cầu | Acceptance report có Complete/Blocked, mapping evidence, handover, video/slide nếu được yêu cầu riêng |
Không lệ thuộc tuyệt đối nếu batch độc lập: AI có thể chạy phần read-only song song logic, nhưng không chạy mutation đồng thời gây cập nhật trùng; một batch có blocker thì làm phần non-dependent. Mỗi lần resume phải refresh live state. P0 fail => không chạy UAT production-like liên quan trước khi sửa. 

### 21.7 Checkpoint mẫu thao tác hoàn chỉnh: AI-04 / tạo và áp bảng giá
- Preflight đọc res.partner, product.pricelist, product.pricelist.item schemas; search Khách lẻ/Đại lý/Doanh nghiệp theo company 1 + hợp lệ shared; compare rule live, kiểm trùng, không tạo lại 3 bảng giá nếu đã đúng.
- Lập preview only changes: gán pricelist cho contact mock chưa đúng; exclude phí ship khỏi discount theo category/rule đã được xác minh. Kiểm giá tại UI bằng quote draft cho 1 khách lẻ, 1 đại lý, DN quantity 9 và 10; không post invoice.
- Nếu user duyệt, cập nhật đúng bản ghi scoped qua connector hoặc UI; đọc lại contact/pricelist/rule. Tạo quotation *từ CRM* qua UI và kiểm opportunity/order relation, line price, total, trạng thái draft/sent (email test only).
- Lưu action log + ảnh pipeline, pricelist, quote trước/sau; verify no duplicate pricelist and shared rule side effect. Nếu tool trả timeout, search record và rule trước retry.
- Nếu rule không thể phân loại sản phẩm/ship do quyền, ghi blocked/alternative manual; không sửa discount toàn cục ngoài phạm vi để “đạt demo”.

### 21.8 Điều kiện dừng/khắc phục và kỹ năng AI
| Sự cố | Hành động AI |
|---|---|
| Không đúng URL/company hoặc permission | Stop mutation; hỏi admin/user, refresh context, không thử DB khác |
| Model/field không tồn tại | Kiểm app/version và get_models/get_fields; UI fallback; ghi kỹ thuật sai lệch, không đoán |
| Record trùng | REVIEW_DUP, đề xuất mapping; không archive/sửa legacy có movement khi chưa được duyệt |
| Approval bị từ chối | Stop chính batch; lưu NOT_APPROVED, không dùng UI/CLI né xác nhận |
| Tool trả không rõ ghi thành công | Search logical key + record state, verify side-effect trước retry |
| Gate không chặn cứng | Không mô tả “đã khóa”; checklist supervisor + log limitation; Q&A nêu giới hạn |
| Hóa đơn/kho sai | Dừng liên quan, đối chiếu, chỉ dùng chuẩn credit note/return/reversal sau duyệt |
| Không vào được UI hoặc login cần người dùng | Yêu cầu người dùng thao tác đăng nhập/xác minh qua an toàn; tiếp tục khi đủ quyền |
| Email outbound/real transaction | Không gửi/không charge; test recipient hoặc hoạt động nội bộ; báo blocker nếu không thể cô lập |
| Muốn chỉnh file thật ở ngoài workspace/backup | Chỉ trong phạm vi user cho phép, lưu mới và không overwrite có chủ đích khác; không công bố nội bộ |
| Thiếu time/permission | Ghi P0/P1/P2, blocker, Owner, next action; báo percent verified thực, không tự ghi đủ |

## 22. Prompt bàn giao dành cho AI thực hiện
Có thể sử dụng nguyên văn khi bắt đầu một phiên triển khai mới và đính kèm chính plan này:

> Bạn là AI triển khai Odoo ERP cho DNTN In Thủy Nguyên, nhóm 2 IS336. Mục tiêu: thực hiện toàn bộ backlog BP01–BP09 của plan v2 (bao gồm yêu cầu giảng viên REQ01–19). Bắt đầu ở AI-00, đọc phần I và II; dùng Odoo MCP cho khám phá/read/schema/master data được phép và giao diện Odoo cho Settings, action nghiệp vụ, wizard, report, screenshot. Kiểm tra context đúng database https://edu-uit-is336r11-2.odoo.com và company đã xác nhận. Không giả định dữ liệu hiện trạng còn giống snapshot; đọc live và mapping active/archived, không tự xóa legacy. Chốt một lần phạm vi MRP/Project-only, môi trường test, 100% thanh toán trước in, bộ mock và các quyền; xin xác nhận những mutation theo yêu cầu công cụ và action có rủi ro. Với mỗi batch AI-00…AI-15, thực hiện READ→PLAN→APPROVE→APPLY→VERIFY→CHECKPOINT, tạo/cập nhật có điều kiện và idempotent, lưu manifest/record IDs/log/schema/evidence. Làm từng batch nhỏ, kiểm trực tiếp sau hành động. Dùng business actions chuẩn, tuyệt đối không sửa state/computed/post/quant thay action; không gửi mail/thu tiền thật. Nếu MCP hoặc UI thiếu quyền, đánh dấu BLOCKED và báo rõ bước cần người hỗ trợ; tiếp tục các bước độc lập an toàn. Chạy giao dịch mock xuyên suốt và toàn bộ UAT; không tự đánh dấu pass nếu chưa thực hiện. Sau mỗi milestone, thông báo đã xác minh, còn thiếu, lỗi, hướng tiếp. Sau cùng xuất checklist đối chiếu giảng viên, bảng dữ liệu master/transaction technical fields thực tế, cấu hình đã làm, báo cáo mỗi BP, ảnh chụp thật, UAT và giới hạn. Tài liệu mock không được giả như dữ liệu thực. Không tạo slide/báo cáo in nếu chưa được yêu cầu làm artifact, nhưng chuẩn bị đầy đủ bằng chứng để hoàn thiện chúng.

### Lệnh tiếp tục từng phiên (sau khi có checkpoint thật)
> Tiếp tục thực hiện kế hoạch Odoo v2 từ checkpoint cuối cùng. Đọc ledger, xác minh lại live state và công ty, không chạy lại các batch VERIFIED. Bắt đầu batch chưa xác minh sớm nhất có dependency đầy đủ. Giữ nguyên các quyết định đã phê duyệt; chỉ hỏi lại khi quyết định mới hoặc rủi ro mới. Xử lý đến khi có blocker cần tôi hoặc hoàn tất milestone; cập nhật ledger, ảnh và kết quả.

## 23. Definition of Done cuối cùng — checklist nghiệm thu theo giảng viên
- [ ] Dashboard REQ01–19 có row trạng thái/bằng chứng thực và limitation. OPT01–03 ghi triển khai/phát triển tương lai, không ép đủ các công nghệ.
- [ ] 9 BP có scope/AS-IS/TO-BE, actor, BP exception, optimization, data dictionary theo model, report người dùng/quản lý, integration/link, screenshot config và thao tác thật.
- [ ] Bộ master data chuẩn hóa, không trùng SKU/pricelist/partner giả lập; role và company đã test; % đóng góp được nhóm chốt tổng 100.
- [ ] UAT01–15 có actual outcome; P0 pass ở phạm vi đã chốt, không ghi pass khóa cứng khi chỉ manual; các hạn chế nếu có được phân loại và giải thích.
- [ ] Từ CRM truy ra cùng Sales Order, task và version approved, invoice & payment hợp lệ, vật tư/MO/QC, delivery và report đối soát; với Project-only ghi chính xác thay đổi chứng từ.
- [ ] Test thiếu NVL→RFQ/PO/Receipt/Bill, QC Fail/rework, partial payment/hold, hủy/credit note phù hợp, delivery/backorder/return, maintenance; không trừ tồn đôi/thu phí hai lần.
- [ ] Có export/baseline/backup log, changelog AI, test audit/quyền/principle of least privilege; kế hoạch DR và hạn chế SaaS có nêu.
- [ ] Báo cáo dùng template Khoa, chương đủ theo PDF, không lẫn tài liệu cũ ở một BP; tổng hợp ưu/nhược/học được/yếu tố thành công/bài học/hướng phát triển gắn kết quả thật.
- [ ] Kịch bản trình bày 10 phút, demo có điểm nổi bật, Q&A và minh chứng dự phòng.
- [ ] Owner/nhóm kiểm tra sign-off; AI báo rõ item NOT_RUN/BLOCKED/FAILED, kế hoạch bước sau; không tuyên bố “hoàn tất mọi thứ” nếu chưa đạt.

**Lịch sử v2.0:** bổ sung yêu cầu giảng viên và runbook AI. Đã được giao thực hiện ở v3.0, xem mục 24.


---

## 24. Quyết định triển khai v3.0 — Clean & Rebuild trên hệ thống hiện tại

**Người dùng giao thực hiện:** triển khai đầy đủ từ đầu đến cuối BP01–BP09 trên Odoo hiện hữu; làm sạch dữ liệu trước; **giữ nguyên mã chứng từ mặc định của Odoo**. Không tạo prefix riêng, không chỉnh ir.sequence, không reset number_next, không đổi/reuse số chứng từ cũ và không cố lấp khoảng trống. Mã SKU nội bộ đề xuất (VT/TP/DV) là mã danh mục sản phẩm, không phải mã chứng từ. Số chứng từ được Odoo sinh tự động trong mọi transaction. Tên nhóm dữ liệu thử, tag demo, mô tả hoặc reference nội bộ dùng để tách các record demo, không thay sequence.

**Scope:** Công ty ID1 trong database https://edu-uit-is336r11-2.odoo.com. Giữ My Company ID2 không đổi. Ưu tiên bản đầy đủ Manufacturing + Quality; thanh toán 100% trước in theo khảo sát. Giá/định mức/thuế trong plan là mock, không phải số liệu thuế thực tế. Không giao dịch tiền thật, không gửi thư thật. Các quyết định tài chính, thuế, quyền, và xử lý chứng từ posted/done cần người có trách nhiệm kiểm tra và xác nhận riêng nếu thực hiện.

### 24.1 Thứ tự làm sạch bắt buộc trước tạo mới
1. Rà live và lưu export/read-only snapshot theo model (bản chụp dữ liệu không tương đương backup full DB/filestore); xác minh backup/duplicate nếu quyền platform cho phép. 
2. Cô lập automation thử nghiệm có trigger sai; lưu before/after và khả năng bật lại; không xóa rule.
3. Rà Min/Max cũ đồng loạt, vendor thiếu, sản phẩm archived, tránh scheduler tạo RFQ không mong muốn. Nếu cần chỉnh, đưa rule liên quan về Manual sau duyệt và kiểm lại; không xóa cơ học.
4. Phân loại giữ / archive / sửa / review / hủy hoặc xóa draft đúng điều kiện. Với record dùng chung company=False, xác minh liên kết cả 2 công ty trước khi archive; không tác động company 2.
5. Không xoá các posted invoices, paid/reconciled, done transfer/MO hay bản ghi có quan hệ cần giữ. Rà S00024/S00025/S00022 theo ledger; không hủy/credit note để làm đẹp số liệu khi chưa được kế toán phê duyệt. Dữ liệu legacy không thể xóa an toàn được phân biệt trong bộ lọc và các báo cáo demo.
6. Kiểm tra lại master, các bản ghi draft đủ điều kiện, các rule và tồn; xác nhận không phát sinh side effect. Sau đó mới chuẩn hóa UoM/categories, khách/NCC, giá, Project/CRM, kho/Purchase/MRP/QC, kế toán/bảo trì và UAT.
7. Chụp ảnh/record links các chứng từ thực theo sequence gốc; ghi ID thật trong ledger, không cố tạo tên S00027 trở lại.

### 24.2 Clean & Rebuild có chọn lọc
- Giữ 5 users, company, journals/localization đúng, contacts hợp lệ, 3 pricelists nếu đúng, 4 thiết bị, warehouse/location đúng. Không đổi company currency/COA/định giá lịch sử.
- Rà draft/cancel/SO/MO/PO và quan hệ invoice, picking, task; ưu tiên archive khi hỗ trợ hoặc giữ legacy. Chỉ xóa draft thực sự độc lập sau approval cụ thể và export; trạng thái done/posted chỉ xử lý chuẩn bằng action đúng nghiệp vụ, không sửa state trực tiếp.
- Giữ sản phẩm có movement lịch sử; archive duplicate chỉ nếu xác định không còn sử dụng và không ảnh hưởng company khác. SKU mới/chuyển đổi tránh trùng, dùng danh mục mới nhất ở mục 7. Mã nội bộ SKU vẫn được sử dụng để mapping.
- Dữ liệu demo sẽ được lọc theo tag/project/product set/chứng từ liên kết và thời điểm triển khai, không dựa vào mã sequence mới. Dữ liệu kế toán legacy vẫn còn trên báo cáo tổng nếu giữ lịch sử; báo cáo demo dùng filter/analytic scope phù hợp, ghi rõ không gọi toàn bộ ledger là clean.
- Demo prepared states, 1 đơn happy path, ngoại lệ thiếu nguyên vật liệu/partial/QC fail; 15–20 phút demo nếu thời gian GV cho phép, trình bày 10 phút theo hướng dẫn. Không bịa bằng chứng.
- **Trạng thái:** AI-00/AI-01 đang bắt đầu rà soát; tiến độ thực tế, phê duyệt và blocker ghi tại thư mục Odoo_Execution. Chỉ chuyển batch khi verified phù hợp.

### 24.3 Bổ sung từ phiên thực thi: phiên bản live và dữ liệu gần đây
- Đã xác minh trong Settings > About: **Odoo 20.0+e Enterprise Edition**, không phải 19.0 như giả định ban đầu. Mọi bước kỹ thuật ở các phần trên phải kiểm tra lại bằng giao diện/schema Odoo 20 hiện hữu; tài liệu Odoo 19 chỉ còn là tham khảo khái niệm. Không áp dụng menu/action/field không được xác minh.
- Bộ giao dịch demo dùng ngày gần đây theo giờ Việt Nam (18/12/2026 khi bắt đầu, hoặc ngày thực thi mới nhất nếu tiếp tục ở ngày khác): ngày hiện tại cho quote, invoice, payment giả lập, MO, QC, receipt, delivery; các deadline dự kiến sau đó theo lead time. Báo cáo lọc kỳ tuần/tháng hiện hành và dataset demo. Không backdate chứng từ posted/done để làm đẹp, không thay đổi clock hệ thống. Để test overdue dùng dữ liệu mock có mốc thời gian hợp lý hoặc rule thử có scope; không sửa ngày công nợ thật.
- AI-01: đã được người dùng xác nhận tạm dừng 7 rule, lưu cấu hình baseline, thao tác Archive thông qua UI; đọc MCP lại xác nhận 7/7 active=false. Không xóa rule hoặc chứng từ, không sửa sequence. Những rule cũ chỉ bật lại nếu được rà kỹ và user duyệt.
