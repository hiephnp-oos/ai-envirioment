# EngTools v1.0 · Hình thức biểu đồ và chẩn đoán F10 · HOLD

- Biểu đồ vẫn là chart native của Excel. Không đổi ribbon, không thêm engine hay thư viện.
- Control chart (I-MR, Xbar, p, np, c, u): nhãn CL, UCL, LCL kèm giá trị ở cuối đường, thay cho chú giải. Điểm dữ liệu hình tròn.
- Histogram: cột xanh dịu viền trắng, đường LSL/USL/target/mean có nhãn.
- Chung: khung mảnh, lưới nhạt hơn, tiêu đề canh trái, bảng màu thống nhất.
- Nếu Excel từ chối một thuộc tính làm đẹp, báo cáo vẫn được tạo (mốc `polish-skipped`).
- F10 (lỗi 1004): CHƯA sửa. Thông báo lỗi nay ghi bước gây lỗi, dạng `[BuildLive <bước>]`.
- Chưa build/test trên Excel.

# EngTools v1.0 · Ribbon 5 tab · HOLD

- 4 tab phụ chia nhóm nhỏ, có dropdown More; đủ 163 công cụ (bổ sung 17 công cụ trước đây chỉ có ở tab chính).
- Menu ở tab chính và menu Settings có tiêu đề mục con.
- Tên tab giữ tiếng Anh ở mọi ngôn ngữ.
- ButtonLabel nhân đôi ký tự & để Excel hiển thị đúng.
- Icon lấy từ PNG16/PNG32 sẵn có, không tạo mới.
- Số ánh xạ tooltip: 360 -> 377.
- Bộ test dữ liệu lớn: 151 ca (thêm F10-30/100/101); Run-EngTools-Tests.cmd full chạy cả hai bộ.
- Retest-Failed.cmd: build nếu cần, chỉ chạy lại các ca lỗi.
- Load example dùng bộ dữ liệu lớn cho 114/122 công cụ.
- Tooltip ribbon: tiếng Anh đậm (ký tự Unicode), tiếng Việt/Trung chữ thường, tách khối.
- Help: ví dụ Gage R&R có %GRR; tách gợi ý Shift khỏi mục đích; kết quả riêng cho từng công cụ; nhãn trên cột.
- H04: thêm ô vấn đề, thiết lập in 1 trang ngang. Trục histogram 0.000.
- F10 (lỗi 1004 với 125 số đọc): CHƯA sửa, thêm ca khoanh vùng.
- Chưa build/test trên Excel.

# EngTools v1.0 · RC2 · HOLD

Ứng viên nguồn dành cho kiểm chứng Excel Microsoft 365 x64. Chưa có XLAM mới, bản biên dịch VBE, quan sát chuột thật hoặc quyết định phát hành. Xem [hướng dẫn chạy](docs/rc2/Windows.md), [bảo mật](docs/rc2/Security.md), [kế hoạch delta](docs/rc2/Selection.json) và [thay đổi từng tệp](docs/rc2/Diff.csv).

## InspectionSmoke · XLSX · 2f42ba98f6e3

Revision `2f42ba98f6e3cbf3733f21246f23e64224ea2102b65c6e40e4beffa42d051f64`. Log Windows `dist/build-22883-15314.log` của fa4dba0bd8c2 ghi nhận Excel 16.0 build 20625.0, DPI 96. VBE, FormSmoke và AnalysisSmoke đã qua ở lượt dấu chấm. InspectionSmoke dừng tại SaveGenerated với Unexpected export names. Log cũ không ghi tên hoặc giai đoạn kiểm tra.

ChartPages gán PageSetup.PrintArea, tạo tên cục bộ Print_Area trong báo cáo. XLSX độc lập phải không có tên định nghĩa. Render chuyển tùy chọn standaloneXlsx cho ChartPages để bỏ riêng thao tác tạo vùng in khi xuất báo cáo độc lập. Giữ thiết lập in mặc định ở các đường khác. Không xóa hay cho phép tên có sẵn. Giữ cả hai kiểm tra Names.Count = 0 trước khi lưu và sau khi mở lại, bổ sung giai đoạn và số lượng khi lỗi. Builder kiểm tra thêm definedName trong xl/workbook.xml trước khi mở báo cáo để kiểm tra kết quả, biểu đồ và chuỗi an toàn.

