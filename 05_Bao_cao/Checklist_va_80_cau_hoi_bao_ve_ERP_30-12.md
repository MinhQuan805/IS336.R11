# Rà soát đồ án ERP và bộ câu hỏi bảo vệ — In Thủy Nguyên

**IS336.R11 · Nhóm 2 · Ngày rà soát: 22/12/2026 · Báo cáo: 30/12/2026**

Tài liệu luyện bảo vệ dựa trên yêu cầu giảng viên, báo cáo tổng hợp, kế hoạch triển khai, nhật ký và truy vấn chỉ đọc Odoo ngày 22/12. Các chứng từ, giá, thuế, mô hình nhân sự và định mức minh họa là dữ liệu học tập, không phải số liệu kinh doanh thật. Câu hỏi là dự đoán, không phải đề của giảng viên.

## 1. Tình hình hiện tại

**Đủ nền tảng để demo:** S00033 đã chạy end-to-end; không cần làm lại từ đầu. Tuy nhiên, chưa đủ căn cứ khẳng định toàn hệ thống được nghiệm thu.

| Hạng mục | Kết quả kiểm tra Odoo ngày 22/12 | Việc lưu ý |
|---|---|---|
| Sales | 17 S00033–49: 10 báo giá nháp, 7 SO xác nhận | Không gọi tổng báo giá + SO là doanh thu |
| Đơn chủ lực | S00033, Đại lý Minh Tâm, 290.125 đ, invoiced | Mở smart button để chỉ quan hệ thật |
| Thiết kế | Task 35, Đã duyệt, Done, 0,5 giờ | Hồ sơ V01/V02 còn cần kiểm tra đính kèm trực tiếp; truy vấn Documents theo tên S00033 không thấy |
| Tiền | INV/2026/00011 posted, Paid, số dư 0 | Mô phỏng; kiểm chứng lịch sử duyệt/thu trước khi in |
| Sản xuất | WH/MO/00007 Done, 5 hộp; tổng 8 MO mới: 2 Done, 4 chờ có reservation assigned, 2 thiếu vật tư | S00034 và S00045 đang thiếu vật tư |
| QC và giao | QC00005/06/07 Pass; WH/OUT/00011 Done | Chọn một case QC Fail/alert làm đối chứng |
| Mua | P00006 PO 1.661.000 đ, WH/IN/00003 Done, bill nháp 1.661.000 đ; P00005 PO 572.000 đ, WH/IN/00004 assigned, QC00028 Fail, QA00004 New | Không coi bill nháp là công nợ đã ghi sổ; chưa hoàn tất xử lý giấy lỗi |
| Giá | S00048 và 49 cùng 386.100 đ tổng | Ca 9/10 đơn vị kiểm ngưỡng giảm giá |
| Automation | Một rule active: “TN – Mẫu đã duyệt: nhắc kiểm tra thanh toán” | Thử chuyển stage lại; rule nhắc không đồng nghĩa khóa MO |
| Bảo trì | 6 request mới (4 preventive/2 corrective), đều New Request | Cần xử lý một ca mô phỏng đúng quy trình; vài lịch đã đến/quá hạn |
| Bảo mật, backup, tài chính quản trị | Báo cáo có đề xuất nhưng chưa nghiệm thu đủ | Không tuyên bố hard gate, restore hay giá vốn đã hoàn chỉnh |

**Các mâu thuẫn cần sửa:** báo cáo tổng hợp ghi phiên bản 19, nhật ký ghi 20.0+e Enterprise; kiểm màn hình About/Settings rồi thống nhất. Nhật ký ban đầu còn ghi S00033 HOLD/draft, nhưng hiện đã Paid/Done; giữ lịch sử và thêm checkpoint mới. Phân công thực hiện theo bằng chứng thực tế: tài liệu nhóm giao Quân MRP/QC/giao/bảo trì/tích hợp, hồ sơ employee mô phỏng Kho/Mua không đồng nghĩa nhiệm vụ thành viên. Kế hoạch cũ dùng 8% thuế mẫu nhưng hóa đơn demo dùng 10%; thống nhất theo chứng từ, không khẳng định thuế pháp lý thật.

## 2. Checklist đến 30/12

P0 = phải hoàn thành hoặc nói rõ giới hạn có bằng chứng; P1 = tăng sức thuyết phục; P2 = tùy thời gian.

