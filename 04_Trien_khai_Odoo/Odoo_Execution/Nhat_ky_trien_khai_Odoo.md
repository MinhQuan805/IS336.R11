# Nhật ký triển khai Odoo — In Thủy Nguyên

**Checkpoint thực tế ngày 18/12/2026 (Asia/Saigon)** | Odoo 20.0+e Enterprise | Company ID 1 | https://edu-uit-is336r11-2.odoo.com

Kế hoạch gốc: Ke_hoach_trien_khai_Odoo_ERP_In_Thuy_Nguyen.md (v3.1). Tất cả dữ liệu mới dùng ngày thực thi 18/12/2026, deadline/receipt/lịch bảo trì ngày 19–25/12/2026 hoặc sau đó. Mã chứng từ do Odoo tự cấp, không reset sequence, không tạo prefix chứng từ riêng. Mã SKU vật tư/thành phẩm phục vụ master data, không phải mã chứng từ. Đây là dữ liệu thực hành, không phải kinh doanh thật. **Chưa nghiệm thu toàn hệ thống.**

## 1. Checkpoint và bằng chứng đã kiểm tra

| Phạm vi | Trạng thái | Kết quả thực tế trên Odoo |
|---|---|---|
| G0 — Bảo toàn dữ liệu | VERIFIED, snapshot chọn trường | Snapshot trong 00_context, không phải full backup/filestore. Company 1; tuyệt đối không sửa chứng từ posted/done. |
| G0 — 7 automation cũ | VERIFIED | ID 1–7 inactive; người dùng đã đồng ý tắt; chưa bật automation mới. |
| G0 — CRM cũ | VERIFIED | Archive 6 cơ hội không liên kết SO; còn lead ID1 ngoài pipeline, giữ nguyên. |
| G0 — Sale/Purchase/MO nháp | VERIFIED | Cancel 17 quotation, 3 RFQ, WH/MO/00006 bằng quy trình chuẩn. Không xóa và không reset mã. |
| G0 — Quy tắc bổ sung cũ | VERIFIED | 6 rule ID 11–16 chuyển Manual, giữ nguyên Min/Max, không tự tạo RFQ. |
| G1 — Tổ chức | VERIFIED | 10 phòng ban, 10 chức danh, 13 hồ sơ nhân viên (5 có sẵn, 8 mô phỏng, không tạo user mới). |
| G1 — Quyền | VERIFIED trong phạm vi | User Võ Minh Quân được cấp Sản xuất/Quản trị viên theo phê duyệt; group 113. Không cấp admin toàn hệ thống, không đổi nhóm quyền người khác. Quality / Quản trị viên đã cấp đúng cho Võ Minh Quân và kiểm chứng trên UI theo xác nhận sau. |
| G2 — Master data | VERIFIED | 12 danh mục mới; 2 tag đối tác mới; 6 UoM ID 48–53; 27 template/product ID 58–84: 17 NVL, 7 thành phẩm, 3 dịch vụ; thêm product ID85 phí nhận tại cửa hàng 0 VND. |
| G2 — Đối tác/giá | VERIFIED | Phân loại 13 đối tác (7 cập nhật, 6 mới), 17 vendor pricelist ID 4–20, 17 manual reorder OP/00017–00033; áp bảng giá theo contact, báo giá minh họa 15% đại lý và 10% DN đúng điều kiện. |
| G2 — CRM/Sales | VERIFIED | 6 opportunity ID8–13, 3 quotation S00033–35; S00033 đã confirmed và opportunity 8 Won 100%, S00034–35 nháp; 5 activity CRM mới cho các cơ hội đang mở. |
| G3 — Project/Timesheets | VERIFIED một phần | Project 12, 6 stage; DV-TK01 và DV-KF01 auto task trên SO. S00033 sinh task 35, Châu Hải Hàm, allocated 0,5h và deadline 19/12 17h; timesheet ID27 0,5h ngày 18/12, đúng SO line 59. |
| G3 — Documents/approval | PARTIAL | Folder ID74 không chia sẻ qua link; 5 tag ID25–29. Hai PDF V01/V02 đã tạo/render, có thông tin đơn hàng và đánh dấu mô phỏng; Chrome chặn tải tệp nên chưa đính kèm, chưa mô phỏng duyệt V02 và chưa release. |
| G3 — Accounting | VERIFIED nháp | Invoice ID48 tạo native từ S00033, date/due 18/12/2026, tổng 290.125 VND, state draft, not_paid, residual 290.125 VND; chưa post, chưa gửi, không e-invoice, không thu/chi tiền thật. |
| G4 — Warehouse | VERIFIED | 17 counted qty ID47–63 đã Apply kiểm kho ngày 18/12, reason Tồn đầu kỳ demo đồ án In Thủy Nguyên; đọc lại WH/Stock khớp 17 master qty. Tồn cũ giữ nguyên. |
| G4 — Purchase | VERIFIED tới bill nháp | P00005 RFQ nháp 572.000 VND; P00006 (Decal Sao Mai Demo) confirmed 18/12, WH/IN/00003 ID15 done, QC00008/09 pass mô phỏng; bill nháp ID49 1.661.000 VND. Tồn decal 30→400 tờ, màng mờ 15→80 m². |
| G5 — Manufacturing | VERIFIED cấu hình và liên kết | 3 WC ID4–6, 7 BoM ID7–13, 37 component ID9–45, 21 operation ID9–29 (3/BoM); Work orders và MTO route bật; FG ID75–81 gắn MTO, Manufacture theo BoM. S00033 sinh WH/MO/00007 confirmed. |
| G5 — QC/release | VERIFIED cấu hình + receipt UAT | Tạo 18 QCP ID12–29 (QCP00016–00033): 3 receipt, 14 MRP, 1 outgoing. QC00005–07 chờ trên S00033, QC00008–09 pass mô phỏng trên WH/IN/00003. Activity ID14 HOLD MO7: không Start/Produce trước mẫu duyệt, thu đủ, nguyên liệu đủ, QC. Gate thủ công, chưa hard constraint. |
| G6 — Delivery | VERIFIED cấu hình/liên kết | Carrier ID3 nhận cửa hàng 0 VND, ID4 Viettel Post Cần Thơ (demo) 30.000 VND, fixed/internal rate; giữ carrier cũ. S00033 sinh WH/OUT/00011 (waiting), chưa giao, không gọi API hãng. |
| G6 — Maintenance | VERIFIED cấu hình | Team ID2 Tổ Kỹ thuật – Bảo trì (user5,6,7); 4 thiết bị TN-M01–04 gắn WC4/5, category Máy in/Máy cắt/Máy cán. Request ID8–11, lịch 19/21/22/23-12 09:00–10:00, recurring 1 week cho M01/02, 1 month cho M03/04; chưa đóng giả, chưa test recurrence lần sau/corrective. |
| G7 — Analytic | VERIFIED cấu hình + UAT nháp | Tạo plan ID3 Dòng sản phẩm, ID4 Đơn hàng (optional); giữ Project Plan ID1, Khách hàng ID2. Tạo account ID16–27; distribution model ID1–10, 7 product category + 3 customer tag 100% mỗi chiều; kiểm 3 invoice line hợp lệ (mục 3). |
| G7 — Dashboard | PARTIAL | Lưu 3 bộ lọc mặc định cá nhân Sales (3 record), Purchase (2 record), CRM (6 opportunity); kiểm UI. Dashboard chuẩn Sales/Purchase đã xem với kỳ tháng hiện tại. Chưa xây dashboard riêng; nhãn USD/legacy trên dashboard Sales không dùng nghiệm thu doanh thu VND. Chưa đối soát GL có giao dịch demo posted. |
| G8 — Automation/UAT | PARTIAL | 7 activity ID9–15: 5 CRM, 1 HOLD MO, 1 invoice cần kiểm. Automation cũ tắt; rule mới/hard gate/test negative chưa làm. Happy path đã kiểm đến SO → task/MO/OUT + invoice draft, chưa thanh toán/sản xuất/giao. |

