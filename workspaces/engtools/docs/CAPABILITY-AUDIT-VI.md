# Kiểm tra sự cố Excel tự khởi động lại khi chạy Capability

## Phạm vi và bằng chứng

Đã kiểm tra bản XLAM của đợt build trước, đối chiếu SHA-256 với log build thành công và đọc cấu trúc file ngoại tuyến. Có 75 mục trong gói, 14 tài liệu XML và quan hệ, không có quan hệ ngoài. Mã của 8 module và 5 UserForm khớp với nguồn 5fae4c6 sau khi bỏ thuộc tính xuất VBA, khoảng trắng đầu cuối, dòng trống và khác biệt hoa thường. Mã JavaScript ghép từ sheet tài nguyên và 20 mẫu XLSX khớp nguồn. Không đánh giá mã máy VBA đã biên dịch hoặc chứng nhận an toàn của file.

Log cũ ghi nhận build qua cả hai dấu thập phân, bao gồm kiểm tra biểu đồ trên 30 điểm. Log không ghi thời điểm người dùng bấm lệnh sau khi cài. Chưa có bằng chứng để xác định module Windows làm Excel thoát. Bản mới chờ kiểm tra trên Excel desktop.

## Phát hiện và sửa đổi

| Hạng mục | Kết quả |
|---|---|
| Giới hạn biểu đồ | Tái hiện bằng mã nhúng cũ với 16 giai đoạn, giới hạn 2 nhưng tạo 16 bộ biểu đồ phân bố. Đã áp dụng ngân sách riêng cho các giai đoạn, giữ 16 dòng thống kê, ghi phần bỏ qua ở Run Info. Giới hạn biểu đồ kiểm soát theo nhóm vẫn riêng. |
| Phân bố | Thay tổ hợp cột, đường làm mượt và hình vẽ chồng lên biểu đồ bằng một nhóm XY với đường bậc thang, đường chuẩn và các đường giới hạn lấy từ ô. Mẫu hằng dùng một cột. Giới hạn ngoài vùng vẫn hiện trên thẻ. Biểu đồ xác suất dùng một loại XY. Không gọi thiết lập máy in cho trang Capability có Diagnostics. |
| Bộ tính toán dùng chung | Giữ tham chiếu ngữ cảnh Chakra và chuỗi trả về khi sao chép, trả ngữ cảnh trước đó sau truy vấn, kể cả khi lỗi. Tác động tới nhiều lệnh, cần kiểm tra trên Windows. |
| Dữ liệu lớn | Chặn chọn nguyên hàng hoặc nguyên cột trong Capability và báo cáo SPC, Dashboard trước khi sao chép mảng. Vẫn có thể tốn nhiều bộ nhớ trên vùng lớn. |
| Chẩn đoán | Ctrl khi bấm Capability bỏ qua cả dữ liệu vẽ và ChartObjects. Mỗi lần bấm trực tiếp ghi các mốc riêng trong thư mục Logs nếu máy cho phép ghi. File .steps chỉ chứa tên bước, số thứ tự và mã lỗi. |
| Kiểm thử | 60 mẫu đối chiếu Cpk và Ppk, mẫu hằng, một giới hạn, 4.200 điểm, nhiều giai đoạn, kết quả hai chế độ, dữ liệu nguồn cho sáu đường. Xem tests/evidence.txt và docs/COMMAND-AUDIT.csv cho 53 lệnh và 20 mẫu. Kiểm tra cấu trúc và tính toán trên cloud chưa xác nhận giao diện Excel. |

## Thử trên PC bằng dữ liệu giả

1. Lưu công việc và đóng Excel. Giải nén Windows Offline vào thư mục trống trên ổ cục bộ. Chạy Build-EngTools.cmd. Nếu build dừng, giữ dist/build-*.log. Builder kiểm tra mẫu 30 và 125 điểm trong phiên Excel riêng với hai dấu thập phân.
2. Sau BUILD PASSED, sao lưu bản cũ, chỉ nạp một dist/EngTools.xlam mới. Không thay đổi chính sách macro hoặc Protected View. Mở tests/Capability-125.xlsx, chọn A1:E126 gồm tiêu đề.
3. Mở Analysis, giữ Ctrl khi bấm Capability. Báo cáo mở ở sheet Capability, không có biểu đồ. F2 xấp xỉ 0,273347 và J2 xấp xỉ 0,273079. Mẫu có giới hạn 99 và 101, đích 100.
4. Quay lại file mẫu, chọn lại vùng và bấm bình thường. Kiểm tra Charts có một biểu đồ với sáu chuỗi, Diagnostics có bốn biểu đồ, hai chỉ số không đổi. Thử A1:B126 và nhập 99, 101, 100 để kiểm tra form. Thử Settings, SPC, Dashboard và Pareto riêng trên mẫu tương ứng. Chưa thử với dữ liệu sản xuất khi Excel còn thoát.
5. Nếu Excel tự khởi động lại, ngừng thử. Mở %LOCALAPPDATA%\\EngTools\\Logs và giữ file Capability-*.steps mới nhất. Mốc cuối cho biết bước đang chạy hoặc vừa hoàn thành. Nếu có, lấy Faulting module name và Exception code trong Event Viewer → Windows Logs → Application → Application Error của EXCEL.EXE. Không cần gửi workbook thật.