| Mức | Việc | Điều kiện xong |
|---|---|---|
| P0 | Báo cáo in chuẩn Khoa HTTT | Hoàn chỉnh Word/PDF theo template: bìa đúng môn/GV/nhóm, mục lục, danh mục hình/bảng, chương nội dung, tài liệu tham khảo, phụ lục; không còn nội dung mẫu quản lý khách sạn |
| P0 | Chốt BPMN General và BP01–09 | Mỗi BP có actor, input/output, gateway, ngoại lệ, chứng từ liên quan; SO tạo MO sớm nhưng chỉ cho in sau duyệt+thu đủ+đủ vật tư; phân biệt thủ công/tự động |
| P0 | Ảnh cấu hình và thao tác thật | Mỗi BP ít nhất một ảnh cấu hình/đầu vào và một ảnh giao dịch/kết quả/báo cáo; caption có mã chứng từ; không dùng ảnh dựng làm bằng chứng |
| P0 | Data dictionary | Model, tên trường kỹ thuật/UI, kiểu dữ liệu, khóa/quan hệ, bắt buộc, đơn vị, quy tắc validation và mẫu giá trị; phân biệt Master/Transaction |
| P0 | UAT có log | Expected/Actual, PASS/PARTIAL/NOT TESTED, mã record, ảnh, người test/ngày; tối thiểu ca chuẩn, giá biên, bản mẫu đổi, thiếu tiền, thiếu kho, QC Fail, báo cáo và role |
| P0 | Duyệt mẫu và thanh toán/thả MO | Gắn V01/V02 thật vào hồ sơ hoặc bảo đảm người demo mở được; diễn rõ cổng kiểm soát thủ công. Test một đơn riêng chưa trả đủ/chưa duyệt và tuyệt đối không hoàn thành MO chỉ để làm đẹp |
| P0 | Kho–mua tích hợp ngoại lệ | Chọn 1 MO thiếu vật tư (S00034/S00045), chứng minh Forecast/replenish→RFQ/PO→Receipt→reserve lại trên bộ test được phép; P00005 QC Fail giữ hàng, xử lý alert |
| P0 | Tài chính và báo cáo | S00033 invoice/payment/reconcile; P00006 PO/receipt/bill nháp, ghi rõ mức hoàn thành; kiểm P&L, công nợ, analytic, kho/valuation và giá vốn theo phạm vi, không cộng quote vào doanh thu |
| P0 | Phân quyền | Ma trận role/group, ảnh quyền thực, test ít nhất 3 role (kinh doanh không post invoice; designer không thay đổi thanh toán; sản xuất không xác nhận tiền). Nếu thiếu admin, ghi rõ giới hạn |
| P0 | Bảo mật và dự phòng | Mật khẩu/MFA nếu hỗ trợ, audit trail qua chatter/field tracked, đề xuất backup/restore và tình huống mất mạng; snapshot JSON chỉ là export chọn trường, không phải full backup |
| P0 | Phân công nhóm | Bảng 5 thành viên, nhiệm vụ, kết quả thực tế, % nhóm xác nhận tổng 100; không mặc định 20% mỗi người nếu đóng góp khác |
| P0 | Slide và demo | Giảng viên yêu cầu slide 10 phút và demo; hiện 25 frame nên rút phần chính còn khoảng 12–15 slide, giữ phụ lục; hỏi rõ demo nằm trong hay ngoài 10 phút |
| P0 | Tổng duyệt | Link mở được, đúng company 1, không filter nhầm, chuẩn bị bản PDF và video/ảnh dự phòng; luyện phản biện chéo tất cả 5 người |
| P1 | Test QC sản xuất/rework | Fail→alert→rework/scrap→Pass; tồn tốt/hao hụt và chi phí không trừ đôi |
| P1 | Test hủy/return/partial | Backorder, trả hàng có phiếu Return, credit note nếu phù hợp, không sửa state trực tiếp |
| P1 | Bảo trì | Đưa 1 preventive và 1 corrective mô phỏng qua xử lý, ghi thiết bị, thời gian, tác động MO, kết quả; kiểm recurrence nếu có quyền |
| P1 | Cải tiến automation | Kiểm rule duyệt và chống lặp (chuyển qua lại stage); thêm logic giữ in chỉ nếu có quyền và thử mọi đường bypass; không bật auto cancel cũ |
| P1 | Dashboard quản trị | Báo giá vs SO vs doanh thu đã ghi sổ vs tiền thu; đơn thiếu NVL, task quá hạn, QC lỗi, bảo trì; company/kỳ/đơn vị đúng |
| P1 | Minh chứng khảo sát | Biên bản/phỏng vấn, ảnh sơ đồ hiện trạng được phép, feedback thực nếu có; không giả chứng minh đã go-live |
| P2 | AI/BI tùy chọn | Demo AI chỉ đọc tóm tắt đơn thiếu NVL, tiến độ hoặc gợi ý ưu tiên từ dữ liệu thật; không biến AI thành tự động sửa sổ. ML/DL/Big Data để hướng phát triển nếu chưa có dữ liệu đủ |

### Lịch làm việc đề xuất

| Ngày | Trọng tâm | Bàn giao |
|---|---|---|
| 22/12 | Chốt phạm vi, cập nhật checkpoint, xác minh version, phân công | Một checklist chung, mỗi việc có chủ và mục nghiệm thu |
| 23/12 | BP01–03, file duyệt, UAT giá/duyệt/thiếu tiền | Ảnh task, proof, trạng thái và payment; một ca âm |
| 24/12 | BP04–07: thiếu vật tư, mua/QC fail, sản xuất, giao | Case thiếu hàng và case lỗi QC từ bản ghi thật; log |
| 25/12 | BP08–09: tài chính, phân tích, tồn, bảo trì | Report/pivot, đối chiếu số, xử lý maintenance mô phỏng |
| 26/12 | Quyền, automation, audit, dự phòng; khóa thay đổi rủi ro | Role tests, ma trận UAT, tài liệu giới hạn |
| 27/12 | Đóng báo cáo Word/PDF, BPMN, ảnh và data dictionary | Bản in thử, đối chiếu từng yêu cầu GV |
| 28/12 | Tối ưu slide 10 phút, quay video dự phòng, chuẩn bị tab demo | Slide final draft + link demo + kịch bản |
| 29/12 | Tổng duyệt một lần như báo cáo thật, sửa lỗi nhỏ, in/backup | Bộ nộp cuối và mọi thành viên phản biện được |
| 30/12 | Báo cáo | Không cấu hình lớn; dùng dữ liệu đã kiểm chứng |

### Phân công gợi ý (xác nhận với nhóm)

- Cao Thái Bảo: điều phối, tổng hợp scope và tổ chức, kho/mua, kiểm deadline/quyền.
- Vũ Lê Minh Anh: CRM, Sales, bảng giá, UAT biên số lượng.
- Châu Hải Hàm: Project, file version, approval, timesheet, rule activity.
- Mai Thị Hoài Linh: Accounting, đối soát, P&L/analytic và bill.
- Võ Minh Quân: MRP/BoM, QC, thiếu NVL, giao hàng, bảo trì, tích hợp và demo kỹ thuật.
- Mỗi người chụp minh chứng và viết phần báo cáo của mình; cả nhóm kiểm BPMN, 15 UAT, slide và Q&A. Không tự ý gán % chính thức.

### Bảng UAT cần chốt

