# Biên bản đối soát UAT và kịch bản demo 30/12/2026

**Ngày kiểm tra:** 22/12/2026 · Odoo Education, company 1 · Dữ liệu UAT phục vụ môn học, không phải giao dịch kinh doanh thật.  
**Căn cứ:** hồ sơ triển khai 18/12 và đọc lại chứng từ, nhật ký hệ thống và phân công ngày 22/12. PASS chỉ trong phạm vi test minh chứng; PARTIAL không phải đạt toàn bộ tiêu chí.

## 1. UAT01–15

| ID | Kịch bản | Kết quả 22/12 | Minh chứng/điều kiện còn thiếu | Người phụ trách |
|---|---|---|---|---|
| UAT01 | Đơn chuẩn xuyên suốt | PASS | S00033: thiết kế task35 Done; MO00007 Done; OUT11 Done 5 hộp; invoice INV/2026/00011 Paid (residual 0); PDF riêng chưa gắn record | Cả nhóm |
| UAT02 | Giá theo nhóm khách, ngưỡng, giá sàn | PARTIAL | S00033 giảm 15%, S00048/49: 9×39.000 = 10×39.000×90% = 351.000; kiểm thêm nhóm khách còn lại/giá sàn | Minh Anh (#46) |
| UAT03 | Duyệt phiên bản và đổi V03 | PARTIAL | V01/V02 mô phỏng ở task35; chưa có attachment trực tiếp, test reset V03 chưa chạy | Hải Hàm (#48–49) |
| UAT04 | 0%, 50%, 100%; xác minh thanh toán | PARTIAL | S00033 thu đủ 290.125; 6 MO HOLD; nhánh 50%/in_payment, hard gate chưa được kiểm đầy đủ | Hoài Linh (#54) |
| UAT05 | Quá hạn, hủy trước in, refund | NOT RUN | Không tự bấm hủy/refund trên dữ liệu chính; test bộ riêng nếu được phê duyệt | Hoài Linh / Bảo |
| UAT06 | Thiếu NVL, replenishment/PO | PARTIAL | MO thiếu vật liệu, 17 ngưỡng Manual; P00006 nhập đạt 370 tờ decal, 65 m² màng; bill nháp; chưa chứng minh resume toàn nhánh | Bảo (#43) |
| UAT07 | NCC giao sai/thiếu | PARTIAL | P00005 QC00028 Fail, QA00004, receipt chưa Done; không nhập 800 tờ; thiếu/partial/return và bill nhận thiếu chưa nghiệm thu | Bảo (#43) |
| UAT08 | Hỏng, reprint, scrap/actual | NOT RUN | MO7 chuẩn có đối soát raw/FG; ngoại lệ scrap/reprint chưa chạy; không chế tác vết sản xuất | Minh Quân (#51) |
| UAT09 | Pickup, ship, partial delivery | PARTIAL | S00033 giao đủ 5 hộp, phí ship 30.000; pickup/partial/backorder và notification một lần chưa đủ bằng chứng | Minh Quân (#52), Minh Anh |
| UAT10 | Lỗi sau giao / return | NOT RUN | Chưa test return/credit note cho ca riêng | Minh Anh / Minh Quân |
| UAT11 | Maintenance corrective/recurring | PARTIAL | 6 request New (4 preventive, 2 corrective); chưa xác nhận đóng/recurrent, không đánh dấu sửa xong giả | Minh Quân (#52) |
| UAT12 | P&L/kho/analytic | PARTIAL | Đã kiểm 11 dòng ledger, stock move thực tế và residual, valuation periodic; chưa khóa sổ, chưa kiểm full P&L/analytic và giá vốn thực | Hoài Linh (#55–56) |
| UAT13 | Phân quyền/portal | NOT RUN | Đọc membership 5 người được phép; chưa test bằng từng account, không đổi quyền tự ý | Bảo (#44) |
| UAT14 | Automation chạy lặp | PARTIAL | Rule 8 active, project 12, stage88, action1341; không tác động project 13; chưa kiểm tình huống chuyển stage lặp/duplicate | Bảo / Hải Hàm |
| UAT15 | Cross-company | PARTIAL | 5 user company hiện tại ID1; Quân có thêm company2, 4 người chỉ company1; chưa chạy negative test bằng từng account | Bảo (#44) |

Tổng hợp: 1 PASS phạm vi luồng chuẩn; 10 PARTIAL; 4 NOT RUN. Không tuyên bố 15/15 PASS. Các ca ngoại lệ có thể trình bày thiết kế xử lý và trạng thái hiện tại; chỉ đánh dấu PASS khi đã có kiểm thử thật.

## 2. Đối soát số liệu S00033

| Khoản | Bằng chứng đọc từ Odoo | Giá trị (đ) |
|---|---|---:|
| 5 hộp danh thiếp | 5 × 39.000 × 85% | 165.750 |
| Thiết kế | 80.000 × 85% | 68.000 |
| Giao hàng | Không giảm | 30.000 |
| Doanh thu trước thuế của invoice | 5110 | 263.750 |
| VAT mô phỏng | 33311 | 26.375 |
| Phải thu | 1311, invoice ID48 | 290.125 |
| Tiền thu | 1110, CSH1/2026/00001 ID50 / PAY00010 | 290.125 |
| Phải thu còn lại | 1311, reconciled | 0 |
| Giấy Couche 300gsm | Stock move132–137: 25 tờ | 25.000 |
| 4 loại mực | 10 ml mỗi loại, 5.000 đ/loại | 20.000 |
| Hộp đóng gói | 5 hộp | 12.500 |
| Tổng giá trị nguyên vật liệu đã xuất | 6 raw moves | 57.500 |
| Thành phẩm nhập kho | Move138, 5 × 19.167 standard | 95.835 |
| Thành phẩm giao khách | Move130, 5 hộp | 95.835 |
| Giá trị giờ công thiết kế | 0,5 h × 80.000 | 40.000 |

**Định giá:** 38.335 đ chênh giữa standard FG và nguyên vật liệu không được suy diễn là nhân công/chi phí chung thực tế. Category đang periodic, standard; chưa có dòng 6320 posted của S00033 trong phạm vi đối soát. Không lấy 263.750 trừ một số chi phí mô phỏng để kết luận lợi nhuận. 
**P00006:** 370 tờ decal = 925.000 và 65m² màng = 585.000, nhập đạt, tổng 1.510.000 trước thuế; VAT 151.000, bill ID49 tổng 1.661.000 ở Draft, chưa ghi sổ/chi tiền. P00005 giữ QC Fail, không ghi nhận nhập hàng đạt.

## 3. Kịch bản demo 5 người (đề xuất 10 phút, tập lại theo thời lượng thầy cho)

| Người | Thời lượng | Màn hình và thao tác an toàn | Câu hỏi chốt |
|---|---:|---|---|
| Cao Thái Bảo | 2 phút | Giới thiệu AS-IS/TO-BE; P00005 QC Fail, P00006 QC Pass, manual replenishment; project 13 | Vì sao cần ERP, thiếu NVL xử lý thế nào? |
| Vũ Lê Minh Anh | 2 phút | CRM/Sales, S00033; S00048/49, các ngưỡng giá; mở Chatter có activity | Báo giá khác Sales Order và doanh thu thế nào? |
| Châu Hải Hàm | 2 phút | Task35 V01/V02, timesheet 0,5h; task36–41 giữ HOLD; đúng file phiên bản | Duyệt mẫu/đổi file sau duyệt xử lý sao? |
| Võ Minh Quân | 2 phút | MO00007, BoM, 3 WO, QC; OUT11 Done; MO HOLD tồn thiếu; maintenance | MTO/Job Shop và điều kiện release khác nhau ra sao? |
| Mai Thị Hoài Linh | 2 phút | INV/2026/00011, PAY00010 residual 0; bill ID49 Draft; KPI/chú ý định giá periodic | Vì sao tổng SO không phải doanh thu, không thể công bố P&L hoàn tất? |

**Quy tắc demo:** không Validate lại, không Post bill nháp, không đổi số tiền đã đối chiếu; chỉ drill-down. Khi thầy yêu cầu thao tác, sử dụng case mô phỏng độc lập, đúng quyền. 
**Chatter:** 35 hoạt động được cân bằng bảy/người, không phải 35 thao tác đã hoàn thành. Mỗi thành viên trực tiếp làm và ghi feedback; hệ thống để lại vết người thực hiện thật. 

## 4. Điểm chốt trước báo cáo

- 2 PDF V01/V02 đã có trong thư mục `04_Trien_khai_Odoo/Odoo_Execution/02_demo_files`; cần attach đúng Task 35, mở thử bằng account thành viên. Hiện upload bị chặn bởi quyền truy cập file cục bộ của extension; chưa được coi là hoàn tất.
- Project13: [15 task mới](https://edu-uit-is336r11-2.odoo.com/odoo/project.project/13); 35 activity trên chứng từ; 6 task thiết kế mở đã bổ sung checkpoint 22/12 nhưng giữ hạn gốc.
- Chốt BPMN TO-BE so với thực nghiệm: MTO sinh MO sớm hơn release, soft gate thủ công; rule chỉ tạo activity đúng scope; reorder Manual; không khẳng định tự gửi khách; cấu hình valuation periodic; maintenance mới chưa xác minh định kỳ.
- Quyền/backup/restore, P&L đầy đủ, hard gate và các test NOT RUN cần người phụ trách xác nhận. Không che bằng cách tạo log giả hoặc thay số.

Nguồn dữ liệu trực tiếp: `../04_Trien_khai_Odoo/Odoo_Execution/00_context/checkpoint_2026-12-22.json`. Kế hoạch và activity: `../03_Ke_hoach_va_phan_cong/Ke_hoach_hoan_thien_30-12.md`.
