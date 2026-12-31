# Chạy RC2 trên Windows

Dùng máy thử nghiệm được quản lý, Office Microsoft 365 x64, hồ sơ sạch và dữ liệu giả. Giữ nguyên chính sách macro, UAC, Defender và Trust Center. Cần máy build đã được phép truy cập VBProject. Giải nén riêng dưới 6. Codex/1. Engtools Add-in và bảo đảm tệp có sẵn ngoại tuyến. Không chạy trên dữ liệu thật.

1. So SHA-256 ZIP với bàn giao, quét cục bộ. Kiểm tra runtime/PROVENANCE.txt, Security.md và chính sách Python của đơn vị. Lưu phiên bản máy quét, chữ ký, ngày, Windows build và Office.
2. Trong Command Prompt tại thư mục gốc chạy hai lệnh dưới đây. Chỉ chạy lệnh thứ hai khi có BUILD PASSED và SHA-256 của dist/EngTools.xlam trùng dist/BUILD.json. Dùng Get-FileHash trong PowerShell để đối chiếu. Giữ log VBE và correspondence.
   
       Build-EngTools.cmd
       Run-EngTools-Tests.cmd delta

3. Delta đã bao gồm smoke. Do sửa mã dùng chung, đợt này chọn cả 438 ca và 16 lượt benchmark. Đây vẫn là lần kiểm tra trung gian. Khi I11-repeat yêu cầu xác nhận, chỉ đồng ý hai lần nếu đúng A_01 vừa tạo trong workbook giả chưa lưu, không có dữ liệu khác. Từ chối nếu sai và ghi nhận sự cố. Runner không tự xác nhận. Không tương tác với phiên Excel khác trong quá trình này.
4. Kết quả nằm ở From Codex nếu nhận ra thư mục dự án, hoặc ENGTOOLS_RESULTS_DIR nếu chỉ định thư mục hợp lệ. Khi đồng bộ lỗi, giữ đường dẫn ZIP cục bộ in ra. Không sửa ZIP gốc. Kiểm tra Selection.json, Security.json, Environment.json, Summary.json, TestResults.csv, CaseReview.csv và Failures. Thư mục Failures cũng có bằng chứng bổ sung của một số ca thành công.
5. Dùng một phiên quan sát với NativeUI.csv và I17-manual.csv, lưu ảnh, video hoặc dấu vết, SHA XLAM, DPI, kích thước, ngôn ngữ, người kiểm tra. Chỉ đối chiếu sâu các luồng thiếu bằng chứng. Không cần bấm từng mục trong 146 mục. Các điểm còn mở ở CHANGE_REPORT.md và Security.md phải được xử lý riêng.

## Một phiên quan sát

- UI-01 đến UI-06 và UI-10. Thử C07, A04, A13 và chuỗi dài ở VN và ZH. Kiểm tra ba mép, tiêu đề, phần thân, tìm kiếm rỗng, một kết quả và chuyển ngăn compact. Kéo thumb tới giữa và cuối khi A04 đang chọn. Hai ngăn chi tiết không được cuộn lại. Bấm dòng Anh và bản dịch. Dùng Tab để vào thanh cuộn, thử mũi tên, Page Up/Down, Home/End. Home/End trong ô tìm kiếm vẫn sửa văn bản.
- UI-07 đến UI-09. Thử chuột thật trên cả ba ngăn, cả nhãn con, ở hai biên, độ phân giải cao nếu có. Không để cuộn lan ra workbook. Thử 20 chu kỳ mở rồi X, Esc, Cancel, Run, Load example và lỗi có kiểm soát. Kiểm tra Excel sau đóng. Ghi BLOCKED khi chưa chứng minh được điều khiển con lăn.
- UI-11 và UI-12. Hover đại diện cả năm tab ở hai ngôn ngữ. Ghi tùy chọn ScreenTip, focus, cấu hình 100%, 125%, 150% và 1366×768 nếu có. Cấu hình thiếu giữ NOT RUN.
- UI-13. Dùng mẫu A01, A05/B07, C01/C07, E13/E15, F03, H04, B10/I13/I14 và workflow I03. Đối chiếu nguồn, thứ tự A → A_01 → A_02, vị trí kết quả, liên kết quay lại, biểu đồ, cảnh báo và vùng in. Xem PDF thực tế và bản xem trước. Kiểm tra hai nhánh G01, B07, tất cả dòng hoặc dòng hiện, và hủy. Đối chiếu I13 với nguồn đã đóng. Không suy ra khả năng đọc từ số trang hay token.
- I17. Đối chiếu 48 dòng và tệp workflow.json với cả hai lượt chạy, đặc biệt I11 dương, I13, I15, I17 và các dòng chỉ thể hiện từ chối. Bổ sung bằng chứng thực thi đúng ngôn ngữ khi còn thiếu. Không dùng ảnh minh họa làm chứng cứ chạy thành công.

## Đối chiếu độc lập và chạy lại

Giữ nguyên kết quả tự động. Người đánh giá độc lập sao chép CaseReview.csv vào thư mục riêng, điền reviewer, observed, decision và evidence cho từng ca có đủ chứng cứ. Mỗi evidence là tên tệp PNG, JPG, PDF hoặc ZIP nằm cạnh CSV. Dùng tên ASCII, không chứa đường dẫn. Chạy lệnh sau nếu cần lập sổ đối chiếu riêng.

    Run-EngTools-Tests.cmd --review "D:\Review\CaseReview.csv" --from-run "dist\Validation\YYYYMMDD_HHMMSS_ffffff"

Sổ Independent ghi nhận quyết định của người đánh giá cùng hash của hiện vật. Nó không xác thực chữ ký người đánh giá, không tự đọc ảnh và không sửa PASS/FAIL/BLOCKED ban đầu. Chỉ áp dụng khi hoàn tất phần tự động của ca cần quan sát, cùng lần chạy và cùng hash. Không sử dụng để bỏ qua lỗi hoặc thiếu bằng chứng. Bảy ca có thể cần kết luận ngoài bảng thô. Các cổng UI, bảo mật và benchmark vẫn độc lập.

- smoke chọn 29 ca không quét benchmark, có I17 nên thời lượng phụ thuộc fixture. failed lấy lỗi và BLOCKED từ checkpoint cùng kiểm tra I13-repeat. group C chạy một nhóm. qa giữ tập lịch sử 123 ca và 16 benchmark, không phải bước bắt buộc.
- resume --from-run "thư mục lần chạy" chỉ tiếp tục kế hoạch dở cùng hash nguồn và XLAM. Dùng --package-only --from-run "thư mục lần chạy" khi đã có checkpoint đầy đủ nhưng chưa xuất được ZIP. Khi timeout chỉ xử lý PID mà runner chứng minh được quyền sở hữu.
- Sau khi không còn thay đổi sản phẩm, delta, UI và bảo mật đã được xử lý, chạy một lần mới Run-EngTools-Tests.cmd full trên đúng XLAM. Yêu cầu 438/438 có chứng cứ độc lập, 16/16 benchmark, không còn rủi ro trọng yếu, xác minh hover, DPI, chuột và phê duyệt chủ sở hữu. Không dùng delta làm kết quả full cuối.