## 2. Mã chứng từ và trạng thái

- Sale hủy: S00003, S00008–S00020, S00026, S00030, S00031 (17). Purchase hủy P00001–03, MO hủy WH/MO/00006. 6 reorder rule legacy ID11–16 manual.
- S00033 (ID33): 5 hộp TP-DT01 (500 danh thiếp), 1 DV-TK01, 1 DV-VC01, khách Đại lý Minh Tâm, thuế hiện hành trong Odoo 10%, chưa sửa thuế; net 263.750, tax 26.375, total 290.125 VND. Hạn giao 22/12 15:00. Confirm 18/12 16:14. CRM ID8 Won, doanh thu dự kiến net 263.750.
- S00034: báo giá nháp 891.000 VND, Công ty TNHH Ánh Dương (Demo), dự kiến 23/12. S00035: 224.400 VND, Đại lý Minh Châu (Demo), dự kiến 23/12. Hết hiệu lực 25/12. Không gửi khách.
- S00033 → Task ID35, MO WH/MO/00007 ID7 (5 hộp, confirmed, BoM7; kế hoạch 22/12 14h), WH/OUT/00011 ID14 (waiting), Invoice ID48 draft. Không đổi thủ công state/qty. Activity HOLD 14.
- P00005 RFQ draft; P00006 confirmed (Decal Sao Mai Demo), 370 tờ decal giấy A3 và 65 m² màng cán mờ, WH/IN/00003 done lúc 16:35 18/12/2026 trước dự kiến 21/12, có note kịch bản. QC00008/09 pass mô phỏng. Bill nháp ID49, ngày 18/12, due 02/01/2027, tổng 1.661.000 VND, residual 1.661.000, not_paid. Không gửi NCC hoặc ghi sổ. P00004 purchase cũ giữ nguyên.
- Giá áp theo thuế hiện hành 10% trong hệ thống, không theo giả định 8% tại plan. Cần xác minh pháp lý/giảng viên trước chỉnh tax; không sửa toàn công ty vì đồ án.