Kiểm tra portable dùng cặp XLSX có cùng biểu đồ, chỉ khác vùng in. Tệp không có tên được chấp nhận, tệp có _xlnm.Print_Area bị từ chối. Kiểm thử âm bao gồm cả Print_Titles và tên tùy ý bị ẩn. Không thêm thư viện cho bộ cài. Xem [kết quả](docs/rc2/Portable.txt). Chưa có bằng chứng Windows cho revision mới. Giải nén sạch và chạy Build-EngTools.cmd. Chỉ chạy Run-EngTools-Tests.cmd delta sau BUILD PASSED và đối chiếu SHA-256 XLAM theo [hướng dẫn](docs/rc2/Windows.md).

## Sửa độ đậm chữ trong Help · fa4dba0bd8c2

Revision `fa4dba0bd8c2af662550d6d3adb504f2abbca610c51e5aea200cbf1ddae4b5ab`. Log Windows `dist/build-22053-4963.log` của 8636c78e42a6 ghi nhận Excel 16.0 build 20625.0, DPI 96, VBE compile completed. A13 được chọn đúng ở VN và ZH. Cả hai lượt đều trả về Bold=True cho QuickEN và QuickENLocal dù yêu cầu False. TitleEN và BeforePanel đúng là đậm.

ToolFinder.AddText trước đây đặt Bold trên phông sẵn có trước khi gán nội dung và đo kích thước. Log không cho biết chính xác thời điểm MSForms đổi trạng thái phông. Mỗi nhãn động nay nhận một StdFont riêng của OLE Automation sẵn có, sau Caption và trước AutoSize. Dùng Segoe UI với Weight 400 cho chữ thường và 700 cho phần nhấn đậm, giữ cỡ chữ cũ và kiểm tra lại Weight sau khi đo. Thay đổi áp dụng cho đường dựng nhãn chung của 146 công cụ.

FormSmoke giữ kiểm tra Bold và nội dung của các nhãn gốc. Kiểm tra thêm Purpose, Input và Output ở cả dòng tiếng Anh và dòng dịch cho A13. Nếu độ đậm sai, log ghi thêm tên phông, cỡ chữ và Weight. Không thay đổi dữ liệu Help, Ribbon, điều kiện chặn build, bảo mật hoặc đối chiếu số.

Xem [kiểm thử portable](docs/rc2/Portable.txt). Chưa xác nhận VBE, MSForms hoặc hiển thị thực tế trên revision mới. Giữ HOLD. Giải nén sạch, chạy Build-EngTools.cmd, chỉ chạy Run-EngTools-Tests.cmd delta sau BUILD PASSED và đối chiếu SHA-256 XLAM theo [hướng dẫn](docs/rc2/Windows.md).

## FormSmoke · kiểm tra Help trên VN và ZH

Revision `8636c78e42a6f4a79838669832888c030e47ae61c85fbd62ba72d335f9560ea6`. Log `dist/build-11241-3037.log` từ 5283072c4959 ghi nhận VBE đã biên dịch trên Excel 16.0 build 20625.0. FormSmoke dừng tại điều kiện gộp Bilingual Help. Log không có giá trị của năm điều kiện nên chưa xác định được thuộc tính sai trên Windows. Không thay đổi cách dựng nhãn khi chưa có bằng chứng.

- Mỗi lượt mở ToolFinder riêng, khởi tạo ngôn ngữ đối diện rồi dùng CheckViewport đổi một lần dưới testLayout. Không lưu tùy chọn. Sau khi tìm A13 và dựng cả hai khung, kiểm tra SelectedID, LanguageBox.Value, sự có mặt và Caption của từng nhãn. QuickEN và QuickENLocal phải thường, TitleEN và BeforePanel phải đậm. Đọc Font.Bold bằng CBool. Đối chiếu Catalog, HelpA13 và PreviewInput của ExplorerLabels cho ví dụ input-result.
- Tách kiểm tra Settings, RunForm, danh mục, tìm kiếm, cuộn, lựa chọn, ví dụ 0.75 và trạng thái rỗng. Thu thập lỗi độc lập, giữ điều kiện dừng build. Log lỗi có tên, expected/actual, thông số của hai lượt, revision, Excel và DPI nếu có. ValidationBounds và CheckCompact tiếp tục kiểm tra hai bố cục trong runner.
- Xem [kiểm thử portable](docs/rc2/Portable.txt). Chưa chạy Windows cho bản mới. Giải nén sạch, chạy Build-EngTools.cmd. Nếu lỗi, giữ nguyên log đầy đủ để đối chiếu. Chỉ chạy delta sau BUILD PASSED và xác minh XLAM theo [hướng dẫn](docs/rc2/Windows.md). Trạng thái HOLD.