| Ca | Tình trạng đang biết | Việc còn lại |
|---|---|---|
| UAT01 | Đã có S00033 đầu cuối | Chụp chuỗi bằng chứng và kiểm thời gian từng mốc |
| UAT02 | Có thử biên 9/10, đại lý 15% | Kiểm đủ 3 nhóm, phí giao và margin |
| UAT03 | V01/V02 trong hồ sơ; chưa đủ | V03 sau duyệt, bắt buộc duyệt lại, proof |
| UAT04 | Paid ở S00033; chưa đủ case âm | 0%, 50%, In Payment, 100% đối chiếu, chứng minh giữ in |
| UAT05 | Chưa kiểm đủ | Quá hạn, nhắc đúng một lần, hủy/hoàn theo quy trình |
| UAT06 | Có 2 MO thiếu và PO nhận tốt | Nối một nhu cầu thiếu → mua → nhận → reserve |
| UAT07 | Có QC00028 Fail, QA00004 New | Xử lý/return/backorder, kiểm bill theo qty |
| UAT08 | MO chuẩn và thử nội bộ Done | Hỏng tờ/reprint, ghi tiêu hao/scrap và kiểm chất lượng lại |
| UAT09 | WH/OUT/00011 Done | Pickup/ship, partial và backorder |
| UAT10 | Chưa đủ | Khiếu nại sau giao, Return, credit note nếu cần |
| UAT11 | 6 request đều New | Xử lý sự cố/lịch, retest recurrence và điều độ |
| UAT12 | S00033 Paid/Done, analytic đã cấu hình | P&L, cost, valuation, drill-down, đối chiếu P00006 |
| UAT13 | Chưa đủ | Positive/negative theo role và quyền truy cập file |
| UAT14 | Một rule active đã có | Lặp chuyển stage, chống activity/task/MO/invoice trùng |
| UAT15 | Đã biết company đang active ID 1 | Kiểm lọc/report và truy cập cross-company, không sửa company 2 |

## 3. Bộ 80 câu hỏi phản biện và đáp án gợi ý

**★ = ưu tiên học trước.** Khi được hỏi về phần triển khai, trả lời theo 3 ý: nghiệp vụ cần gì → Odoo thực hiện thế nào → bằng chứng nào cho thấy chạy được. Nếu chưa test, nói rõ giới hạn và bước kiểm chứng.

### A. Tổng quan, khảo sát và ERP

**1. ★ Đề tài của nhóm là gì?**  
Triển khai hệ thống ERP trên Odoo Education cho DNTN In Thủy Nguyên, xưởng in theo đơn. Mục tiêu kết nối khách hàng, báo giá, mẫu thiết kế, thanh toán, kho, mua, sản xuất, QC, giao, kế toán và bảo trì.

**2. ★ Tại sao chọn doanh nghiệp này?**  
Có nghiệp vụ thật đi qua nhiều bộ phận, sản phẩm tùy theo đơn, khoảng 15–30 đơn/ngày theo khảo sát, dữ liệu phân tán và có vấn đề truy vết. Phù hợp thể hiện giá trị tích hợp ERP hơn một phần mềm đơn chức năng.

**3. ★ Nỗi đau lớn nhất là gì?**  
Thiếu dữ liệu thống nhất, khó biết mẫu nào khách duyệt, đã thu đủ chưa, đơn đang ở đâu và vật tư đủ không. Khảo sát nêu việc tìm đơn cũ mất 15–30 phút; ERP nối chứng từ bằng mã SO và trạng thái.

**4. ERP khác Excel/Zalo như thế nào?**  
Excel/Zalo hữu ích ghi chép/liên lạc nhưng dữ liệu rời, dễ nhập nhiều lần và khó kiểm soát. ERP dùng dữ liệu chủ chung, quan hệ chứng từ, phân quyền và báo cáo cập nhật theo giao dịch.

**5. ★ Tại sao chọn Odoo thay SAP Business One/ERPNext?**  
Odoo Education phù hợp nguồn lực học tập, có CRM, Sales, Project, MRP, Inventory, Purchase, Accounting, Quality và Maintenance tích hợp trên một nền tảng. Không kết luận Odoo vượt trội mọi doanh nghiệp; còn phụ thuộc chi phí, quyền tùy biến và nhu cầu.

**6. Phạm vi nhóm gồm những nghiệp vụ nào?**  
BP01 tiếp nhận/báo giá; BP02 thiết kế; BP03 thanh toán; BP04 kho NVL; BP05 mua; BP06 sản xuất/QC; BP07 giao; BP08 kế toán/báo cáo; BP09 bảo trì.

**7. ★ Nhóm triển khai thật hay chỉ mô phỏng?**  
Khảo sát nghiệp vụ doanh nghiệp, cấu hình và giao dịch mô phỏng trên database Odoo Education. Đã chạy đầu cuối một case và một số ngoại lệ; chưa có pilot/go-live thực tế, chưa thể khẳng định doanh nghiệp dùng hệ thống.

**8. Lợi ích ERP đã đo được chưa?**  
Chứng minh thao tác truy vết và dữ liệu tích hợp trên demo. Chưa đo trước–sau có mẫu/kỳ tương đồng tại doanh nghiệp. KPI thời gian tra đơn, giao đúng hạn, thiếu NVL và tỷ lệ lỗi là đề xuất đo pilot.

**9. Nếu doanh nghiệp nhỏ, dùng ERP có quá phức tạp?**  
Triển khai theo phạm vi ưu tiên, chuẩn hóa dữ liệu và đào tạo trước, tránh bật quá nhiều phân hệ cùng lúc. Với 15–30 đơn/ngày, tích hợp nhiều bộ phận có thể hữu ích nếu chi phí vận hành hợp lý.

**10. Kiến thức môn nào áp dụng trong đồ án?**  
Tích hợp ERP, organizational structure, master/transaction data, Order-to-Cash, Procure-to-Pay, tồn kho và replenishment, MRP/BoM, tài chính FI, báo cáo, phân quyền và phương pháp triển khai.

### B. BPMN, tích hợp và dữ liệu

**11. ★ Hãy mô tả toàn bộ quy trình trong 1 phút.**  
CRM nhận yêu cầu → báo giá và Confirm SO → Task thiết kế/kiểm file → khách duyệt mẫu mới nhất → kế toán đối chiếu thu đủ → kho kiểm/giữ NVL, mua nếu thiếu → MO in/gia công/QC/đóng gói → giao → báo cáo; bảo trì hỗ trợ máy. MO có thể tự sinh sớm từ SO MTO, nhưng chưa được thả chạy.

