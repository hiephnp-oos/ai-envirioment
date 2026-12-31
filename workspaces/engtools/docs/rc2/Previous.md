# EngTools v1.0 · Ứng viên kiểm chứng Windows

**HOLD.** Đây là bộ nguồn có thể build ngoại tuyến. Chưa có XLAM mới, hash nhị phân mới hoặc kết quả chạy Excel của bản này. Xem [hướng dẫn Windows](docs/rc/Windows.md), [41 ca cần đối chiếu](docs/rc/Cases-41.csv) và [danh sách tệp thay đổi](docs/rc/Diff.csv).

## Nhận dạng và phạm vi

- Revision nguồn là SHA-256 của danh mục mã, công cụ, kiểm thử, runtime và template, ghi đầy đủ trong BUILD.json. Đây là định danh nội dung của bản xuất từ Drive. SHA256SUMS.txt ở gốc bao phủ từng tệp khác trong ZIP. Diff.csv so sánh tệp nguồn và tài liệu, loại chính nó và hai manifest gốc.
- Nguồn gốc c3cc47bb7b377ff3fc136358aa5c652cc08f7b3d. ZIP bdda0c54e9b25f59228cc2b300a25dad6642147a8e16dcd999f941ad3bec8a3b. Đã so manifest của thư mục và ZIP, kiểm tra đủ checksum, CRC và hash XLAM thực tế 4063d6441d6877c0c15ff9ace01829841df2b3f2c7b9a62676edd08f70b2a44c. Có thể [khôi phục ZIP cũ](private-link-removed) vào thư mục riêng. Giữ dist và bằng chứng cũ tách biệt.
- [Windows 20261219_084921_874649](private-link-removed) thuộc bản cũ. 397 PASS, 0 FAIL, 41 BLOCKED và 16/16 benchmark. B13-functional đã đạt ở lần này. Danh sách qa cũ vẫn bao gồm B13 để kiểm tra hồi quy. Không chuyển kết quả cũ sang ứng viên.
- Đã giữ 146 ID, route, icon, 5 tab, 438 seed, fixture, oracle cũ và 16 lượt benchmark. Không đổi quy tắc một bản làm việc mỗi workflow, A → A_01 → A_02. Mọi tác động thật lên workbook còn chờ xác minh.

## Thay đổi theo nhóm và nội dung cần ChatGPT rà soát

Bốn tệp nguồn Help V3 trùng byte với bộ được duyệt. Không viết lại mục từ hoặc bản dịch. Mã dựng dùng purpose, quickUse, input và output chuẩn cho cả A07, D07, H02. Dữ liệu Load example vẫn tách khỏi hình minh họa. XML sinh lại tương đương cây tham chiếu. ToolFinder dùng ba khung, chuyển khung khi hẹp, thanh cuộn riêng, VN/ZH và tối đa mười dòng danh sách. Callback dùng bộ nhớ đệm và tùy chọn HelpSecondary độc lập. Số liệu vị trí MSForms lấy qua ValidationBounds. Cần ảnh Excel thật để kết luận.

