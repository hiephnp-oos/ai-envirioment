> Historical baseline before the Settings audit. See [current findings](AUDIT-VI.md) for updated behavior.

# EngTools v1.0 · Đối chiếu kế hoạch M0–M6

**Kết luận** — Có thể thử bản Ribbon mới trên dữ liệu mẫu. Chưa đủ bằng chứng nghiệm thu toàn bộ v1.0. Ma trận MATRIX.csv có 51 yêu cầu và 15 tình huống. Các dòng nghiệm thu Excel vẫn PENDING. Log Fix 2 chỉ xác nhận phạm vi kiểm tra nhanh.

## Các phát hiện cần ưu tiên

1. **P1 · Số tín hiệu trên Dashboard (D-DASH-01).** Chạy bộ shift.csv với order=Sequence và rules=12345678 trên engine hiện tại. Trong 112 điểm, 23 điểm có cảnh báo với tổng cộng 62 lượt vi phạm khi tách mã trong cả Rules và Spread rules. Dashboard ghi 23 vì src/engine/spc.js dòng 59 chỉ tăng một lần mỗi điểm. Cần tách hai cột “Points flagged” và “Rule signals” và kiểm thử cả hai. Trước khi sửa, đọc số này là số điểm.
2. **P1 · Sơ đồ xương cá có thể thiếu nguyên nhân.** Thử hàng Machien, x, Verified, ref trong các cột 6M, Cause, Status, Evidence or reason. Hàm fish trong src/engine/quality.js dòng 55–62 nhận lỗi chính tả Machien. DrawFish trong src/vba/Reports.bas dòng 140–150 chỉ vẽ sáu tên khớp chính xác. Dòng vẫn có trong bảng nhưng có thể mất trên hình. Cần chặn nhóm lạ và báo số dòng trước khi vẽ. Trong lúc chờ, dùng đúng People, Machine, Material, Method, Measurement, Environment.
3. **P1 · Chọn sai trang dữ liệu khi nhập thư mục.** src/engine/intake.js dòng 100 đọc cố định xl/worksheets/sheet1.xml. Sau khi đổi thứ tự trang, đường dẫn này có thể trỏ tới trang khác với trang đầu đang thấy. Nên phân giải quan hệ workbook, cho xem tên trang trước khi nhập và thử file đảo thứ tự. Hiện nên dùng tệp một trang hoặc CSV.
4. **P2 · Hướng dẫn trên Ribbon.** SPEC yêu cầu khóa lệnh thiếu điều kiện và giải thích cách tiếp tục. Enabled trong src/vba/Commands.bas dòng 11–14 chủ yếu xét trạng thái bận và cấu hình gần nhất cho Save. Nên kiểm tra workbook, vùng chọn và preset ngay khi bật lệnh. Form hiện còn dựa vào nhập cấu hình dạng key=value. Ưu tiên danh sách chọn cột và hiển thị cột thiếu khi chạy lại preset.

Hai tình huống đầu có thể chạy lại bằng node tests/review.cjs trong thư mục nguồn. Các phát hiện này chưa được sửa trong bản chỉ đổi Ribbon.

## Bằng chứng theo mốc

| Mốc | Đã có | Còn kiểm tra trên Excel |
|---|---|---|
| M0 · Build | Máy Windows của người dùng đã tạo XLAM Fix 2 trên Excel 16.0. Kiểm tra cấu trúc gói, callback và ảnh đã chạy trên bản mới. | Khởi động lại, kiểm tra đường dẫn và việc tải Ribbon. Ảnh lỗi Protected View trước đây chưa xác định được nguồn. |
| M1 · Inspection | Fix 2 đã chạy 5 giá trị, hai dấu thập phân, biểu đồ và mở lại báo cáo. Engine chạy bộ 50.000 dòng. | Thời gian Excel thực, đổi thứ tự cột, vùng lọc, preset sau khởi động lại. |
| M2 · Dữ liệu | Có kiểm thử ghép, tách, khóa, đổi dạng và đọc tệp. | Tệp khóa, trang đảo thứ tự, trùng tên đầu ra, CSV và PDF thực tế. |
| M3 · SPC | Có 7 loại biểu đồ, đối chiếu giới hạn, chỉ số năng lực và 200 mô phỏng JS. | Xem nhãn quy tắc trên biểu đồ, xác nhận giới hạn cố định sau cập nhật và các giai đoạn. |
| M4 · Chất lượng | Đối chiếu ANOVA, Pareto, kiểm tra nguyên nhân và các mẫu T17–T20. | Kiểm tra sơ đồ 6M, bằng chứng, màu và văn bản dài. |
| M5 · Kỹ thuật | Có T01–T16, thử tính BOM, OEE, dung sai, chuyển đổi. Tổng cộng 20 mẫu đã kiểm tra cấu trúc. | Tính lại công thức, in và mở XLSX trên máy không có add-in. |
| M6 · Quy trình | Có thử hai tệp tuần, danh sách bước được phép, schema và dashboard. | Xác nhận từng bước, hủy giữa chừng, chạy lại, KPI và giới hạn 12 biểu đồ. |

## Thay đổi giao diện

Bản cũ có 7 menu lớn nhưng XML chưa gán ảnh. Bản mới nhúng 7 PNG trong suốt 32×32 và 52 PNG 16×16. Hình khối riêng giúp phân biệt lệnh ngay cả khi màu khó nhận ra. Giữ nguyên tên tiếng Anh, thứ tự menu, callback, dữ liệu, VBA và cơ chế tính. Office quyết định phông chữ và khoảng cách. SPEC yêu cầu Ribbon gốc và các lệnh truy cập được, không quy định bộ icon.

Ribbon.html đọc tài nguyên đã trích từ XLAM, chỉ mô phỏng giao diện. Mở thử 7 menu trên Excel ở mức thu phóng Windows 100%, 125%, 150%, nền sáng và tối. Kiểm tra đủ ảnh, đúng nhãn, không có hộp thoại lỗi. Dùng n5.xlsx chạy New Run, kiểm tra báo cáo, đóng rồi mở lại Excel. Ghi phiên bản Excel, tỷ lệ màn hình, ảnh và kết quả vào checklist.
