# EngTools · Thử trong một phút

Giải nén bản Windows Offline vào thư mục trống trên máy có Excel desktop. Chạy Build-EngTools.cmd. Khi có BUILD PASSED, lưu công việc, đóng Excel, sao lưu add-in cũ và thay bằng dist/EngTools.xlam. Không cần cài Python. Không hạ chính sách bảo mật. Nếu không thấy Sample Data, kiểm tra đường dẫn XLAM đang nạp.

## Trình diễn X̄–R

1. Mở workbook trống có quyền ghi. Vào EngTools → Analysis → Sample Data. Chọn Xbar-R, giữ số ngẫu nhiên hoặc nhập 121 để lặp lại bài thử. Bấm Create sample. Sheet mới có 30 nhóm, mỗi nhóm 5 số đo. Nhóm 24 được chủ ý dịch lên để thử cảnh báo.
2. Vùng dữ liệu đã được chọn sẵn. Chọn Analysis → SPC / Xbar-R. Kiểm tra vùng, ô tiêu đề và cách chia nhóm. Chọn Each row is a subgroup rồi Create chart. Để dùng vùng khác, bấm Select. Khi một cột chứa nhiều số đo liên tiếp, chọn cột đó và số mẫu mỗi nhóm từ 2 đến 10. Với I-MR chọn 1. Số mẫu phải chia hết cho cỡ nhóm.
3. Sheet mới ở ngay bên phải nguồn. N5 trở đi liên kết đến số đo nguồn. Thay D3 từ 3 thành 2 để thu hẹp giới hạn. Tăng N5 thêm 5 với nhóm 5 số đo, trung bình đầu tiên ở B38 tăng 1. Trang nguồn vẫn giữ nguyên. Với Excel tính toán thủ công, nhấn F9.
4. A3 là số cột đầu tiên dùng trên mỗi hàng, không chia lại nhóm. G3 và J3 ban đầu chứa công thức tính tâm và khoảng biến thiên trung bình. Nhập giá trị cố định vào đây sẽ thay công thức. Để khôi phục, dùng công thức AVERAGE cho cột B và F từ hàng 38 đến hàng cuối của bảng, bỏ ô F38 đối với I-MR.
5. Trang nhanh có R1 vượt giới hạn và R2 chín điểm liên tiếp cùng phía. Quy trình đầy đủ gồm 8 quy tắc, giai đoạn, loại trừ, đóng băng giới hạn và biểu đồ thuộc tính vẫn ở Advanced SPC. Các trang nhanh dùng vùng liên kết có kích thước cố định. Khi thêm nhóm hãy chạy lại. Không gộp nhiều sản phẩm hoặc đơn vị đo trong cùng vùng.

## Các bài thử khác

| Sample Data | Lệnh kế tiếp | Kiểm tra |
|---|---|---|
| I-MR | SPC / Xbar-R | Chọn Measurement, cỡ nhóm 1. Điểm 100 được đặt ở 112. |
| Gage R&R | MSA ANOVA | 10 chi tiết × 3 người × 3 lần. 90 hàng theo thứ tự ngẫu nhiên. |
| Capability | Capability | 125 giá trị và giới hạn cố định. Xem histogram trên trang mới, giữ Shift để xem Diagnostics. |
| Pareto | Pareto | 6 loại lỗi, tần suất và đường tích lũy. |
| OEE | Engineering → Yield and OEE | 20 ca giả lập. |

Capability, Dashboard, MSA ANOVA và Pareto tự chạy với trường rõ ràng. Chọn cả tiêu đề. Giữ Shift khi bấm lệnh để mở bảng chọn thủ công và báo cáo riêng. Xem [hướng dẫn một trang](ANALYSIS-VI.md). Dùng cột Sequence hoặc ngày giờ đã sắp xếp. Nếu không có trục thời gian, thứ tự dòng được sử dụng cho dữ liệu đo. Không có đơn vị thì báo cáo không tự gắn mm.

Với Capability, nếu thiếu cả LSL và USL, nhập ít nhất một giới hạn. Chỉ có một giới hạn thì không báo Cpk hai phía. Không lấy cực trị mẫu làm giới hạn. Các giới hạn ngoài biểu đồ được ghi cụ thể ở phần chân. Cpk lớn không chứng minh quy trình ổn định. Xem cảnh báo sơ bộ và Diagnostics trước khi kết luận.

Bản EngTools-Live-SPC.xlsx là workbook minh họa không có macro. Chỉ trang SPC Xbar-R có công thức động. Hai trang Cpk là kết quả minh họa tĩnh. Các trang dữ liệu dùng để chạy lại lệnh. Không dùng dữ liệu mẫu làm báo cáo sản xuất.