## Sửa lỗi biên dịch từ c6c737970b25

Revision `5283072c4959bc98dea94c28b76841dd0a5d2ac08ea4c80c1b02949fb3f32546`. Log `dist/build-8495-7596.log` của bản trước ghi nhận VBE dừng ở InputData dòng 113. Hai dòng 113 và 121 trong CollectFiles đã dùng Call Require tường minh. Giữ nguyên mặt nạ 1024, phép so sánh và thông báo từ chối liên kết thư mục và tệp. Đây là hai dòng VBA duy nhất thay đổi.

Preflight kiểm tra cú pháp Require có nhóm trong ngoặc theo sau bởi phép so sánh. Kiểm thử hồi quy bao gồm hai dòng cũ, dạng Then, các trường hợp hợp lệ và sự hiện diện của cả hai chốt bảo vệ. Xem [kết quả portable](docs/rc2/Portable.txt). Chưa chạy VBE hoặc Excel trên revision này. Giữ nguyên các điều kiện nghiệm thu RC2.

## Căn cứ

Đã đối chiếu SHA-256 của ZIP nguồn, từng tệp theo manifest, hai tệp ToolFinder, XLAM thật, hai ZIP kết quả và CRC. BUILD.json ghi revision mới và các hash đầu vào. Bộ thiết kế ở docs/rc2/design, thống kê cũ ở History.json. QA trước có 108 PASS, 3 FAIL, 12 BLOCKED, 315 NOT RUN. Full trước có 424 PASS, 2 FAIL, 12 BLOCKED. Cả hai đạt 16/16 benchmark trên cùng XLAM f73bfb131e00. Mọi kết quả Windows của ứng viên mới đều là NOT RUN.

[Khôi phục ứng viên 098e68ca6ce0](private-link-removed) bằng cách giải nén riêng. Giữ bản cũ, hai ZIP kết quả, logs và thư mục dist của từng lần. Không trộn revision. Các tài liệu trong docs/rc và các kết quả QA cũ chỉ dùng tra cứu lịch sử.

## Đối chiếu 15 ca

CaseTriage.csv trong design/RC2 giữ đầy đủ tiêu chí và quan sát cũ. Các mục sau mô tả mã đã thay đổi và bằng chứng cần thu. Chưa có ca nào được công nhận đạt trên Excel mới.