## 3. Minh chứng kế toán phân tích

| Invoice line | Sản phẩm | Net | analytic_distribution readback |
|---|---|---:|---|
| 188 | TP-DT01 | 165.750 | 15:100%; 17,19,25:100% |
| 189 | DV-TK01 | 68.000 | 15:100%; 17,24,25:100% |
| 190 | DV-VC01 | 30.000 | 15:100%; 17,24,25:100% |

15 = Project Thiết kế mẫu in; 17 = Đại lý; 19 = Danh thiếp; 24 = Dịch vụ; 25 = S00033. 100% ở mỗi chiều, không cộng dồn các chiều thành doanh thu. Odoo đã tự kết hợp partner + product model khi tạo hóa đơn; thêm chiều SO bằng native widget, kiểm đọc lại. Chưa có analytic actual revenue vì invoice vẫn draft, chưa kiểm chi phí MO và đối soát. Invoice date/due đều 18/12. Trạng thái SO “Đã xuất hoá đơn hết” do đã tạo invoice nháp, **không đồng nghĩa đã vào sổ hoặc đã trả tiền**.

## 4. Hồ sơ thiết kế

Task 35 có mô tả quy cách, deadline, người phụ trách, timesheet 30 phút và stage Đang thiết kế. PDF:
- 02_demo_files/S00033_Mau_danh_thiep_V01.pdf: nền sáng, bản nháp.
- 02_demo_files/S00033_Mau_danh_thiep_V02.pdf: phương án tương phản đậm, bản sửa mô phỏng.
Đã render và kiểm tra 2 tài liệu. File là proof mock, không phải file in production hay bằng chứng khách thật. Chưa upload Odoo do Chrome yêu cầu extension Allow access to file URLs. Người dùng đã được hướng dẫn bật; không tự đổi setting bảo mật.