**12. AS-IS và TO-BE khác nhau ra sao?**  
AS-IS lưu và chuyển thông tin thủ công qua Excel, Zalo, sổ/file. TO-BE mỗi bộ phận xử lý trên luồng liên kết cùng chứng từ, có điểm kiểm soát mẫu, tiền, vật tư và QC.

**13. BPMN dùng để làm gì?**  
Mô hình hóa actor, sự kiện, công việc, gateway và thông điệp giữa bộ phận, thể hiện cả luồng chuẩn và ngoại lệ; từ đó đối chiếu với cấu hình Odoo.

**14. Gateway quan trọng nhất trong quy trình là gì?**  
Mẫu đúng phiên bản mới nhất đã duyệt, thu đủ đã đối chiếu, đủ NVL và QC đạt. Mỗi quyết định có nhánh không đạt quay lại bước xử lý thay vì in/giao ngay.

**15. ★ Chứng minh đây là ERP tích hợp chứ không phải 9 module riêng.**  
Mở S00033 và liên kết Task 35, invoice INV/2026/00011, MO WH/MO/00007, phiếu WH/OUT/00011. Mở P00006 thấy receipt và bill; mỗi chứng từ dùng chung dữ liệu sản phẩm/đối tác.

**16. ★ Master data và transaction data khác nhau thế nào?**  
Master là dữ liệu gốc dùng lại: khách, SKU, UoM, NCC, pricelist, BoM, work center. Transaction là giao dịch: SO, PO, MO, task, receipt, invoice, payment, QC check.

**17. Vì sao dùng SKU và UoM nhất quán?**  
Để tránh nhập trùng, nhầm hộp với chiếc, tính sai giá và định mức. Danh thiếp TP-DT01 bán theo hộp 100 chiếc; 5 hộp là 500 chiếc, không phải 5 chiếc.

**18. Chứng từ dùng mã mặc định có nhảy số là lỗi không?**  
Không nhất thiết. Các chứng từ thử có thể đã hủy/xóa theo phê duyệt, sequence để lại khoảng trống. Không reset số hoặc tái sử dụng để che lịch sử.

**19. Nhóm kiểm soát dữ liệu cũ thế nào?**  
Snapshot chọn trường, archive/hủy chứng từ thử phù hợp, giữ dữ liệu liên kết lịch sử và không sửa posted/done trực tiếp. Bộ lọc riêng cho kỳ demo giúp không nhầm dữ liệu cũ.

**20. Hãy nêu các trường dữ liệu/quan hệ chính trong đơn bán.**  
sale.order: name, partner_id, date_order, state, pricelist_id; sale.order.line: product_id, quantity, UoM, price_unit, discount. Dùng quan hệ native của Task/Invoice/MO/Delivery và smart button để truy vết, không chỉ tìm tên.

### C. CRM, Sales, Project và thanh toán

**21. CRM và Sales khác gì?**  
CRM quản lý khách tiềm năng/cơ hội, stage, follow-up và xác suất thắng. Sales xử lý báo giá, SO, giá bán, giao hàng/hóa đơn; cơ hội thắng có thể liên kết SO.

**22. Quotation và Sales Order khác gì?**  
Quotation là đề nghị thương mại chưa xác nhận; SO đã Confirm thể hiện cam kết với khách, có thể kích hoạt supply/task/delivery. Không tính tất cả báo giá vào doanh thu.

**23. ★ Bảng giá của nhóm có mấy loại?**  
Khách lẻ giá niêm yết, đại lý giảm 15% sản phẩm/dịch vụ đủ điều kiện, doanh nghiệp giảm 10% từ 10 đơn vị đủ điều kiện. Phí giao cố định không chiết khấu trong case demo.

**24. ★ Tính số tiền S00033.**  
5 × 39.000 × 85% = 165.750; thiết kế 80.000 × 85% = 68.000; phí giao 30.000. Net 263.750; thuế mô phỏng 26.375 (10%); tổng 290.125 đ.

**25. Vì sao S00048 và S00049 cùng tổng 386.100 đ?**  
9 × 39.000 = 351.000; 10 × 39.000 × 90% = 351.000, cộng thuế demo 10% = 386.100; chứng minh rule ngưỡng 10, không phải lỗi giá.

**26. Chiết khấu đại lý có thể khiến lỗ không?**  
Có thể, nếu giá sau chiết khấu thấp hơn đầy đủ chi phí. Cần kiểm giá sàn/margin sau discount, gồm NVL và chi phí sản xuất/dịch vụ phù hợp; không kết luận từ giá bán alone.

**27. Vì sao dùng Project cho thiết kế?**  
Task theo dõi người chịu trách nhiệm, deadline, vòng chỉnh mẫu, tài liệu và giờ công. Thiết kế là dịch vụ; MRP quản lý công đoạn vật lý và tiêu hao, không thay thế Project.

**28. ★ Làm sao biết mẫu được duyệt đúng phiên bản?**  
Lưu V01/V02, ngày/người duyệt, liên kết SO và ghi chú/chứng cứ; chỉ bản mới nhất được duyệt dùng in. Task 35 đã Đã duyệt; nên đính kèm file gốc đúng hồ sơ, hiện báo cáo nêu link private.

**29. Khách đổi mẫu sau khi đã duyệt thì làm gì?**  
Mở vòng revision mới, giữ lịch sử bản cũ, Hold MO, đánh giá lại chi phí và hạn giao, yêu cầu duyệt lại rồi mới release. Nhánh V03 cần test thêm.

**30. Khách có file sẵn có bỏ qua thiết kế không?**  
Có thể không cần thiết kế mới, nhưng vẫn phải kiểm file (khổ, font, độ phân giải, nội dung) rồi xác nhận phiên bản được phép in.

**31. Timesheet S00033 tính bao nhiêu?**  
0,5 giờ × 80.000 đ/giờ = 40.000 đ chi phí giờ thiết kế mô phỏng. Giá bán gói thiết kế net 68.000 đ; không cộng giờ công như doanh thu ngoài thỏa thuận.

