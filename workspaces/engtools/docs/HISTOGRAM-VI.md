# Kiểm tra Capability trong Excel

Bản trước hiển thị đường bao tần suất trong ảnh 30 điểm của người dùng. Bản này dùng các cột Excel liền nhau và một đường chuẩn Overall. Within SD và các chỉ số theo biến thiên trong nhóm vẫn ở bảng. Các cột trống ngoài miền quan sát chỉ tạo khoảng đệm trục, không cộng thêm mẫu. Cột Count gốc ở Fit giữ nguyên quy tắc Sturges.

1. Dùng Build-EngTools.cmd trong thư mục mới. Nếu build dừng, giữ dist/build-*.log. Chỉ nạp XLAM mới khi build đã qua. Không cần thay đổi cài đặt bảo mật.
2. Thử mẫu 30 điểm trong tests/Analysis-Test.xlsx với cột Sequence và Measurement, LSL 50, USL 150 và Target 100. Kiểm tra cột tần suất 8, 19, 2, 0, 0, 1. Thước bên dưới phải hiển thị 50, 100, 150 và đoạn quan sát 98–110. A3 là số, Cpk xấp xỉ 10,828. Chưa kết luận năng lực vì I-MR yêu cầu 100 điểm Phase I và vẫn cần kiểm tra ổn định, phân phối.
3. Chọn Analysis → Sample Data → Capability, seed 121. Chọn vùng A1:E126, chạy Capability. Kiểm tra vạch đỏ 96 và 104, vạch đích 100, đường trung bình và đường chuẩn trên cùng đồ thị. Tổng tần suất là 125. Kiểm tra cả trường hợp một giới hạn và dữ liệu hằng (một cột).
4. Chạy Ctrl + Capability để so sánh bảng. Nếu Excel tự thoát, dừng thử và giữ file Capability-*.steps mới nhất trong %LOCALAPPDATA%\\EngTools\\Logs. Biểu đồ kết hợp cột và XY cần xác nhận trên Excel desktop.

Ảnh minh họa được dựng từ dữ liệu của bộ tính, không phải ảnh chụp giao diện Excel.