| Ca | Thay đổi và điều kiện xác nhận |
|---|---|
| C01-functional | Bộ kiểm tra lấy cột đầu, chiều rộng vùng chọn và duy nhất một bộ tiêu đề trên bản có Run. Kiểm tra B3, công thức lệch, dòng tổng, spill và nguồn lệch cột. Giữ thuật toán phát hiện. |
| C07-functional | SheetAudit.RowOrigin đánh giá tiêu chí số đơn giản theo dòng và giữ đồng thời lỗi dòng và cột. Bộ lọc phức tạp chưa chứng minh được nguồn ẩn sẽ trả Unknown. Kiểm tra cả ô trống, hai tab ẩn, 6 ô và 10 phát hiện. |
| E15-functional | Thêm cảnh báo liên kết tại đầu thẻ, giữ vị trí cũ và oracle. Kiểm tra thiếu mẫu, tín hiệu, kết luận và PDF. Giới hạn đảo ngược vẫn bị từ chối trước khi tạo sheet. Do đó không có PDF cho đầu vào sai giới hạn. Cần chủ sở hữu xác nhận cách xử lý xung đột này. |
| B10-functional | Đếm hai PDF, trang và token, so PageSetup, sentinel, lỗi commit và dọn thư mục. Xem bản in thật. |
| G01-functional | Kiểm tra cùng dữ liệu với SciPy cho paired và Welch, gồm chênh lệch, t, df, p, CI 95%, giả định và hủy. Chứng kiến nút thật. |
| H04-functional | So ID, khung, kích thước nhãn dài, vẽ lại và hình ngoài phạm vi trên bản sao. Cần ảnh hai ngôn ngữ. |
| I01-functional | Kiểm tra từng tùy chọn lưu, tệp cũ, nội dung nhạy cảm và mở lại trong tiến trình Excel riêng. |
| I05-functional | Ghim H09 và A04 qua sự kiện nút, nạp lại bằng PID khác, kiểm tra VN/ZH, phạm vi và ID. |
| I06-functional | Thực thi D01, D08, D01 rồi D02 bị từ chối. Kiểm tra đúng thứ tự, không lưu trùng và đọc lại từ hồ sơ cô lập. |
| I11-repeat | Giữ ca sửa dữ liệu. Thêm kiểm tra tham chiếu, sở hữu, định dạng, sheet khác và hai lần xác nhận thật trên workbook dùng một lần. Không tự bấm Yes. |
| I13-functional | Dùng báo cáo E15 có công thức và biểu đồ. So số, định dạng mẫu, ảnh biểu đồ và các phần OPC sau khi đóng nguồn và add-in rồi mở bằng Excel mới. Biểu đồ xuất dưới dạng ảnh tĩnh như hợp đồng cũ. Phần sao định dạng chi tiết giới hạn ở 100.000 ô. Cần xem ảnh thật. |
| I13-repeat | ValidationAction đi thẳng qua PickFolder dùng thư mục kiểm thử. Tránh Hide form chưa hiển thị, ghi trạng thái form và focus trước/sau, bắt buộc hai PID với ba lần mỗi PID, hai dấu thập phân. Nguyên nhân lỗi Forms.Form.1 trước đây chưa được chứng minh. |
| I14-functional | Xuất vùng báo cáo liên kết có cảnh báo và biểu đồ, kiểm tra một trang, nội dung, PageSetup và không ghi đè. Cần so preview với PDF. |
| I17-functional | Kiểm tra Help hai ngôn ngữ, 122 loader thật và 48 dòng cho 24 đường nhập tay. Tái dùng fixture từng công cụ. I17 tự đối chiếu kết quả loader để tránh đệ quy. Các ca từ chối an toàn cần đối chiếu thêm thao tác thành công. |
| I17-repeat | Chạy lại các luồng với dấu thập phân khác, giữ bằng chứng riêng. Kiểm tra chéo I11 dương và I13 mở lại. Không tự quy đổi quan sát thiếu thành PASS. |

## Giao diện và kiểm thử

Catalog đọc đúng OutputUX.json cho 16 direct, 27 data, 18 audit, 79 analysis và 6 file. Giữ 146 ID, Ribbon 5 tab, 343 tooltip, 438 seed, bộ tính JS và dữ liệu Help V3. Dùng chuỗi đã duyệt qua Tr, vùng trống trên bản làm việc, liên kết nội bộ về đầu vào, phân biệt báo cáo động và tĩnh, giữ vùng gốc và các công thức. B13 vẫn chỉ dọn bản sao. Các lệnh trực tiếp giữ lựa chọn. Đã thêm lựa chọn có tên rõ ràng và khôi phục StatusBar. Thử UI-13 để xác nhận vị trí, độ đọc được và số liệu từng kiểu trên Excel.

ToolFinder giữ các ID điều khiển, thêm mép danh sách, khung etched, tiêu đề cố định, chữ thường cho phần thân, đo chuỗi và rút gọn có tooltip, chuyển ngăn khi hẹp, tách cuộn khỏi chọn. UI-07 và UI-08 **BLOCKED**. Chưa chứng minh được phân phối sự kiện con lăn an toàn. Không thêm hook, mã máy, DLL hoặc OCX. Không thay thế kiểm tra vật lý bằng sự kiện Scroll. Nếu hệ thống không hỗ trợ sẵn, chủ sở hữu cần quyết định hướng xử lý trước khi phát hành.

[Portable](docs/rc2/Portable.txt) và [111 ca feature](docs/rc2/Features.json) ghi kết quả trên Linux. Các bộ test chồng lấn. Không cộng thành số ca Windows. Các phép thử mô phỏng, kiểm tra mã và mẫu hình học không xác nhận hiển thị thực tế. Sau giải nén, dùng python tools/repack_rc.py để tái tạo ZIP khi chưa có tệp đích.