**32. ★ Tại sao phải thu 100% trước in?**  
Theo khảo sát, đồ in theo yêu cầu khó bán lại nếu khách bỏ, giảm rủi ro không thu được tiền. Đây là chính sách luồng chuẩn của doanh nghiệp mô phỏng, không mặc định áp dụng mọi doanh nghiệp.

**33. ★ Khách trả 50% hoặc In Payment thì sao?**  
Vẫn Hold, kế toán kiểm giao dịch và số dư. Chỉ giải phóng in khi có xác nhận thu đủ đã đối chiếu (demo Paid/residual 0) cùng mẫu duyệt và vật tư.

**34. ★ Phân biệt invoice Draft, Posted, Paid.**  
Draft là bản chưa ghi sổ; Posted là bút toán được ghi nhận, có thể chưa trả; Paid là đã thanh toán khớp theo trạng thái/đối chiếu. SO invoiced không tự động đồng nghĩa Paid.

**35. Nếu khách hủy đơn đã lập hóa đơn?**  
Kiểm đã post, đã thu/đã giao hay chưa; lập Credit Note/reversal và refund nếu cần, hủy phần MO/delivery chưa thực hiện; không xóa bút toán đã ghi sổ hoặc sửa trực tiếp trạng thái.

### D. Kho, mua hàng và hoạch định

**36. ★ On Hand và Forecasted Quantity khác gì?**  
On Hand là tồn vật lý hiện tại; forecast tính cả luồng hàng dự kiến nhập/trừ đi nhu cầu xuất/sản xuất. Tồn 100 nhưng đã cam kết 80 thì nhu cầu mới không thể mặc định dùng đủ 100.

**37. Reservation là gì?**  
Hệ thống giữ lượng khả dụng cho nhu cầu đã xác định (MO hoặc giao), giảm nguy cơ cùng vật tư cấp cho hai đơn. Reserve không đồng nghĩa đã tiêu hao.

**38. ★ Reordering Rule Min–Max hoạt động thế nào?**  
Khi tồn dự báo xuống dưới Min, hệ thống đề xuất lượng bổ sung theo Max, quy tắc UoM/NCC và nhu cầu. Nhóm đặt manual để người mua xác nhận, tránh tự tạo giao dịch mất kiểm soát.

**39. Vì sao một mặt hàng cần cả MTO và quy tắc mua NVL?**  
Thành phẩm tùy mẫu làm theo đơn (MTO), còn giấy/mực chuẩn nên dự trữ Min–Max. Hai lớp đáp ứng nhu cầu khác nhau; không dự trữ hàng in riêng của khách hàng.

**40. ★ Nếu MO thiếu nguyên vật liệu thì làm gì?**  
Xem availability/forecast, lượng thiếu và nguồn cung, tạo đề xuất mua/RFQ, xác nhận PO, nhận và QC đạt, validate rồi reserve lại MO. S00034/S00045 có MO thiếu; cần hoàn thành thêm ca nối mua→reserve.

**41. RFQ và PO khác nhau thế nào?**  
RFQ là yêu cầu báo giá/đặt hàng chưa xác nhận; PO là đơn mua đã chốt với NCC, tạo nhu cầu nhận hàng. RFQ không phải chi phí ghi sổ và chưa chắc hàng về.

**42. ★ Trình bày Procure-to-Pay của nhóm.**  
Nhu cầu NVL → RFQ → PO → Receipt → QC/Validate → Vendor Bill → kiểm đối chiếu → thanh toán NCC khi phù hợp. P00006 đã nhận đạt, bill đang Draft; chưa nói chuỗi trả tiền hoàn tất.

**43. ★ Nếu nhà cung cấp giao giấy lỗi?**  
P00005 có QC00028 Fail, QA00004 và WH/IN/00004 chưa Done. Giữ hàng lỗi ngoài tồn khả dụng tốt, làm việc với NCC, có thể nhận phần đạt/backorder hoặc Return tùy tình huống; cập nhật alert.

**44. P00005 và P00006 minh họa hai trường hợp gì?**  
P00005 PO 572.000 đ nhận lỗi chưa hoàn tất, P00006 PO 1.661.000 đ có WH/IN/00003 Done, QC Pass và bill Draft. Cả hai là dữ liệu mô phỏng.

**45. Three-way matching nghĩa là gì?**  
Đối chiếu PO (đặt giá/lượng), receipt (thực nhận), vendor bill (NCC yêu cầu trả). Nếu lệch thì xử lý trước ghi sổ/trả; đây là kiểm soát quy trình, không tuyên bố hard constraint đã triển khai.

### E. Sản xuất, MRP, Quality và giao hàng — trọng tâm của Quân

**46. ★ Tại sao dùng Job Shop cho xưởng in?**  
Nhiều chủng loại, lô nhỏ, yêu cầu riêng và công đoạn sử dụng máy chung. Job Shop tổ chức theo job và tuyến linh hoạt. Không phải một app riêng; Odoo MRP/Work Orders/Work Centers mô hình hóa được.

**47. ★ Job Shop khác Make-to-Order như thế nào?**  
Job Shop nói về cách tổ chức và luân chuyển công việc qua nguồn lực. MTO nói về thời điểm kích hoạt cung ứng/sản xuất theo đơn. Một xưởng có thể dùng cả hai; không phải khái niệm đồng nhất.

**48. MTO khác MTS như thế nào?**  
Make-to-Order sản xuất theo nhu cầu đơn khách; Make-to-Stock sản xuất để dự trữ thành phẩm. Xưởng in làm thành phẩm riêng theo MTO và dự trữ nguyên liệu chung.

**49. ★ Tại sao thầy từng nói có thể không cần Manufacturing mà nhóm vẫn dùng?**  
Với phạm vi tối thiểu, Project quản lý luồng công việc dịch vụ. Nhóm mở rộng MRP vì xưởng có NVL thực, công đoạn, tiêu hao, thành phẩm, QC và nhu cầu điều độ. Nêu đây là mở rộng có lý do nghiệp vụ, không bật module để làm màu; nếu giảng viên yêu cầu thu hẹp thì tập trung Project/kho.