## 5. Nhân sự và dữ liệu lịch sử

5 nhân viên: Cao Thái Bảo—Chủ doanh nghiệp; Vũ Lê Minh Anh—Kinh doanh CSKH; Châu Hải Hàm—Designer; Võ Minh Quân—Kho/Mua hàng; Mai Thị Hoài Linh—Kế toán. 8 mock employee (Demo) ID6–13: Nguyễn Minh Khang, Trần Thanh Vy, Lê Hoàng Phúc, Phạm Quốc Huy, Nguyễn Tuấn Kiệt, Vũ Thị Ngọc Hân, Trần Gia Bảo, Lê Đức Anh. Không tạo thêm user, không cung cấp liên hệ riêng. Cấp Sản xuất/Administrator cho Võ Minh Quân đã được phê duyệt; Quality/Administrator được cấp sau khi người dùng đồng ý, chỉ phạm vi người dùng này.

Giữ nguyên S00024 (invoice posted, cần đối chiếu số invoice), S00025 cancel với INV/2026/00007 posted/in_payment; S00022 cancel nhưng WH/OUT/00004 done; MO00001–02 done, MO00003–05 confirmed; P00004 purchase. Không sửa trạng thái/ngày/số lượng posted/done. Không xóa chứng từ, không restore sequence, không hủy giao dịch cũ có liên kết. Số chứng từ nhảy qua mã đã dùng là đúng Odoo.

## 6. Các việc tiếp theo theo dependency

1. **Chờ user:** bật Chrome extension Allow access to file URLs để upload V01 và V02; giữ tài liệu nội bộ; mô phỏng vòng duyệt/đổi mẫu có ghi rõ giả lập, không gửi ngoài. Nếu không bật, tải thủ công hai PDF đã cung cấp. Chưa chuyển task Đã duyệt khi thiếu minh chứng.
2. **Hoàn tất cấu hình Quality:** cấp quyền chính người dùng; 18 QCP mới giới hạn đúng SKU/công đoạn, giữ 10 QCP legacy. 3 check đợi trên S00033. Test tiếp QC fail/alert/rework sau khi có kịch bản và gate. 
3. **HOLD theo lựa chọn sau cùng của user:** hai câu trả lời về thanh toán mâu thuẫn; lựa chọn mới nhất là chỉ tạo nháp, không ghi sổ/thu tiền. Giữ invoice ID48 draft và không release MO/Delivery. Chỉ khi user xác nhận lại, thực hiện ghi sổ và register khoản thu mô phỏng, không phát hành e-invoice/gửi khách/chuyển tiền, kiểm residual=0 và Paid (In Payment không mặc nhiên Paid). 
4. Rà vật tư cho MO00007, reserve; chỉ release sau các điều kiện 1–3. Chạy 3 WO đúng tuyến, QC pass/fail có kết quả demo, theo dõi tiêu hao/scrap; Mark Done qua giao diện, kiểm stock và cost, giao WH/OUT/00011 sau QC. 
5. Purchase UAT happy path đến bill nháp PASS: P00006, WH/IN/00003, QC00008/09, bill ID49. Tiếp tục test thiếu/partial/return trong kịch bản riêng, không phát sinh bút toán ngoài phê duyệt.
6. Thiết lập automation mới đúng mục 8 theo khả năng Odoo, chạy thử scope trên dataset mới, không gửi ngoại tuyến/auto cancel. Hard gate approval chỉ khi đã kiểm mọi đường bypass; hiện mới soft gate bằng note/activity.
7. Báo cáo/dashboard, KPI phân tích chi phí thực (không cộng trùng), bảo trì corrective/recurrent, UAT ngoại lệ, ảnh minh chứng và runbook 10 phút. Đối soát mọi trạng thái, kiểm phạm vi quyền và policy dữ liệu. 
8. Tiêu chí nghiệm thu: chỉ đánh dấu complete sau thực thi và đọc lại trạng thái. Không tuyên bố hoàn tất toàn đồ án lúc này.

