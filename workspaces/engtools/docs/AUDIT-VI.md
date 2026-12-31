> Phiên bản trước. Xem [hướng dẫn mới nhất](QUICK-VI.md) cho SPC và Sample Data.

# EngTools v1.0 · Kiểm toán bản Settings

## Cách dùng trên máy chưa cài Python

1. Tải EngTools-Windows-x64-Offline.zip. Lưu công việc, đóng Excel, giải nén toàn bộ vào thư mục mới có quyền ghi. Giữ nguyên thư mục runtime.
2. Chạy Build-EngTools.cmd trên Windows x64 với Excel desktop và quyền truy cập dự án VBA đã được cho phép. Không hạ chính sách macro hoặc Protected View. Xem README nếu quyền bị giới hạn.
3. Chờ BUILD PASSED. Trình build tạo dist/EngTools.xlam và log, không đăng ký add-in. Nếu không thành công, giữ bản cũ, xem bước cuối trong dist/build-*.log. Không chạy đè lên thư mục đã có XLAM.
4. Sao lưu bản đang dùng bên ngoài thư mục add-in. Đóng Excel trước khi thay file cùng tên ở đúng đường dẫn đã đăng ký. Mở lại Excel. Kiểm tra File → Options → Add-ins nếu có nhiều bản. Chỉ nạp một bản. Muốn quay lại, đóng Excel và khôi phục bản sao.
5. Mở Tools → Settings. Dấu hiệu đúng bản là 15 trường riêng cùng Reset fields, Save settings và Cancel. Nếu thấy ô văn bản dài, kiểm tra lại đường dẫn. Thử Cancel, lưu một thay đổi, mở lại và trả về giá trị cũ. Reset fields chỉ thay đổi form cho đến khi lưu. Ngưỡng dùng dấu chấm, Decimal mark áp dụng cho dữ liệu nhập.
6. Nếu cấu hình cũ hỏng, ứng dụng báo đường dẫn. Sao lưu và di chuyển riêng P__defaults.json khỏi %LOCALAPPDATA%\EngTools\Presets rồi mở lại Settings. Giữ các preset cá nhân khác.
7. Mở tests/Analysis-Test.xlsx, chọn SPC!A1:B31 và chạy Analysis → SPC Wizard. Kiểm tra Values và Order by rồi chọn Review. Xác nhận đề xuất I-MR và xem trang Charts đầu tiên. Mẫu 30 có giá trị 110 và quy tắc 1. Thử Capability với Lower spec limit bằng 95 và Upper spec limit bằng 105. Trên Pareto!A1:B7, nhóm thứ ba đạt 80%.

## Phát hiện và biện pháp

Ảnh xác nhận văn bản dính dòng. Chưa xác định được chính xác bản XLAM hoặc thuộc tính MSForms trên máy. Khi mô phỏng mất dấu xuống dòng, bản trước trả Missing preset fields. VBA-JSON cũng mở rộng LF thành CRLF. Đây là hai điều kiện kiểm thử riêng biệt.

| Phạm vi | Thay đổi và bằng chứng | Còn kiểm tra trong Excel |
|---|---|---|
| Settings | Form riêng 15 trường, kiểm tra trước khi đóng, giữ giá trị khi lỗi. Bảo vệ tên _defaults, kiểm tra lại file sau lưu. | Hiển thị, chỉnh, lưu, mở lại, hủy và xử lý file bị khóa. |
| Cấu hình chung | Chuẩn hóa xuống dòng lúc chạy, đặt con trỏ về đầu, kiểm tra 25 schema và preset v2. Chế độ tương thích có dấu phân cách dự phòng. | Form thực tế và các bản Excel khác nhau. |
| SPC | Dashboard đếm riêng 62 lượt vi phạm và 23 điểm bị cảnh báo trên shift.csv khi bật 8 quy tắc. | Vị trí biểu đồ, nhãn và số liệu trên Excel. |
| Fishbone | Từ chối nhóm 6M viết sai trước khi vẽ. | Nội dung dài, màu và bố cục. |
| Nhập XLSX | Đọc quan hệ của trang đầu hiển thị thay cho sheet1.xml cố định. Từ chối đích ngoài hoặc dạng không hỗ trợ. | Tệp thực, trang ẩn, định dạng do phần mềm khác tạo. |
| CSV | Mã hóa LF qua JSON để không tạo CR thừa. Kiểm thử ký tự gạch chéo và số 0 đầu. | Mở lại CSV Unicode bằng công cụ nhận dữ liệu. |

Bảng COMMAND-AUDIT.csv liệt kê cả 52 nút. Kiểm tra đường dẫn và mẫu tĩnh chưa chứng minh từng lệnh chạy trong Excel. 47 tệp đầu vào được đối chiếu hash. Kiểm tra độc lập và 200 mô phỏng chỉ áp dụng cho các trường hợp đã có trong tests. Xem tests/evidence.txt, docs/MATRIX.csv và tests/Excel-validation.xlsx.

Bản build Windows có thêm FormSmoke và AnalysisSmoke. Các bước này kiểm tra đọc lại 15 giá trị mặc định, hộp xem trước nhiều dòng và việc tự chọn Sequence trên PickerForm, hai biểu đồ Control, một Dashboard và cảnh báo mẫu 30. Chúng không tự ghi cấu hình cá nhân. Chưa có log Windows của bản này. PDF, in, xuất hàng loạt, hủy workflow, thời gian chạy và nghiệm thu giao diện toàn bộ vẫn cần Excel.