**50. ★ Project và Manufacturing có bị trùng chức năng?**  
Không nếu phân rõ: Project quản lý thiết kế, duyệt file và timesheet; MRP/WO quản lý sản xuất vật lý, tiêu hao và sản lượng. Không ghi tiêu hao một lần ở Task rồi lần nữa MO.

**51. ★ BoM là gì? Tính nguyên liệu cho 5 hộp danh thiếp.**  
Bill of Materials là danh mục/định mức NVL và có thể kèm operations. Một hộp cần 5 tờ giấy, 2 ml từng mực C/M/Y/K, 1 hộp bao bì. 5 hộp cần 25 tờ, 10 ml mỗi màu (40 ml tổng của bốn loại), 5 hộp bao bì; chưa tính hao hụt ngoài định mức.

**52. MO, WO và Work Center khác nhau thế nào?**  
MO là lệnh sản xuất tổng của sản phẩm/số lượng; WO là công việc từng công đoạn trong MO; Work Center là nguồn lực/máy/tổ thực hiện (in, gia công, đóng gói). Nhóm cấu hình 3 WC, 7 BoM theo báo cáo.

**53. ★ MRP hoạch định được gì trong bài toán này?**  
Từ đơn khách, sản lượng, BoM, tồn kho, nguồn cung và lịch, xác định nhu cầu sản xuất và NVL, phát hiện thiếu, lập lệnh/công đoạn. Không phải dự báo doanh thu tự động.

**54. ★ Vì sao Confirm SO sinh MO khi chưa thanh toán? Đây có phải lỗi?**  
Route MTO có thể sinh nhu cầu sớm để planning mua và máy. MO được tạo không có nghĩa được phép in. Cổng release cần mẫu duyệt + thu đủ + reserve đủ + quản đốc kiểm; hiện chủ yếu thủ công.

**55. ★ Nếu nhân viên vẫn bấm Start khi chưa đủ tiền thì hệ thống có chặn không?**  
Không nên khẳng định khóa cứng. Hiện có SOP, Hold/activity và quyền người chịu trách nhiệm. Để khóa thật cần approval/constraint phù hợp, kiểm nút Start/Produce/Mark Done và đường bypass, thử negative UAT trước công bố.

**56. ★ Nếu khách đặt gấp nhưng máy đang bận?**  
Xem Work Center, lịch WO và tải công việc, đánh giá hạn giao, ưu tiên theo cam kết và khả năng, chuyển máy nếu có thể, đặt lại lịch và thông báo. Không tự hứa hạn từ công suất chưa kiểm.

**57. Quality Control Point, Check, Alert khác gì?**  
QCP là cấu hình khi/nơi/đối tượng cần kiểm; Check là kết quả kiểm tại một giao dịch; Alert là hồ sơ xử lý vấn đề, nguyên nhân, khắc phục và trách nhiệm.

**58. ★ Nếu in sai màu hoặc hỏng 1 tờ xử lý thế nào?**  
QC Fail → tạo alert → giữ sản phẩm lỗi, xác định nguyên nhân → thực hiện reprint/rework/scrap theo tình huống → kiểm lại Pass, ghi actual consumption đúng; không tạo thành phẩm tốt giả hoặc trừ tồn hai lần. Nhánh này cần bổ sung UAT08.

**59. Tại sao QC phải ở nhiều điểm?**  
QC đầu vào ngăn NVL lỗi, sau in kiểm màu/nét, sau gia công kiểm kích thước/hoàn thiện, trước giao kiểm mẫu và số lượng. Phát hiện lỗi sớm giảm chi phí làm lại.

**60. ★ Minh chứng sản xuất S00033 nằm ở đâu?**  
WH/MO/00007 Done, 5 hộp; boM/WO in, gia công, đóng gói; QC00005/06 Pass; WH/OUT/00011 Done, QC00007 Pass. Mở từ đơn bán để chỉ liên kết.

**61. Phiếu giao tạo lúc nào?**  
Có thể sinh từ Confirm SO nhưng chờ hàng sẵn và điều kiện nghiệp vụ. Validate xác nhận xuất kho/giao thực tế; không coi phiếu tồn tại là đã giao.

**62. Giao thiếu hoặc khách trả hàng xử lý thế nào?**  
Giao phần thực tế, Backorder phần còn thiếu nếu đồng ý; trả hàng qua Return từ chứng từ giao gốc và QC khi nhận lại; nếu phải giảm/hoàn tiền thì xử lý credit note/refund phù hợp.

**63. Bảo trì preventive khác corrective?**  
Preventive có lịch trước để giảm hỏng; corrective phát sinh do sự cố. Database có 4 request preventive và 2 corrective, đều New khi rà soát; chưa chứng minh đã xử lý xong hay chạy recurrence.

**64. ★ Nếu máy in hỏng giữa một job?**  
Dừng công đoạn an toàn, tạo maintenance request gắn thiết bị và job, ghi downtime/nguyên nhân, điều độ sang máy phù hợp hoặc đổi lịch, QC lại sau sửa và cập nhật hạn giao. Demo một case mô phỏng, không tuyên bố đã thực hiện nếu chỉ có request New.

### F. Kế toán, báo cáo và hiệu quả

**65. ★ Bút toán mô phỏng S00033 như thế nào?**  
Theo báo cáo tổng hợp: hóa đơn Nợ 1311 290.125; Có 5110 263.750, Có 33311 26.375. Khoản thu Nợ 1110 290.125, Có 1311 290.125. Đây là mã tài khoản demo và thuế trên hệ thống, không phải hướng dẫn pháp lý.

**66. Tại sao invoice Paid chưa chứng minh đơn có lợi nhuận?**  
Paid nói về nhận tiền. Lợi nhuận cần doanh thu thuần trừ giá vốn/chi phí đúng kỳ, gồm NVL, work center, thiết kế, giao và khoản khác phù hợp. Chưa đủ giá vốn thực, không lấy số tiền thu trừ 40.000 giờ thiết kế rồi gọi lãi.