## 7. Giới hạn công cụ và quyết định

- Odoo MCP từng trả HTTP 429 ở checkpoint trước; giữ snapshot, tiếp tục lúc khả dụng. Connector JSON không hỗ trợ analytic_distribution dạng object; dùng giao diện chuẩn để lập 10 rule và chứng minh readback đúng.
- Route Manufacture có rule id5 nhưng route không chọn trực tiếp trên product (link bị từ chối); gắn MTO, BoM thực tế tạo MO thành công nên không cố sửa route toàn kho.
- Bộ lọc tháng này là **cá nhân** và động theo tháng; nếu demo qua tháng khác, bỏ lọc hoặc chọn kỳ 12/2026. Hiển thị 3 record mới ngày 18/12/2026. Không tạo bộ mã chứng từ riêng.
- Hiện không thay đổi tax, journal, pháp nhân, dữ liệu posted/done. Hóa đơn nháp và giao dịch nội bộ demo được ghi chú rõ. Không gửi mail, e-invoice hay dùng API vận chuyển thật.

## 8. Chi tiết kiểm thử QC và mua hàng

- 18 QCP mới QCP00016–QCP00033, ID12–29. Receipt 12 giấy/decal (7 SKU), 13 mực/màng/nhũ (7 SKU), 14 bao bì (3 SKU); outgoing 15 (7 FG). ID16–29: mỗi FG một QC sau in (operation ID9/12/15/18/21/24/27), một QC sau gia công (10/13/16/19/22/25/28). Tất cả Pass-Fail, tần suất all, company 1. Giữ 10 QCP cũ.
- S00033 tạo trước QCP, nên bổ sung 3 check pending đúng quan hệ: QC00005—MO7/WO9/QCP00020; QC00006—MO7/WO10/QCP00021; QC00007—OUT14/QCP00019. Readback quality_state none. MO7 confirmed, reserved assigned, WO9 ready, WO10/11 blocked; không bấm Start. OUT14 waiting, vẫn HOLD.
- Purchase P00006: native confirm, arrival confirmation tắt; WH/IN/00003 auto created và auto sinh QC00008 (decal) và QC00009 (màng). Ghi note rõ giả định UAT không phải đo kiểm thực tế, xử lý Pass qua wizard native, Validate receipt. Readback PO purchase, Fully Received, Quality Rate 100% giả lập; quant VT-DC01 400 tờ (30 + 370), VT-MN02 80 m² (15 + 65). Không có gửi RFQ/PO thật.
- Bill ID49 tạo từ Accounting → Vendor Bills → Auto-Complete P00006. Hai dòng đúng PO/receipt; net 1.510.000, VAT hệ thống 151.000, total 1.661.000; ngày hóa đơn 18/12, due 02/01/2027. Tham chiếu “DEMO – hồ sơ P00006 (không phải hóa đơn NCC thật)”, không đặt mã chứng từ tùy chỉnh, state draft/not_paid. Chưa post hoặc thanh toán; PO invoice_status invoiced không có nghĩa đã hạch toán.

## 9. Chuẩn bị giao diện trình diễn