| Nhóm | Hành vi mới cần đối chiếu với nội dung đã duyệt |
|---|---|
| B01, B05, B07, B16 | Giới hạn nhập và xuất gộp, kiểm tra Unit, chọn stack hoặc unstack, kiểm tra tên cột NFC trùng. |
| B09, I20 | Chọn số để đến sheet hiện, xử lý dấu nháy. Chỉ mục phiên tối đa 100 run mỗi workbook, đánh dấu bản thiếu. Xóa chỉ mục vẫn cho phép liệt kê sheet hiện hữu. |
| B12, B15 | Tách thay đổi công thức và giá trị. Nhớ lần so sánh gần nhất của cùng sheet và vùng trong phiên để báo thay đổi nguồn. CSV giữ giá trị dạng văn bản. Dừng khi có định dạng không hỗ trợ. |
| C01, C07, C09–C12 | Loại spill và dòng tổng của bảng, phân loại ẩn, bảo toàn định dạng khi đóng băng và từ chối mảng hoặc chế độ tính thủ công. Tách các cờ, đếm địa chỉ, liên kết nội bộ và báo tham chiếu không xác định. |
| D13, E14–E22 | Thêm Wilson 95% cho cột nhị phân bên cạnh khoảng t. Tách trường thiếu giới hạn ở E14. Khoảng Pp từ n=25 độc lập với ngưỡng 100 điểm để cố định I-MR. Giữ quy tắc PPM hiện có, tăng phép thử cho E18. |
| F10, G01, G12 | Chọn số quan sát đầu làm đường cơ sở F10. Hiện giả định paired và Welch. G12 có independent, paired và kruskal. Wilcoxon loại chênh lệch bằng 0, bác bỏ toàn 0, dùng xấp xỉ có hiệu chỉnh. Kruskal–Wallis dùng các cột đầy đủ bằng độ dài. |
| H04, H08, H11 | Nhãn fishbone đo kích thước và gắn dấu sở hữu. Tuần nguyên bị thiếu để trống. H11 vẫn đếm ID vị trí, thêm grid với biên trái, dưới đóng và phải, trên mở, danh sách ngoài bản đồ và từng dòng nguồn. |
| I01–I06, I11, I13–I14, I17, I19 | Tăng kiểm tra preset, workflow, trạng thái, mở lại, PDF và undo. I19 kiểm tra tiêu đề đã ghi, yêu cầu ánh xạ thủ công với dữ liệu cũ hoặc schema dài. I17 vẫn có 122 loader và 24 luồng thủ công. |

## Bằng chứng kiểm thử

Chạy Linux x64 với Python 3.12.14, Node 24.22.3 và các gói kiểm thử đã ghim trong tests/requirements.txt. Không thêm phụ thuộc cho Excel. Chạy python tests/rc.py, python tests/portable.py --regenerate, python tests/feature_zip.py với đường dẫn tạm mới và python tests/runner.py. Kết quả nằm tại [portable](docs/validation/portable.txt), [RC](docs/rc/RC-tests.txt), [111 phép thử](docs/rc/Feature-results.json) và [baseline](docs/rc/Baseline.txt).

Tạo lại fixture, mẫu và dữ liệu tham chiếu khớp byte. Đạt 183 phép thử biên, 70 fixture runner, 33/33 probe QA, 111/111 ca feature và 200/200 mô phỏng JS. Kiểm tra 285 lưới minh họa V3 và 343 ánh xạ tooltip. Đây là các bộ kiểm thử chồng lấn. Không cộng thành số ca Excel. OPC trong portable dùng mẫu tổng hợp.

Trong 41 ca cũ, 29 có đường kiểm tự động mở rộng. 12 ca yêu cầu quan sát riêng. Gồm B10, E15, G01, H04, I01, I05, I06, I13, I14, I17 functional và I11, I17 repeat. Kết quả tự động giữ BLOCKED khi thiếu bằng chứng độc lập. Runner không tự công nhận kết quả thủ công. I17 cần xác nhận phạm vi từ chủ sở hữu cho 24 đường không có loader. Không hạ tiêu chí. Gửi kèm biểu mẫu và hiện vật cho người đánh giá.

## Security-audit · rà soát thay đổi theo hồ sơ Office

Phạm vi là thay đổi từ bản đã kiểm tra và các đường gọi liên quan. Giả định máy Windows được quản lý, Office x64, dữ liệu và tệp đầu vào không đáng tin cậy. Đây là kiểm tra mã và thử nghiệm có giới hạn. Phần xác minh động, ký số và phê duyệt độc lập còn mở. [Danh mục gốc](docs/rc/EngTools_Combined_QA_Security_c3cc47bb7b37.md) ghi rõ mức ưu tiên, điều kiện, tác động, phân loại và tiêu chí kiểm tra từng ca.

