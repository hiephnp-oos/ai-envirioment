# EngTools · Phân tích trên một trang tính

Chọn vùng gồm tiêu đề rồi bấm lệnh Analysis. Nếu cần, nhập giới hạn kỹ thuật do khách hàng hoặc bản vẽ quy định. Không lấy min và max của mẫu làm giới hạn. Dùng bản sao Excel có quyền ghi và không khóa cấu trúc. Nếu nguồn là CSV, lưu thành XLSX trước.

| Lệnh thường | Kết quả cạnh trang nguồn | Khi số đo thay đổi |
|---|---|---|
| SPC nhanh | I-MR hoặc Xbar-R, biểu đồ và vùng số đo sao chép | Liên kết trực tiếp bằng công thức Excel |
| Capability | Histogram, Cp/Cpk, Pp/Ppk, khoảng đo, cảnh báo và thước phụ nếu cần | Tự tính lại bằng ETGrid |
| Pareto | Cột theo tần suất, đường tích lũy, mốc 80% | Tự tính lại bằng ETGrid |
| Dashboard | Bảng KPI theo nhóm và biểu đồ kiểm soát | Tự tính lại bằng ETGrid |
| MSA ANOVA | Biểu đồ % Study Variation, thành phần phương sai, GR&R, ndc và nhận định | Tự tính lại bằng ETGrid |

## Sửa số liệu sau khi tạo biểu đồ

- Để chuyển từ bản cũ, nạp XLAM mới và chạy lại lệnh một lần. Các sheet đã tạo trước đó vẫn là bản tĩnh.
- Mỗi ô xanh liên kết đến một ô nguồn. Sửa dữ liệu ở nguồn để cập nhật mọi báo cáo liên kết. Nhập đè trên bản sao để thử riêng. Ô vừa nhập mất liên kết, các ô khác giữ nguyên. Dùng Undo ngay sau khi gõ đè hoặc tạo lại trang để khôi phục.
- Với một histogram, hàng 36 là tiêu đề và hàng 37 là bản ghi đầu. Đổi B2 trên Demo và kiểm tra B37 trên ET capability khi cột B là Measurement. Sửa B37 và kiểm tra B2 vẫn nguyên. Nếu dữ liệu có cột LSL, USL hoặc Target, mọi giá trị không trống trong từng cột phải thống nhất. Nếu nhập giới hạn bằng hộp thoại, chạy lại để đổi giới hạn.
- Giữ EngTools.xlam được nạp khi tính toán. Bốn lệnh dùng hàm mảng ETGrid. Cột phụ được ẩn sau khi vẽ. Với chế độ tính thủ công, dùng F9. Nếu có lỗi dữ liệu hoặc kích thước mảng thay đổi, Excel có thể báo #VALUE!. Kiểm tra ô trống, nhóm đo, cột giới hạn hoặc chạy lại lệnh. Nếu gặp #NAME?, kiểm tra add-in được nạp. Không chỉnh các ô thuộc mảng kết quả.
- Phạm vi hàng và cấu trúc nhóm được cố định khi tạo. Chạy lại khi thêm hoặc xóa hàng, đổi nhóm, tiêu đề, cách lọc hoặc thay đổi số loại lỗi. Dấu * trên Pareto đánh dấu các nhóm đến mốc 80%. Với khoảng dung sai rất rộng, thước phụ được tạo theo dữ liệu ban đầu. Nếu sau khi chỉnh sửa xuất hiện giới hạn ngoài khung thì đọc giá trị ở dòng cảnh báo.
- Bộ kiểm thử Windows tạo workbook mẫu trong phiên Excel riêng. Các bước linked-capability, linked-dashboard, linked-pareto và linked-gage kiểm tra thay đổi ở nguồn, bước Capability kiểm tra thêm ghi đè tại bản sao. Phải kiểm tra lại sau khi lưu và mở tệp trên Excel Windows.

Mỗi lần chạy nhanh thêm một trang mới, giữ các kết quả cũ. Các cột phụ ẩn bắt đầu từ N hoặc sau vùng dữ liệu rộng hơn 12 cột. Các cột ẩn vẫn chứa dữ liệu, cần kiểm tra trước khi chia sẻ. Add-in không tự lưu tệp. Giữ Shift khi bấm để dùng tùy chọn nâng cao và báo cáo đầy đủ trong workbook riêng. Dùng cách này để xem Diagnostics, ANOVA hoặc các bảng chi tiết. Ctrl + Capability chỉ xuất bảng trong workbook riêng để khoanh vùng sự cố vẽ. Preset, cập nhật Phase II và workflow giữ luồng cũ.

## So sánh theo tài liệu

Đối chiếu chức năng và thao tác theo tài liệu công khai cùng mã nguồn EngTools. Chưa chạy đối chứng phần mềm thương mại trên cùng máy Excel.