- Favorite cá nhân mặc định (không dùng chung, không xóa lịch sử): “Demo – Chứng từ tháng này (không hủy)” trong Bán hàng (3 dòng S00033–35); “Demo – Mua hàng tháng này (không hủy)” (2 dòng P00005 RFQ, P00006 purchase); “Demo – Cơ hội CRM tháng này” (đủ 6 card, Won S00033, 5 card đang mở). Filter tháng này là động, bỏ filter/chọn kỳ 12/2026 nếu trình diễn sau kỳ này.
- Dashboard native hiện có: Sales, CRM, Accounting, Logistics, Purchase, MRP, Project, Timesheets. Chọn kỳ “Từ đầu tháng đến nay” ở Sales/Purchase; Sales thể hiện 2 báo giá, 1 đơn, nhưng nhãn currency USD và dữ liệu legacy ở một số tile, **không sử dụng số Doanh thu dashboard mặc định để kết luận**. Dùng danh sách chứng từ VND/readback và net theo invoice draft. Dashboard riêng tổng hợp KPI, sửa formula và currency chưa làm; không đổi dashboard chia sẻ cũ.
- Hai PDF V01/V02 đã lưu Thư viện, sẵn để upload vào task 35 khi Chrome cho phép, chưa upload Odoo. Không share khách. 
- Kịch bản demo giữa kỳ hiện khả thi (8–10 phút): CRM 1 phút, báo giá/đơn và liên kết 2 phút, project + timesheet + bản mẫu 1 phút, kho/replenishment 1 phút, PO→receive QC→bill nháp 2 phút, BoM/MO/QC pending/OUT hold 1 phút, bảo trì/analytics 1 phút. Nhấn mạnh S00033 HOLD vì invoice chưa được ghi sổ/thanh toán và chưa approval, không diễn rằng đã giao thành phẩm.


## 10. Checkpoint 22/12/2026 – chuẩn bị bảo vệ 30/12

**Phạm vi Odoo Education company 1; mô phỏng học tập.** Phần 9 ghi nhận tình trạng cũ tại thời điểm thực hiện; checkpoint này và báo cáo tổng hợp cập nhật trạng thái S00033 hiện tại (Done/Paid), không dùng kết luận cũ là chưa thanh toán.

- Đã tạo project nội bộ #13 (22–30/12), 4 stage New/In Progress/Done/Cancelled; task #42–56 New, 3 task mỗi người. 15 activity #32–46 mới và 20 activity cũ điều phối lại, kiểm đọc lại tổng 35 activity mở, 7/người, đến hạn 23–26/12. Giữ nguyên 5 activity legacy. Activity và feedback thật do người sở hữu thực hiện, không giả mạo Chatter.
- Đã cập nhật mô tả task 36–41: lý do HOLD và ngày review 23/24/12, giữ hạn nghiệp vụ gốc, stage/state và timesheet. 
- S00033 đã Done/Paid: INV/2026/00011 (move48) 263.750 trước thuế, VAT 26.375, phải thu 290.125; payment PAY00010 và CSH1/2026/00001 (move50) thu đúng 290.125, residual 0. Raw moves132–137 = 57.500, finished move138 +95.835 (5 hộp × 19.167 standard), OUT11 move130 −95.835; periodic valuation, chưa khẳng định giá vốn thực/posted 6320. 
- P00006 receipt đạt, nhập 370 tờ decal + 65m² màng; bill ID49 Draft 1.661.000; P00005 QC Fail, 800 tờ chưa nhập kho. Không post/validate thêm.
- Rule 8 active chỉ chạy trên project 12/stage88; project 13 không kích hoạt rule. 6 maintenance request New chưa đánh dấu xử lý xong. 5 account company hiện hành ID1, Quân có thêm ID2; negative test quyền chưa chạy.
- PDF V01/V02 có sẵn, Chrome file upload bị chặn bởi permission extension; chưa gắn Odoo task35. 
- Snapshot live: `00_context/checkpoint_2026-12-22.json`; phân công: `../../03_Ke_hoach_va_phan_cong/Ke_hoach_hoan_thien_30-12.md`; UAT: `../../05_Bao_cao/Bien_ban_UAT_22-12_va_Demo_30-12.md`.