| ID | Kiểm soát đã triển khai hoặc xem xét | Bằng chứng còn cần |
|---|---|---|
| SEC-01 | InputData.CollectFiles giới hạn 256 tệp, 32 MB, 2 triệu ô, sâu 12 và 1.024 thư mục. files.js kiểm tra CSV và độ rộng kết quả. intake.js kiểm thư mục ZIP, tên trùng, kích thước, CRC và biên. | Đã thử parser bằng dữ liệu giả. Cần kiểm tra bộ nhớ, hủy và cây thư mục thật. |
| SEC-02 | Storage.NewStage, SavePdf, SaveGenerated, PublishStage dùng thư mục tạm riêng cùng đích và MoveFileExW với cờ 8, không thay thế tệp. CSV dùng SaveToFile chế độ tạo mới. | Thử cạnh tranh, sentinel, khóa, lỗi dọn dẹp trên ổ thật và Drive. Các tệp đã commit trước lỗi có thể còn lại. |
| SEC-03 | Giữ CPython 3.13.17 AMD64 và pywin32 311 cp313 cho build, test. Xem runtime/PROVENANCE.txt, LICENSE, NOTICE.md và hash từng DLL ở manifest gốc. VBA-JSON 2.3.1 giữ nguyên giấy phép. | Cần phê duyệt rủi ro hoặc runtime được xác minh. Chưa rà hết advisory của pywin32, VBA-JSON và DLL hệ thống. |
| SEC-04 | Runtime.bas giữ Chakra theo kiến trúc cũ. rc_verify.chakra_identity đọc module của PID Excel riêng qua PowerShell, kiểm tra System32, chữ ký, nhà phát hành, phiên bản và UBR. | Chưa quan sát máy thật. HOLD nếu sai hoặc UNVERIFIED. |
| SEC-05 | Mở lại tệp XLSX tự sinh với AutomationSecurity được lưu và khôi phục, liên kết tắt và chỉ đọc. Nhập file Office dùng parser dữ liệu, không gọi Excel mở đầu vào. | Cần kiểm tra macro, XLM, kết nối ngoài, thay tệp tạm và khôi phục khi COM lỗi. |
| SEC-06 | verify_kit kiểm tra manifest. verify_saved đọc lại mô-đun, danh sách control và payload đã nhúng từ XLAM. So mã sau chuẩn hóa hoa thường ngoài chuỗi, dòng trống và thuộc tính xuất. | Phải build thật, so mã biên dịch, quét Defender, kiểm chữ ký và vòng đời cài đặt. Chưa kiểm tra bảo mật máy đích. |
| SEC-07 | Working.ValueImage và UndoOutput bổ sung trạng thái ô, bố cục, hiển thị, metadata và OLE. Giữ xác nhận mặc định No cùng giới hạn B13. | Vẫn chưa chứng minh nhận diện mọi chỉnh sửa, phụ thuộc ngoài và undo dương. Không dùng I11 trên dữ liệu thật. |

[Thông báo Python 3.13.18](https://www.python.org/downloads/release/python-31318/) xác nhận 3.13.17 là bản cuối cung cấp trình cài nhị phân nhánh 3.13. Bản mới chỉ có mã nguồn. Các thay đổi liên quan Expat (CVE-2026-77214, CVE-2026-102633), mimetypes Windows (CVE-2024-3220), tarfile (CVE-2026-114583) và CA eMudhra (CVE-2026-115557). Bộ build có phân tích XML nên cần hạn chế đầu vào, chỉ dùng bộ đã xác minh, máy cô lập và ngoại tuyến. Chưa xác nhận có đường khai thác. Không dùng bộ build với gói Office hoặc checkpoint lạ. Không tự thay runtime, không thay Trust Center.

Chỉ xem xét phát hành khi có kết quả độc lập 438/438 và 16/16 trên cùng XLAM đã đối chiếu, UI thực tế đạt, không còn rủi ro nghiêm trọng về dữ liệu hoặc bảo mật và chủ sở hữu phê duyệt.