**67. ★ 17 chứng từ bán tổng 20.247.700 đ có phải doanh thu không?**  
Không. Snapshot gồm 10 báo giá 9.144.575 và 7 đơn xác nhận 11.103.125 (giá trị chứng từ). Doanh thu ghi sổ lấy chứng từ kế toán posted theo kỳ, tiền thu lấy payment/reconcile; không cộng mọi giá trị.

**68. Analytic Accounting hỗ trợ gì?**  
Theo dõi chi phí/doanh thu theo nhiều chiều: dòng sản phẩm, nhóm khách, đơn hàng hoặc project. Một khoản có thể phân bổ 100% ở vài chiều phân tích, nhưng không cộng các chiều thành doanh thu gấp nhiều lần.

**69. Giá vốn sản xuất và giá trị tồn kho giống nhau không?**  
Giá thành sản xuất liên quan NVL, thời gian/cost công đoạn và các chi phí phù hợp; giá trị tồn theo số lượng và phương pháp valuation cấu hình. Chi phí được ghi nhận theo luồng kế toán và cấu hình, phải đối chiếu không cộng đôi.

**70. ★ Chủ doanh nghiệp cần xem dashboard nào?**  
Sales và CRM pipeline; đơn chờ duyệt/thu; kho thiếu NVL; MO trễ/tiến độ; QC Fail; công nợ, doanh thu ghi sổ và chi phí; lịch bảo trì. Chỉ số phải rõ kỳ, company, đơn vị; có drill-down.

**71. KPI nào đo hiệu quả lớn nhất?**  
Thời gian tra đơn/báo giá, % đơn thu đủ trước in, tỷ lệ giao đúng đủ, first-pass yield QC, số MO thiếu vật tư, thời gian dừng máy, biên lợi nhuận. Đo cùng quy tắc qua pilot 2–4 tuần, không bịa phần trăm cải thiện.

### G. Triển khai, bảo mật, automation và phản biện khó

**72. ★ Tại sao chọn Cloud ERP, không On-premise?**  
Cloud dễ truy cập và triển khai nhanh, giảm gánh hạ tầng nhóm. Đổi lại phụ thuộc mạng, dịch vụ và quyền tùy biến/backup. On-premise linh hoạt kiểm soát máy chủ nhưng đòi chi phí và nhân sự IT; hybrid thêm độ phức tạp đồng bộ.

**73. Nhóm chọn Waterfall hay Scrum?**  
Chốt khảo sát/scope/BPMN và nghiệm thu theo các mốc (Waterfall), lặp từng phân hệ qua backlog cấu hình–UAT–sửa–retest (Scrum-like). Không nói áp dụng Scrum đầy đủ nếu không có role/sprint thực.

**74. ★ Phân quyền ra sao để tránh gian lận?**  
Kinh doanh tạo quote, thiết kế quản lý Task, kho/mua nhận hàng, sản xuất chạy MO/QC, kế toán post/reconcile, quản lý duyệt. Quyền tối thiểu theo group/role/company; phải test từng vai trò, không chỉ đưa ma trận.

**75. Audit Trail là gì? Có phải mọi thao tác Odoo đều được ghi đầy đủ?**  
Lịch sử ai làm gì, khi nào; chatter, trường tracked, create/write metadata và chứng từ posted hỗ trợ truy vết. Không phải mọi trường đều tracked hoặc log bất biến; kiểm phạm vi thực và đề xuất bổ sung.

**76. ★ Mất Internet hoặc database hỏng thì làm gì?**  
Có đường mạng dự phòng, phiếu tạm đánh số, nhập bù và đối chiếu khi phục hồi. Đề xuất backup cấu hình/dữ liệu/filestore theo quyền, RPO 24h, RTO 8h là mục tiêu, chưa test restore; snapshot JSON không phải full backup.

**77. ★ Automation nào nhóm thực sự có?**  
Native Confirm SO sinh Task/MO/delivery theo cấu hình, pricelist và QCP; một rule “Mẫu đã duyệt: nhắc kiểm tra thanh toán” active. Chống trùng phải kiểm chuyển stage lại. Không gọi tất cả 13 rule/hard gate đã hoàn thành.

**78. AI có thể hỗ trợ đồ án như thế nào?**  
Ví dụ trợ lý chỉ đọc tổng hợp đơn đang thiếu NVL, chờ duyệt/tiền, gợi ý người kiểm tra ưu tiên; người có quyền quyết định nghiệp vụ. Không tự sửa payment_state/MO state, không đưa dữ liệu nhạy cảm ra ngoài; nêu là demo nếu đã test.

**79. ★ Phần nào chưa hoàn thiện? Nếu thầy hỏi hệ thống đủ 100% chưa?**  
Đã kiểm chứng S00033 đầu cuối, giá biên, thiếu vật tư, QC Fail nhập và báo cáo cơ bản. Còn hard gate, UAT ngoại lệ đầy đủ, role/restore, định giá chi phí và file duyệt; đã có lộ trình. Hoàn thành trong phạm vi đồ án khác với production-ready.

**80. ★ Bạn thực hiện phần nào và đóng góp thực tế ra sao?**  
Quân có thể trình bày MRP/BoM, Work Center, QC, Delivery, Maintenance và các điểm tích hợp đã làm; chỉ rõ record live S00033/MO00007/QC/OUT, ca thiếu NVL và QA00004. Nêu công việc nào do mình trực tiếp thực hiện/kiểm thử, phần nào phối hợp. % theo bảng nhóm xác nhận, không bịa.

## 4. Kịch bản biểu diễn và tab mở trước