| Tham chiếu | Điểm tương ứng | Khác biệt có ảnh hưởng khi dùng |
|---|---|---|
| [QI Macros Histogram](https://www.qimacros.com/histogram-excel/) | Chọn dữ liệu, tính Cp/Cpk, hiển thị giới hạn và đường chuẩn | QI có cập nhật histogram tương tác. EngTools tính lại trên vùng liên kết có kích thước cố định. Với một giới hạn chỉ báo chỉ số một phía. Khi có tín hiệu, thiếu mẫu hoặc chưa đạt điều kiện phân phối thì giữ cảnh báo |
| [QI Macros Control Chart](https://www.qimacros.com/control-chart/) | Đề xuất loại biểu đồ và nhận diện tín hiệu | QI có menu cập nhật biểu đồ. EngTools dùng dữ liệu sao chép trong SPC nhanh, cần chọn đúng loại dữ liệu khi dễ nhầm giữa số lỗi và số sản phẩm lỗi. Xbar-S, p, np, c, u và tám quy tắc nằm ở luồng nâng cao |
| [QI Macros Pareto](https://www.qimacros.com/pareto-chart-excel/) | Chọn vùng, sắp xếp giảm dần, gộp Other, đường tích lũy | QI mô tả 9 nhóm và Other. EngTools giới hạn mặc định 10 cột kể cả Other khi cần gộp. Đường của EngTools đi qua tâm các cột, QI mô tả đường bắt đầu từ 0 qua góc trên bên phải |
| QI Macros MSA theo [kiểm kê dự án](FEATURE-COVERAGE.md) | GR&R ANOVA | EngTools yêu cầu thiết kế chéo cân bằng. Chưa có Average & Range, Attribute Agreement, Bias và Linearity |
| [pyPETB và pyControlCharts](REPOSITORIES.md) | Đối chiếu cấu trúc ANOVA, đường tâm và giới hạn | EngTools dùng floor(1,41 × PV/GRR) cho ndc. Không thay bằng căn 2 khi so kết quả sát ngưỡng. Khi so SPC cần cùng cách ước lượng sigma và chia giai đoạn |
| [NIST](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) | Chỉ số năng lực | EngTools tách sigma trong nhóm và độ lệch chuẩn mẫu tổng thể. Cpk cao riêng lẻ chưa đủ để kết luận đạt |

NominalQC tập trung vào mẫu biểu và Kutools vào tiện ích dữ liệu. Hai nhóm này được giữ trong [ma trận phạm vi](FEATURE-COVERAGE.md), chưa mở rộng ở đợt Analysis.

## Cách kiểm tra

Trên máy phát triển có Node và thư viện trong tests/requirements.txt, chạy từ thư mục EngTools.

```
python tests/feature_zip.py dist/analysis-01.zip
python -u tests/portable.py --regenerate
```

Mỗi ZIP cần tên mới. Đọc summary.json trước, sau đó mở JSON theo ca để xem query, expected, actual và passed. Các ca quick dùng cùng dữ liệu với bản đầy đủ. Python so kết quả số với sai số tuyệt đối 1e-8. Kiểm tra độc lập gồm hệ số d2 cho nhóm 2, c4 cho nhóm 12, ANOVA có và không gộp tương tác, Pareto đếm dòng và có trọng số. Bộ này kiểm tra engine JavaScript qua Node. Excel Windows vẫn chờ kiểm tra.

Trên Windows, giải nén gói Offline vào thư mục trống và chạy Build-EngTools.cmd. Chỉ nạp một bản XLAM đã build thành công. Dùng Sample Data seed 121. Kiểm tra từng lệnh thường chỉ thêm một trang cạnh nguồn, không mở workbook mới, không thay đổi ô nguồn. Lặp lại để kiểm tra trùng tên. Lưu, đóng, mở lại và xác nhận đường biểu đồ còn hiển thị dù cột phụ ẩn. Thử Shift để so số liệu, thử Ctrl + Capability trước chế độ vẽ nếu Excel từng thoát. Nếu Excel thoát, dừng thử và giữ log theo [hướng dẫn](HISTOGRAM-VI.md).

## Nếu build dừng ở ETGrid

Xem các dòng cuối trong dist/build-*.log. Mốc grid-direct là bước gọi hàm VBA trực tiếp. Mốc grid-formula-1 là công thức gọi tên hàm, grid-formula-2 là lần thử kèm tên add-in nếu Excel chưa gọi hàm. Mốc grid-ready xác nhận ô đầu của công thức mảng đã trả kết quả. Bước linked-capability tiếp tục kiểm tra khi sửa dữ liệu. Chỉ dùng tệp mới sau BUILD PASSED. Không cần đổi thiết lập bảo mật để xử lý lỗi liên kết này.

## Nếu xuất hiện Excel busy

Bộ build tự thử lại khi Excel tạm từ chối đọc thuộc tính của add-in. Nếu thấy thông báo Excel busy, dùng Alt+Tab để kiểm tra hộp thoại trong cửa sổ Excel mà bộ build vừa mở. Không mở tệp cá nhân trong cửa sổ này. Không cần chạy lại CMD khi bộ build còn đang chờ. Nếu hết thời gian chờ, giữ log và chụp hộp thoại nếu có. Khi xuất hiện thông báo bảo mật, tuân thủ quy định trên máy.