1. [Sales: S00033](https://edu-uit-is336r11-2.odoo.com/odoo/sale.order/33) — đối tác, sản phẩm, chiết khấu và tổng 290.125.
2. [Task 35](https://edu-uit-is336r11-2.odoo.com/odoo/project.task/35) — mẫu V01/V02, 0,5h, Done; kiểm quyền mở file.
3. [INV/2026/00011](https://edu-uit-is336r11-2.odoo.com/odoo/account.move/48) — Posted/Paid/residual 0.
4. [WH/MO/00007](https://edu-uit-is336r11-2.odoo.com/odoo/mrp.production/7) — BoM, WO, vật tư, QC pass, Done.
5. [WH/OUT/00011](https://edu-uit-is336r11-2.odoo.com/odoo/stock.picking/14) — Done.
6. [P00005](https://edu-uit-is336r11-2.odoo.com/odoo/purchase.order/5), [QA00004](https://edu-uit-is336r11-2.odoo.com/odoo/quality.alert/4) và [WH/IN/00004](https://edu-uit-is336r11-2.odoo.com/odoo/stock.picking/22) — QC lỗi, chưa nhập hoàn tất.
7. [P00006](https://edu-uit-is336r11-2.odoo.com/odoo/purchase.order/6) — PO, receipt, bill Draft.
8. [S00048](https://edu-uit-is336r11-2.odoo.com/odoo/sale.order/48) / [S00049](https://edu-uit-is336r11-2.odoo.com/odoo/sale.order/49) — giá biên 9/10; chỉ mở khi cần.
9. [MO thiếu vật tư WH/MO/00008](https://edu-uit-is336r11-2.odoo.com/odoo/mrp.production/8) hoặc [WH/MO/00013](https://edu-uit-is336r11-2.odoo.com/odoo/mrp.production/13) — tình huống thiếu kho.

Link theo model/id của connector và cần quyền; thử trước ngày bảo vệ. Nếu không mở trực tiếp, đi từ danh sách module hoặc smart button trên SO. Không thao tác lại nút Confirm/Start/Post/Validate trên hồ sơ đã Done.

**Nếu demo có 5 phút:** 3 phút S00033, 1 phút QC lỗi/thiếu NVL, 1 phút dashboard và nêu điểm khác biệt. Nếu 10 phút dành riêng slide: 1 phút hiện trạng, 1 phút scope + kiến trúc, 2 phút TO-BE, 2 phút thiết kế/tích hợp, 2 phút kết quả UAT, 1 phút bảo mật/triển khai, 1 phút kết luận. Hỏi thầy về thời lượng demo trước tổng duyệt.

## 5. Nguồn rà soát và giới hạn

- Hướng dẫn Triển khai Đồ án Hệ thống ERP.pdf, trang 1–3: yêu cầu nhóm, scope/BPMN, tích hợp, ngoại lệ, báo cáo, Master/Transaction data, ảnh cấu hình, hạ tầng, bảo mật, phân công, bản in, slide 10 phút, demo và Q&A.
- Ke_hoach_trien_khai_Odoo_ERP_In_Thuy_Nguyen.md: scope BP01–09, UAT01–15, REQ01–19, kiến trúc và checklist.
- Tong_hop_do_an_ERP_In_Thuy_Nguyen.md: đặc tả BP, dữ liệu, ca S00033, snapshot và giới hạn.
- Nhat_ky_trien_khai_Odoo.md: checkpoint trước, quyết định và thiết lập.
- Slide_ERP_In_Thuy_Nguyen.tex: 25 frame hiện có.
- Truy vấn chỉ đọc trên Odoo company ID 1 ngày 22/12/2026: sale.order, project.task, account.move, mrp.production, stock.picking, quality.check/alert, purchase.order, maintenance.request, base.automation, documents.document. Chỉ xác minh các record/trường đã truy vấn; không thay đổi dữ liệu, không tự chạy UAT hoặc xác nhận các thao tác trên UI.


## 6. Checkpoint sau xử lý 22/12 (đọc phần này trước khi luyện)

- Odoo project #13 đã tạo, 15 task mới, 3 task/người; 35 activity mở (15 mới + 20 điều phối lại), 7/người. Đây là phân công, không phải lịch sử đã làm xong. Thành viên trực tiếp thực hiện bằng tài khoản mình.
- Sáu task thiết kế #36–41 được cập nhật lý do HOLD và lịch review; giữ hạn nghiệp vụ gốc. Chứng từ S00033 Done/Paid giữ nguyên.
- Đã đối soát invoice: 263.750 trước thuế + 26.375 VAT = 290.125, AR residual 0; raw moves 57.500, FG standard 95.835, delivery 95.835, chưa có đủ P&L periodic. Không dùng chênh lệch standard và raw làm chi phí nhân công thực.
- UAT theo phạm vi: 1 PASS, 10 PARTIAL, 4 NOT RUN. Xem Biên bản UAT mới. Chưa attach V01/V02 do quyền upload; file gốc có trong Odoo_Execution/02_demo_files. Bản số phiên bản môi trường cần mở About/Settings xác minh; báo cáo bỏ khẳng định version chưa nhất quán.

**Câu hỏi bổ sung thầy có thể truy vấn trực tiếp:**

81. Tại sao project #13 tách khỏi project thiết kế #12? – Project #13 quản trị công việc nghiệm thu trước bảo vệ, không làm thay đổi workflow khách hàng hoặc kích hoạt rule duyệt mẫu (rule 8 scope project12/stage88).

82. Tại sao mỗi người có 7 hoạt động nhưng không chứng minh đã làm đủ 7? – Activity là việc được giao; khi chính thành viên hoàn tất, ghi feedback và evidence thì Chatter ghi người thực hiện thật.

83. Vì sao sáu task vẫn quá hạn? – Giữ deadline nghiệp vụ gốc để mô phỏng trễ hạn; thêm lý do HOLD và ngày review nội bộ, không đổi deadline để che lệch kế hoạch.

84. S00033 đã thu tiền bao nhiêu, tài khoản nào? – Invoice Nợ 1311 290.125; Có 5110 263.750 và 33311 26.375; cash Nợ 1110/Có 1311 290.125, đối chiếu residual = 0.

85. Vì sao giá trị xuất kho thành phẩm khác chi phí nguyên vật liệu? – 95.835 là standard cho 5 hộp, nguyên vật liệu xuất 57.500; 38.335 chênh lệch không phải chứng cứ nhân công thực. Định giá periodic, chưa đóng kết quả P&L.
