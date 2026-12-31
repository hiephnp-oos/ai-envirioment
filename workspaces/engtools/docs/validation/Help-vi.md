# EngTools 1.0

## **Advanced Selection** / Chọn nâng cao

**Purpose** / Mục đích

**Select only cells that meet a condition, such as blanks, errors or a chosen color.**

Chọn nhanh các ô thỏa điều kiện, như ô trống, ô lỗi hoặc ô có màu nhất định.

**Input** / Dữ liệu đầu vào

**Cell range**

Vùng ô

**How to use** / Cách dùng

**Choose blank, error, number, text or color criteria.**

Chọn ô trống, lỗi, số, văn bản hoặc màu.

**Expected output** / Kết quả dự kiến

**Matching cells selected; values unchanged.
More (Shift + click): J08 Conditional Row Manager**

Chọn ô phù hợp; không sửa giá trị.
Chức năng thêm (Shift + bấm): J08 Conditional Row Manager

**Example** / Ví dụ

**ID  ·  Value / A  ·  10**

## **Filter by List** / Lọc theo danh sách

**Purpose** / Mục đích

**Keep records whose key appears in your reference list.**

Chỉ giữ các dòng có mã nằm trong danh sách tham chiếu.

**Input** / Dữ liệu đầu vào

**Data table + lookup list; key in first column**

Bảng dữ liệu và danh sách đối chiếu; khóa ở cột đầu

**How to use** / Cách dùng

**Select both tables; match keys exactly, including text type.**

Chọn hai bảng; so khớp chính xác cả kiểu dữ liệu.

**Expected output** / Kết quả dự kiến

**Rows with matching keys.
More (Shift + click): J08 Conditional Row Manager**

Các dòng có khóa khớp.
Chức năng thêm (Shift + bấm): J08 Conditional Row Manager

**Example** / Ví dụ

**A / + A / → 1**

## **Select Same/Different** / So khớp vùng

**Purpose** / Mục đích

**Compare keys in two lists.**

So sánh khóa trong hai danh sách.

**Input** / Dữ liệu đầu vào

**Two tables; first column is key**

Hai bảng; khóa ở cột đầu

**How to use** / Cách dùng

**Choose same or different; compare first-table keys to second table.**

Chọn same hoặc different để đối chiếu khóa.

**Expected output** / Kết quả dự kiến

**Matching or nonmatching rows from first table.**

Các dòng khớp hoặc không khớp của bảng thứ nhất.

**Example** / Ví dụ

**A / + A / different / → 001**

## **Duplicate Manager** / Quản lý trùng lặp

**Purpose** / Mục đích

**Flag repeated keys before cleanup.**

Đánh dấu khóa lặp trước khi làm sạch.

**Input** / Dữ liệu đầu vào

**Table; key in first column**

Bảng; khóa ở cột đầu

**How to use** / Cách dùng

**Select the table; review repeat keys before any removal.**

Chọn bảng, kiểm tra khóa lặp trước khi xóa.

**Expected output** / Kết quả dự kiến

**Review column: First or Duplicate; no automatic deletion.**

Cột Review: First hoặc Duplicate; không tự xóa.

**Example** / Ví dụ

**A / → 001  ·  First**

## **Smart Data Cleaning** / Làm sạch dữ liệu

**Purpose** / Mục đích

**Remove unwanted spaces and hidden characters without changing meaningful text.**

Loại bỏ khoảng trắng thừa và ký tự ẩn, giữ nguyên nội dung có ý nghĩa.

**Input** / Dữ liệu đầu vào

**Table with text cells**

Bảng có ô văn bản

**How to use** / Cách dùng

**Run cleanup to trim and normalize spaces and hidden characters.**

Chạy làm sạch khoảng trắng và ký tự ẩn.

**Expected output** / Kết quả dự kiến

**Cleaned text on working copy.**

Văn bản đã làm sạch trên bản sao.

**Example** / Ví dụ

**A / → a b**

## **Text Toolkit** / Xử lý văn bản

**Purpose** / Mục đích

**Split text by a delimiter.**

Tách chuỗi theo dấu phân cách.

**Input** / Dữ liệu đầu vào

**One text column; delimiter**

Một cột văn bản; dấu phân cách

**How to use** / Cách dùng

**Enter the delimiter; split text into fields.**

Nhập dấu phân cách để tách chuỗi.

**Expected output** / Kết quả dự kiến

**Separate columns; empty fields retained.**

Các cột riêng; giữ trường rỗng.

**Example** / Ví dụ

**A / : / → a  ·    ·  b**

## **Number Conversion** / Chuyển đổi số

**Purpose** / Mục đích

**Convert numeric text to numbers while keeping identifiers such as 001 as text.**

Chuyển chuỗi số thành số để tính toán, không làm mất số 0 đầu mã định danh.

**Input** / Dữ liệu đầu vào

**Numeric-text columns; decimal and thousands setting**

Cột chứa số dạng text; dấu thập phân và hàng nghìn

**How to use** / Cách dùng

**Specify separators and intended columns; keep IDs as text.**

Chỉ định dấu phân cách và cột cần đổi; giữ mã ở dạng text.

**Expected output** / Kết quả dự kiến

**Numbers in selected fields, unchanged identifier text.**

Số ở cột đã chọn, mã không đổi.

**Example** / Ví dụ

**A / , / → 1.5**

## **Date Conversion** / Chuyển đổi ngày

**Purpose** / Mục đích

**Convert text dates into a consistent date format using the correct day and month order.**

Chuẩn hóa ngày dạng văn bản theo đúng thứ tự ngày, tháng, năm.

**Input** / Dữ liệu đầu vào

**Text dates; DMY, MDY or ISO**

Ngày dạng text; DMY, MDY hoặc ISO

**How to use** / Cách dùng

**Choose source format; reject invalid calendar dates.**

Chọn định dạng nguồn; loại ngày không hợp lệ.

**Expected output** / Kết quả dự kiến

**Consistent ISO date text.**

Ngày dạng text ISO thống nhất.

**Example** / Ví dụ

**A / DMY / → 2024-02-29**

## **Fill Blank Cells** / Điền ô trống

**Purpose** / Mục đích

**Forward-fill blanks within each group.**

Điền ô trống theo giá trị trước trong nhóm.

**Input** / Dữ liệu đầu vào

**Table; group key in first column**

Bảng; khóa nhóm ở cột đầu

**How to use** / Cách dùng

**Run forward fill within group; leave formulas and nonblank cells alone.**

Điền từ giá trị trước đó trong nhóm; giữ công thức và ô không trống.

**Expected output** / Kết quả dự kiến

**True blanks filled from earlier group values.
More (Shift + click): J13 Advanced Fill**

Ô trống thực sự được điền theo nhóm.
Chức năng thêm (Shift + bấm): J13 Advanced Fill

**Example** / Ví dụ

**A  ·  B / → A  ·  0**

## **Unmerge & Fill** / Tách ô và điền

**Purpose** / Mục đích

**Unmerge a complete merged area and repeat its original value in each cell.**

Tách vùng ô đã gộp và điền lại giá trị ban đầu vào từng ô.

**Input** / Dữ liệu đầu vào

**Complete merged area**

Toàn bộ vùng ô gộp

**How to use** / Cách dùng

**Select all merged cells; run on a working copy.**

Chọn đủ vùng gộp; chạy trên bản sao.

**Expected output** / Kết quả dự kiến

**Unmerged cells filled with original merged value.**

Ô được tách và điền giá trị ban đầu.

**Example** / Ví dụ

**Lot  ·  Item / A  ·  X**

## **Visible Cells Only** / Chỉ ô hiển thị

**Purpose** / Mục đích

**Select visible cells only, leaving hidden rows out of the selection.**

Chỉ chọn các ô đang hiển thị, bỏ qua các dòng đã ẩn.

**Input** / Dữ liệu đầu vào

**Range with hidden or filtered cells**

Vùng có ô ẩn hoặc lọc

**How to use** / Cách dùng

**Select range and run Visible Cells Only.**

Chọn vùng và chạy Visible Cells Only.

**Expected output** / Kết quả dự kiến

**Visible cells selected, data unchanged.**

Chỉ chọn ô hiển thị; dữ liệu không đổi.

**Example** / Ví dụ

**ID  ·  Value / A  ·  10**

## **Advanced Find & Replace** / Tìm và thay thế

**Purpose** / Mục đích

**Replace matching text in a chosen range without accidentally editing unrelated cells.**

Thay thế văn bản khớp trong vùng đã chọn, tránh sửa nhầm ô khác.

**Input** / Dữ liệu đầu vào

**Text table; find and replacement**

Bảng văn bản; chuỗi tìm và thay

**How to use** / Cách dùng

**Enter find and replacement separated by a vertical bar; review copy.**

Nhập hai chuỗi cách nhau bằng dấu gạch đứng; kiểm tra bản sao.

**Expected output** / Kết quả dự kiến

**Literal text replaced; formulas protected.
More (Shift + click): J10 Formula Token Replace; J18 Find Across Workbooks**

Thay text khớp; bảo vệ công thức.
Chức năng thêm (Shift + bấm): J10 Formula Token Replace; J18 Find Across Workbooks

**Example** / Ví dụ

**A / A|B / → BB**

## **Fuzzy Matching** / So khớp gần đúng

**Purpose** / Mục đích

**Rank similar text pairs for review.**

Xếp hạng cặp chuỗi tương tự để kiểm tra.

**Input** / Dữ liệu đầu vào

**One text-key column; up to 500 short keys**

Một cột khóa text; tối đa 500 khóa ngắn

**How to use** / Cách dùng

**Select column; review similar pairs and scores before any merge.**

Chọn cột; kiểm tra cặp tương tự và điểm trước khi ghép.

**Expected output** / Kết quả dự kiến

**Ranked pairs, row numbers and similarity 0–1.**

Cặp xếp hạng, số dòng và độ tương tự 0–1.

**Example** / Ví dụ

**AB12  /  AB13  →  0.75**

## **Random Sampling** / Lấy mẫu ngẫu nhiên

**Purpose** / Mục đích

**Draw a random sample of records without selecting the same record twice.**

Lấy mẫu ngẫu nhiên từ danh sách, không chọn lặp một dòng.

**Input** / Dữ liệu đầu vào

**Table; sample size and seed**

Bảng; cỡ mẫu và seed

**How to use** / Cách dùng

**Set sample size and seed; sample without replacement.**

Nhập cỡ mẫu và seed; lấy mẫu không hoàn lại.

**Expected output** / Kết quả dự kiến

**Random subset with source row IDs.**

Tập mẫu ngẫu nhiên kèm số dòng nguồn.

**Example** / Ví dụ

**CTQ / 3|121 / 1**

## **Advanced Sorting** / Sắp xếp nâng cao

**Purpose** / Mục đích

**Sort complete rows by the first column.**

Sắp xếp toàn bộ dòng theo cột đầu.

**Input** / Dữ liệu đầu vào

**Table; first column as sort key**

Bảng; khóa sắp xếp ở cột đầu

**How to use** / Cách dùng

**Choose ascending or descending order.**

Chọn tăng dần hoặc giảm dần.

**Expected output** / Kết quả dự kiến

**Sorted complete rows; ties retain source order.**

Các dòng đầy đủ đã sắp; giá trị bằng nhau giữ thứ tự.

**Example** / Ví dụ

**CTQ / desc / → 5**

## **Data Validation Inspector** / Kiểm tra xác thực

**Purpose** / Mục đích

**Find cells with missing or violated validation rules.**

Tìm ô thiếu quy tắc nhập liệu hoặc có giá trị vi phạm quy tắc.

**Input** / Dữ liệu đầu vào

**Selected cells with validation rules**

Vùng ô có quy tắc validation

**How to use** / Cách dùng

**Inspect existing rules and flagged cells.**

Kiểm tra quy tắc và ô được đánh dấu.

**Expected output** / Kết quả dự kiến

**Cell addresses and validation findings.**

Địa chỉ ô và kết quả kiểm tra.

**Example** / Ví dụ

**ID  ·  Value / A  ·  10**

## **Auto Format Table** / Định dạng bảng

**Purpose** / Mục đích

**Format a data range as a readable table.**

Định dạng vùng dữ liệu thành bảng dễ đọc.

**Input** / Dữ liệu đầu vào

**Range + style**

Vùng ô + kiểu

**How to use** / Cách dùng

**Choose range and style; preview header, borders and number formats.**

Chọn vùng và kiểu; xem trước tiêu đề, viền và định dạng số.

**Expected output** / Kết quả dự kiến

**A numbered copy formatted as a table with a bold header; values unchanged.
More (Shift + click): J16 Conditional Format Manager; J23 Custom Table Templates**

Bản sao đánh số, định dạng bảng, tiêu đề in đậm; giá trị giữ nguyên.
Chức năng thêm (Shift + bấm): J16 Conditional Format Manager; J23 Custom Table Templates

**Example** / Ví dụ

**EngTools → Explorer → Auto Format Table**

## **Image Manager** / Quản lý hình ảnh

**Purpose** / Mục đích

**Insert pictures from a folder next to matching names.**

Chèn ảnh trong thư mục vào đúng dòng có tên tương ứng.

**Input** / Dữ liệu đầu vào

**Folder + key column + target range**

Thư mục + cột khóa + vùng đích

**How to use** / Cách dùng

**Match embedded PNG/JPEG files by exact filename stem; preview unmatched and duplicate keys.**

Ghép ảnh PNG/JPEG nhúng theo tên tệp; kiểm tra mã thiếu và trùng.

**Expected output** / Kết quả dự kiến

**A numbered copy with one picture placed for each matching name.
More (Shift + click): J03 Resize & Align Images; J24 Watermark & Stamp**

Bản sao đánh số, mỗi tên khớp có một ảnh.
Chức năng thêm (Shift + bấm): J03 Resize & Align Images; J24 Watermark & Stamp

**Example** / Ví dụ

**EngTools → Explorer → Image Manager**

## **Copy Multiple Ranges** / Sao chép nhiều vùng

**Purpose** / Mục đích

**Copy Multiple Ranges**

Sao chép nhiều vùng

**Input** / Dữ liệu đầu vào

**Ranges + destination + layout**

Các vùng + đích + bố cục

**How to use** / Cách dùng

**Select ranges and stack vertically or horizontally; check dimensions and collisions.**

Chọn vùng, ghép dọc hoặc ngang; kiểm tra kích thước và chồng lấn.

**Expected output** / Kết quả dự kiến

**A numbered copy with the selected ranges stacked into one block.**

Bản sao đánh số, các vùng đã chọn được xếp thành một khối.

**Example** / Ví dụ

**EngTools → Explorer → Copy Multiple Ranges**

## **Paste Special Plus** / Dán nâng cao

**Purpose** / Mục đích

**Paste Special Plus**

Dán nâng cao

**Input** / Dữ liệu đầu vào

**Source range + target + mode**

Vùng nguồn + đích + chế độ

**How to use** / Cách dùng

**Choose values, formats, transpose or skip blanks; preview destination footprint.**

Chọn giá trị, định dạng, chuyển vị hoặc bỏ ô trống; xem trước vùng đích.

**Expected output** / Kết quả dự kiến

**A numbered copy with values pasted as chosen (for example, transposed).**

Bản sao đánh số, dán theo kiểu đã chọn (ví dụ chuyển hàng thành cột).

**Example** / Ví dụ

**EngTools → Explorer → Paste Special Plus**

## **Insert Rows / Columns** / Chèn hàng hoặc cột

**Purpose** / Mục đích

**Insert Rows / Columns**

Chèn hàng hoặc cột

**Input** / Dữ liệu đầu vào

**Range + interval + count**

Vùng + khoảng cách + số lượng

**How to use** / Cách dùng

**Choose axis and interval; preview inserted positions and check worksheet bounds.**

Chọn hướng và khoảng cách; xem trước vị trí chèn và giới hạn sheet.

**Expected output** / Kết quả dự kiến

**A numbered copy with blank rows or columns inserted at the chosen interval.**

Bản sao đánh số, chèn dòng hoặc cột trống theo chu kỳ đã chọn.

**Example** / Ví dụ

**EngTools → Explorer → Insert Rows / Columns**

## **Advanced Numbering** / Đánh số nâng cao

**Purpose** / Mục đích

**Advanced Numbering**

Đánh số nâng cao

**Input** / Dữ liệu đầu vào

**Target + start + step + group**

Đích + số đầu + bước + nhóm

**How to use** / Cách dùng

**Set start, step, padding and optional group reset; preview text IDs.**

Đặt số đầu, bước, số chữ số và reset theo nhóm; xem trước mã text.

**Expected output** / Kết quả dự kiến

**A numbered copy with a new padded ID column.**

Bản sao đánh số, thêm cột mã số có đệm số 0.

**Example** / Ví dụ

**EngTools → Explorer → Advanced Numbering**

## **Cross Join** / Tạo tổ hợp

**Purpose** / Mục đích

**Cross Join**

Tạo tổ hợp

**Input** / Dữ liệu đầu vào

**Two or more lists**

Hai hoặc nhiều danh sách

**How to use** / Cách dùng

**Select lists; preview product of counts before generating combinations.**

Chọn danh sách; xem trước tích số lượng trước khi tạo tổ hợp.

**Expected output** / Kết quả dự kiến

**Every combination of the selected lists, one per row.**

Mọi tổ hợp của các danh sách đã chọn, mỗi tổ hợp một dòng.

**Example** / Ví dụ

**EngTools → Explorer → Cross Join**

## **Batch Notes** / Ghi chú hàng loạt

**Purpose** / Mục đích

**Batch Notes**

Ghi chú hàng loạt

**Input** / Dữ liệu đầu vào

**Cell range + note text**

Vùng ô + nội dung ghi chú

**How to use** / Cách dùng

**Add, replace or export legacy cell notes; preview existing notes and skip threaded comments.**

Thêm, thay hoặc xuất Notes; kiểm tra ghi chú cũ và bỏ threaded comments.

**Expected output** / Kết quả dự kiến

**A numbered copy with notes added to the selected cells.**

Bản sao đánh số, các ô đã chọn có ghi chú.

**Example** / Ví dụ

**EngTools → Explorer → Batch Notes**

## **Unit Conversion** / Đổi đơn vị

**Purpose** / Mục đích

**Unit Conversion**

Đổi đơn vị

**Input** / Dữ liệu đầu vào

**Values + dimension + from/to units**

Giá trị + đại lượng + đơn vị nguồn/đích

**How to use** / Cách dùng

**Choose compatible units and precision; reject incompatible dimensions.**

Chọn đơn vị tương thích và độ chính xác; từ chối khác đại lượng.

**Expected output** / Kết quả dự kiến

**A numbered copy with values converted to the chosen unit and precision.**

Bản sao đánh số, giá trị đã đổi sang đơn vị và số lẻ đã chọn.

**Example** / Ví dụ

**EngTools → Explorer → Unit Conversion**

## **Working Day Calculator** / Tính ngày làm việc

**Purpose** / Mục đích

**Working Day Calculator**

Tính ngày làm việc

**Input** / Dữ liệu đầu vào

**Dates + weekend + holiday list**

Ngày + cuối tuần + danh sách nghỉ

**How to use** / Cách dùng

**Choose count or offset; declare inclusive endpoints and holiday calendar.**

Chọn đếm hoặc cộng ngày; xác định quy tắc tính đầu cuối và lịch nghỉ.

**Expected output** / Kết quả dự kiến

**Working-day count or target date for each row.**

Số ngày làm việc hoặc ngày đích của từng dòng.

**Example** / Ví dụ

**EngTools → Explorer → Working Day Calculator**

## **Advanced Random Generator** / Tạo dữ liệu ngẫu nhiên

**Purpose** / Mục đích

**Advanced Random Generator**

Tạo dữ liệu ngẫu nhiên

**Input** / Dữ liệu đầu vào

**Mode + parameters + shape + seed**

Chế độ + tham số + kích thước + seed

**How to use** / Cách dùng

**Choose distribution, bounds, precision, count and uniqueness; preview fixed values before applying.**

Chọn phân phối, giới hạn, độ chính xác, số lượng và không trùng; xem trước giá trị cố định.

**Expected output** / Kết quả dự kiến

**Fixed random values (no formulas); the same seed repeats them.**

Giá trị ngẫu nhiên cố định (không công thức); cùng seed cho lại cùng kết quả.

**Example** / Ví dụ

**EngTools → Explorer → Advanced Random Generator**

## **Combine Files** / Gộp tệp

**Purpose** / Mục đích

**Append records from several compatible files and keep their source information.**

Gộp dữ liệu từ nhiều file cùng cấu trúc, giữ thông tin file nguồn.

**Input** / Dữ liệu đầu vào

**Folder of compatible CSV/XLSX/XLSM files**

Thư mục CSV/XLSX/XLSM tương thích

**How to use** / Cách dùng

**Choose folder and header aliases; review file log and skipped inputs.**

Chọn thư mục và alias cột; kiểm tra log và tệp bị bỏ qua.

**Expected output** / Kết quả dự kiến

**Combined table with file and row identifiers.**

Bảng gộp kèm tệp và số dòng nguồn.

**Example** / Ví dụ

**EngTools → Explorer → Combine Files**

## **Combine Worksheets** / Gộp trang tính

**Purpose** / Mục đích

**Append rows from worksheets in workbook tab order, with source sheet information.**

Gộp các bảng trong workbook theo thứ tự tab, kèm thông tin sheet nguồn.

**Input** / Dữ liệu đầu vào

**Selected worksheets with compatible headers**

Các sheet có tiêu đề tương thích

**How to use** / Cách dùng

**Choose sheets and combine in tab order; check source labels.**

Chọn sheet, gộp theo thứ tự tab và kiểm tra nguồn.

**Expected output** / Kết quả dự kiến

**Appended records with source identifiers.**

Các dòng gộp kèm thông tin nguồn.

**Example** / Ví dụ

**EngTools → Explorer → Combine Worksheets**

## **Split Data** / Tách dữ liệu

**Purpose** / Mục đích

**Split one table into separate sheets or files using a chosen key.**

Tách một bảng thành nhiều sheet hoặc file theo mã nhóm.

**Input** / Dữ liệu đầu vào

**Table; one or more key fields**

Bảng; một hoặc nhiều cột khóa

**How to use** / Cách dùng

**Choose grouping key and sheet/file option; review names.**

Chọn khóa nhóm và tùy chọn sheet/tệp; kiểm tra tên.

**Expected output** / Kết quả dự kiến

**Separate tables for each key group.**

Bảng riêng theo từng nhóm khóa.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Advanced Compare** / So sánh nâng cao

**Purpose** / Mục đích

**Compare two tables by unique key.**

So sánh hai bảng theo khóa duy nhất.

**Input** / Dữ liệu đầu vào

**Two tables with unique keys**

Hai bảng có khóa duy nhất

**How to use** / Cách dùng

**Select both tables and common keys; compare values.**

Chọn hai bảng và khóa chung; so sánh giá trị.

**Expected output** / Kết quả dự kiến

**Changed, added and missing records.**

Các dòng thay đổi, thêm và thiếu.

**Example** / Ví dụ

**ID  ·  Value / + ID  ·  Value / A  ·  10**

## **Compare with Tolerance** / So sánh theo sai số

**Purpose** / Mục đích

**Compare numeric values using an allowed tolerance instead of exact equality.**

So sánh số liệu theo mức sai lệch cho phép, thay vì yêu cầu bằng nhau tuyệt đối.

**Input** / Dữ liệu đầu vào

**Two key/value tables; absolute and relative tolerances**

Hai bảng khóa/giá trị; dung sai tuyệt đối và tương đối

**How to use** / Cách dùng

**Enter nonnegative tolerances; compare numeric values by unique key.**

Nhập dung sai không âm; so sánh theo khóa duy nhất.

**Expected output** / Kết quả dự kiến

**Left/right values, tolerance flag or missing key.**

Giá trị hai bên, cờ dung sai hoặc khóa thiếu.

**Example** / Ví dụ

**A  ·  B / + A  ·  B / 1|0 / → 1  ·  3  ·  4  ·  True**

## **Merge by Key** / Ghép theo khóa

**Purpose** / Mục đích

**Bring matching columns from a lookup table into the main table by key.**

Ghép thông tin từ bảng tham chiếu vào bảng chính theo mã chung.

**Input** / Dữ liệu đầu vào

**Primary table + lookup; common key**

Bảng chính và bảng tra; khóa chung

**How to use** / Cách dùng

**Choose tables and key fields; check duplicate lookup keys.**

Chọn bảng và cột khóa; kiểm tra khóa trùng ở bảng tra.

**Expected output** / Kết quả dự kiến

**Left-joined rows and unused lookup records.**

Dòng left join và bản ghi tra chưa dùng.

**Example** / Ví dụ

**ID  ·  Value / + ID  ·  Lot / A  ·  10**

## **Stack / Unstack** / Xếp chồng dữ liệu

**Purpose** / Mục đích

**Change a wide table into a long table, or reverse the transformation.**

Chuyển bảng nhiều cột thành bảng nhiều dòng hoặc chuyển ngược lại.

**Input** / Dữ liệu đầu vào

**ID columns, values; variable/value fields for unstack**

Cột ID, giá trị; cột biến/giá trị khi unstack

**How to use** / Cách dùng

**Choose stack or unstack; specify unique keys and fields.**

Chọn stack hoặc unstack; nhập khóa và cột duy nhất.

**Expected output** / Kết quả dự kiến

**Long or wide result table.**

Bảng dạng dài hoặc rộng.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Batch Rename Sheets** / Đổi tên hàng loạt

**Purpose** / Mục đích

**Assign display aliases to new working copies.**

Gán alias hiển thị cho bản sao mới.

**Input** / Dữ liệu đầu vào

**Selected EngTools working sheets; display prefix**

Các sheet làm việc EngTools; tiền tố hiển thị

**How to use** / Cách dùng

**Enter prefix and confirm; preserve numbered tab names.**

Nhập tiền tố và xác nhận; giữ tên tab đánh số.

**Expected output** / Kết quả dự kiến

**New copies with History display aliases, not renamed source tabs.**

Bản sao có alias trong History, không đổi tên tab nguồn.

**Example** / Ví dụ

**EngTools → Explorer → Batch Rename Sheets**

## **Worksheet Index** / Mục lục trang tính

**Purpose** / Mục đích

**List worksheets for review and navigation.**

Liệt kê sheet để kiểm tra và điều hướng.

**Input** / Dữ liệu đầu vào

**Open workbook**

Workbook đang mở

**How to use** / Cách dùng

**Open Worksheet Index; review listed sheet names.**

Mở Worksheet Index, xem tên sheet.

**Expected output** / Kết quả dự kiến

**Sheet-name list; navigation links require final validation.
More (Shift + click): J25 Table of Contents**

Danh sách tên sheet; liên kết điều hướng cần kiểm chứng cuối.
Chức năng thêm (Shift + bấm): J25 Table of Contents

**Example** / Ví dụ

**EngTools → Explorer → Worksheet Index**

## **Batch PDF Export** / Xuất PDF hàng loạt

**Purpose** / Mục đích

**Export selected sheets or print areas to PDF without overwriting existing files.**

Xuất các sheet hoặc vùng in đã chọn sang PDF, không ghi đè file cũ.

**Input** / Dữ liệu đầu vào

**Selected sheets or report ranges; destination folder**

Sheet hoặc vùng báo cáo; thư mục đích

**How to use** / Cách dùng

**Confirm print areas and export location.**

Xác nhận vùng in và nơi lưu.

**Expected output** / Kết quả dự kiến

**PDF output files; review pagination and names.**

Tệp PDF; kiểm tra phân trang và tên.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **CSV Export** / Xuất CSV

**Purpose** / Mục đích

**Export a table as UTF-8 CSV.**

Xuất bảng thành CSV UTF-8.

**Input** / Dữ liệu đầu vào

**Table range; destination folder**

Vùng bảng; thư mục đích

**How to use** / Cách dùng

**Select data and export; review formula-like text handling.**

Chọn dữ liệu và xuất; kiểm tra text giống công thức.

**Expected output** / Kết quả dự kiến

**CSV file with escaped fields.**

Tệp CSV với trường được escape.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Snapshot & Compare** / Ảnh chụp và so sánh

**Purpose** / Mục đích

**Compare two snapshots by key.**

So sánh hai snapshot theo khóa.

**Input** / Dữ liệu đầu vào

**Original and comparison table; unique keys**

Bảng gốc và bảng so sánh; khóa duy nhất

**How to use** / Cách dùng

**Select both snapshots and common keys; compare values.**

Chọn hai bản và khóa chung, so sánh giá trị.

**Expected output** / Kết quả dự kiến

**Changed, added and missing records; review formula coverage.**

Dòng đổi, thêm, thiếu; kiểm tra phạm vi công thức.

**Example** / Ví dụ

**ID  ·  Value / + ID  ·  Value / A  ·  10**

## **Workbook Cleanup** / Dọn sổ làm việc

**Purpose** / Mục đích

**Reset formatting on a controlled copy.**

Đặt lại định dạng trên bản sao kiểm soát.

**Input** / Dữ liệu đầu vào

**Selected rectangle, up to 100,000 cells**

Vùng chữ nhật, tối đa 100.000 ô

**How to use** / Cách dùng

**Create cleanup copy; review retained values and supported formulas.**

Tạo bản sao làm sạch; kiểm tra giá trị và công thức hỗ trợ.

**Expected output** / Kết quả dự kiến

**Numbered copy with reset formatting.**

Bản sao đánh số đã đặt lại định dạng.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Sheet Manager** / Quản lý trang tính

**Purpose** / Mục đích

**Navigate to a visible worksheet.**

Đi đến sheet đang hiển thị.

**Input** / Dữ liệu đầu vào

**Open workbook; visible target sheet name**

Workbook đang mở; tên sheet hiển thị

**How to use** / Cách dùng

**Enter the target name and navigate.**

Nhập tên sheet cần đến.

**Expected output** / Kết quả dự kiến

**Target visible sheet activated; no rename.
More (Shift + click): J26 Sheet Protection Manager**

Sheet hiển thị được mở; không đổi tên.
Chức năng thêm (Shift + bấm): J26 Sheet Protection Manager

**Example** / Ví dụ

**EngTools → Explorer → Sheet Manager**

## **Batch File Converter** / Đổi định dạng tệp

**Purpose** / Mục đích

**Convert CSV files to XLSX.**

Chuyển CSV sang XLSX.

**Input** / Dữ liệu đầu vào

**Folder of CSV files; output folder**

Thư mục CSV và thư mục đích

**How to use** / Cách dùng

**Choose input and destination; confirm conversion.**

Chọn nguồn và đích; xác nhận chuyển đổi.

**Expected output** / Kết quả dự kiến

**XLSX exports from CSV; other formats unsupported.**

Tệp XLSX từ CSV; chưa hỗ trợ định dạng khác.

**Example** / Ví dụ

**EngTools → Explorer → Batch File Converter**

## **Column Mapping** / Ánh xạ cột

**Purpose** / Mục đích

**Map headers to consistent names.**

Đổi tiêu đề cột theo tên thống nhất.

**Input** / Dữ liệu đầu vào

**Table; one new header per existing column**

Bảng; mỗi cột một tên mới

**How to use** / Cách dùng

**Enter unique new headers in order, separated by vertical bars.**

Nhập tên duy nhất theo thứ tự, cách bằng dấu gạch đứng.

**Expected output** / Kết quả dự kiến

**Copy with mapped column names.**

Bản sao có tên cột đã ánh xạ.

**Example** / Ví dụ

**A  ·  B / ID|Measure / → 1  ·  3**

## **Batch Print Setup** / Thiết lập in hàng loạt

**Purpose** / Mục đích

**Batch Print Setup**

Thiết lập in hàng loạt

**Input** / Dữ liệu đầu vào

**Selected sheets + print options**

Sheet chọn + tùy chọn in

**How to use** / Cách dùng

**Preview orientation, margins, scaling and print areas on working sheets.**

Xem trước hướng giấy, lề, tỷ lệ và vùng in trên sheet làm việc.

**Expected output** / Kết quả dự kiến

**A numbered copy with print area, orientation, margins and scaling set.**

Bản sao đánh số đã đặt vùng in, hướng giấy, lề và tỷ lệ.

**Example** / Ví dụ

**EngTools → Explorer → Batch Print Setup**

## **Hyperlink Manager** / Quản lý liên kết

**Purpose** / Mục đích

**Hyperlink Manager**

Quản lý liên kết

**Input** / Dữ liệu đầu vào

**Range + link mapping**

Vùng + ánh xạ liên kết

**How to use** / Cách dùng

**Preview link creation or edits; inspect addresses without opening external targets.**

Xem trước tạo/sửa liên kết; kiểm tra địa chỉ mà không mở đích ngoài.

**Expected output** / Kết quả dự kiến

**A numbered copy whose first-column cells link to the chosen sheet and cell.**

Bản sao đánh số, ô ở cột đầu liên kết đến sheet và ô đã chọn.

**Example** / Ví dụ

**EngTools → Explorer → Hyperlink Manager**

## **File & Folder Inventory** / Danh mục tệp thư mục

**Purpose** / Mục đích

**File & Folder Inventory**

Danh mục tệp thư mục

**Input** / Dữ liệu đầu vào

**Folder + recursion option**

Thư mục + tùy chọn đệ quy

**How to use** / Cách dùng

**List names, extensions, sizes and paths; bound depth and skip reparse points.**

Liệt kê tên, đuôi, dung lượng và đường dẫn; giới hạn độ sâu, bỏ reparse point.

**Expected output** / Kết quả dự kiến

**A file list with names, extensions, sizes and paths from the chosen folder.**

Danh sách tệp gồm tên, phần mở rộng, dung lượng và đường dẫn.

**Example** / Ví dụ

**EngTools → Explorer → File & Folder Inventory**

## **Formula Inconsistency** / Công thức khác mẫu

**Purpose** / Mục đích

**Find formulas differing from nearby patterns.**

Tìm công thức khác mẫu lân cận.

**Input** / Dữ liệu đầu vào

**Selected formula block**

Vùng công thức

**How to use** / Cách dùng

**Compare each formula with matching vertical neighbors.**

So công thức với hai ô liền kề dọc có mẫu giống nhau.

**Expected output** / Kết quả dự kiến

**Addresses of differing formula patterns.**

Địa chỉ ô có mẫu công thức khác.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Hardcoded Cell Detection** / Phát hiện hằng số

**Purpose** / Mục đích

**Find manually entered values inside a block that should contain formulas.**

Tìm các ô nhập số thủ công xen giữa vùng đáng lẽ phải dùng công thức.

**Input** / Dữ liệu đầu vào

**Formula region with constants**

Vùng công thức có hằng số

**How to use** / Cách dùng

**Inspect constants between matching vertical formulas.**

Kiểm tra ô hằng giữa hai công thức dọc giống nhau.

**Expected output** / Kết quả dự kiến

**Addresses of suspected hardcoded cells.**

Địa chỉ ô nghi nhập cứng.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Missing Formula** / Thiếu công thức

**Purpose** / Mục đích

**Find blank cells that interrupt a repeated formula pattern.**

Tìm ô trống bị thiếu công thức giữa các dòng có cùng quy luật tính.

**Input** / Dữ liệu đầu vào

**Formula block with blank gaps**

Vùng công thức có ô trống

**How to use** / Cách dùng

**Check true blanks between matching vertical formulas.**

Kiểm tra ô trống giữa hai công thức dọc giống nhau.

**Expected output** / Kết quả dự kiến

**Addresses of suspected missing formulas.**

Địa chỉ ô nghi thiếu công thức.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Formula Heatmap** / Bản đồ công thức

**Purpose** / Mục đích

**Distinguish formula cells from other cells.**

Phân biệt ô công thức với ô khác.

**Input** / Dữ liệu đầu vào

**Selected cell range**

Vùng ô đã chọn

**How to use** / Cách dùng

**Run formula/type audit and review color legend.**

Chạy kiểm tra công thức/kiểu ô và xem chú giải màu.

**Expected output** / Kết quả dự kiến

**Color-coded formula versus other cells on copy, with audit list.**

Bản sao phân màu ô công thức/ô khác, kèm danh sách.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Error Scanner** / Quét lỗi

**Purpose** / Mục đích

**Find spreadsheet errors and show their exact cell locations.**

Tìm lỗi công thức và chỉ rõ địa chỉ từng ô bị lỗi.

**Input** / Dữ liệu đầu vào

**Selected cells**

Vùng ô

**How to use** / Cách dùng

**Scan for Excel error values; inspect addresses and types.**

Quét giá trị lỗi Excel; xem địa chỉ và loại lỗi.

**Expected output** / Kết quả dự kiến

**List of detected errors.**

Danh sách lỗi phát hiện.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **External Link Scanner** / Liên kết ngoài

**Purpose** / Mục đích

**Flag possible external references in formulas.**

Đánh dấu công thức nghi tham chiếu ngoài.

**Input** / Dữ liệu đầu vào

**Selected formulas**

Công thức đã chọn

**How to use** / Cách dùng

**Scan formula text for possible external references; do not refresh links.**

Quét text công thức tìm tham chiếu ngoài; không refresh link.

**Expected output** / Kết quả dự kiến

**Suspected external-reference addresses; not a connection inventory.**

Địa chỉ nghi tham chiếu ngoài; không phải danh sách connection.

**Example** / Ví dụ

**EngTools → Explorer → External Link Scanner**

## **Hidden Data Inspector** / Dữ liệu ẩn

**Purpose** / Mục đích

**Find cells in hidden rows or columns.**

Tìm ô nằm trong dòng/cột ẩn.

**Input** / Dữ liệu đầu vào

**Selected cells in hidden rows or columns**

Vùng có dòng/cột ẩn

**How to use** / Cách dùng

**Inspect hidden-row/column flags without unhiding data.**

Kiểm tra trạng thái ẩn mà không mở ẩn dữ liệu.

**Expected output** / Kết quả dự kiến

**Hidden-cell addresses within selection.**

Địa chỉ ô ẩn trong vùng chọn.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Hardcoded Number in Formula** / Số trong công thức

**Purpose** / Mục đích

**Find numbers written directly inside formulas that may need review or parameterization.**

Tìm số nhập trực tiếp trong công thức để xem có nên chuyển thành tham số riêng.

**Input** / Dữ liệu đầu vào

**Selected formulas**

Công thức đã chọn

**How to use** / Cách dùng

**Scan numeric literals; review possible hardcoded constants.**

Quét số viết trực tiếp; kiểm tra hằng số nghi ngờ.

**Expected output** / Kết quả dự kiến

**Addresses and candidate numeric literals; not automatic corrections.**

Địa chỉ và số nghi nhập cứng; không tự sửa.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Formula to Value** / Cố định giá trị

**Purpose** / Mục đích

**Freeze calculated results as values on a working copy.**

Chuyển kết quả công thức thành giá trị cố định trên bản sao làm việc.

**Input** / Dữ liệu đầu vào

**Calculated formula range**

Vùng công thức đã tính

**How to use** / Cách dùng

**Confirm working copy; freeze selected calculated values.**

Xác nhận bản sao; cố định giá trị đã tính.

**Expected output** / Kết quả dự kiến

**Values instead of selected formulas on copy.**

Giá trị thay công thức trên bản sao.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Reference Switch** / Đổi kiểu tham chiếu

**Purpose** / Mục đích

**Switch cell references between relative, absolute and mixed forms.**

Chuyển tham chiếu ô giữa dạng tương đối, tuyệt đối và hỗn hợp.

**Input** / Dữ liệu đầu vào

**Simple local A1 formulas within selection**

Công thức A1 đơn giản trong vùng chọn

**How to use** / Cách dùng

**Choose absolute, relative, row or column; confirm preview.**

Chọn absolute, relative, row hoặc column; xác nhận preview.

**Expected output** / Kết quả dự kiến

**Supported references updated on copy; unsupported formulas refused.
More (Shift + click): J10 Formula Token Replace**

Tham chiếu hỗ trợ đổi trên bản sao; từ chối công thức không hỗ trợ.
Chức năng thêm (Shift + bấm): J10 Formula Token Replace

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Formula Dependency** / Quan hệ công thức

**Purpose** / Mục đích

**Trace supported local formula precedents.**

Truy vết ô nguồn của công thức cục bộ hỗ trợ.

**Input** / Dữ liệu đầu vào

**Selected local formulas**

Công thức cục bộ đã chọn

**How to use** / Cách dùng

**Trace supported references; inspect unresolved expressions and cycles.**

Truy vết tham chiếu hỗ trợ; xem biểu thức chưa giải được và vòng lặp.

**Expected output** / Kết quả dự kiến

**Local precedent edges and unresolved references; not workbook-wide tracing.**

Quan hệ ô nguồn cục bộ và tham chiếu chưa giải; không quét cả workbook.

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Workbook Audit Report** / Báo cáo kiểm tra

**Purpose** / Mục đích

**Summarize selected-range audit findings.**

Tổng hợp kết quả audit vùng chọn.

**Input** / Dữ liệu đầu vào

**Selected cell block**

Vùng ô đã chọn

**How to use** / Cách dùng

**Review formula gaps, constants, errors and external-reference flags.**

Kiểm tra thiếu công thức, hằng số, lỗi và dấu hiệu tham chiếu ngoài.

**Expected output** / Kết quả dự kiến

**Audit findings with addresses and evidence.
More (Shift + click): J20 Workbook Statistics**

Kết quả audit kèm địa chỉ và bằng chứng.
Chức năng thêm (Shift + bấm): J20 Workbook Statistics

**Example** / Ví dụ

**X  ·  Y / 1  ·  —**

## **Named Range Manager** / Quản lý vùng tên

**Purpose** / Mục đích

**Named Range Manager**

Quản lý vùng tên

**Input** / Dữ liệu đầu vào

**Workbook + named ranges**

Workbook + vùng tên

**How to use** / Cách dùng

**List scope and references; flag broken names; edit only explicitly selected safe names.**

Liệt kê phạm vi và tham chiếu; đánh dấu tên lỗi; chỉ sửa tên an toàn đã chọn.

**Expected output** / Kết quả dự kiến

**A list of named ranges with scope, reference and broken flag.**

Danh sách Name gồm phạm vi, tham chiếu và cờ lỗi.

**Example** / Ví dụ

**EngTools → Explorer → Named Range Manager**

## **Formula Generator** / Tạo công thức

**Purpose** / Mục đích

**Formula Generator**

Tạo công thức

**Input** / Dữ liệu đầu vào

**Supported formula template + mapped columns**

Mẫu công thức hỗ trợ + cột ánh xạ

**How to use** / Cách dùng

**Choose a fixed allowlisted template and preview formulas before writing to copy.**

Chọn mẫu cố định được phép và xem trước công thức trước khi ghi bản sao.

**Expected output** / Kết quả dự kiến

**A numbered copy with a formula column added (for example =B2*C2).**

Bản sao đánh số, thêm cột công thức (ví dụ =B2*C2).

**Example** / Ví dụ

**EngTools → Explorer → Formula Generator**

## **Quick Statistics** / Thống kê nhanh

**Purpose** / Mục đích

**Get a quick summary of the size, center and spread of a numeric sample.**

Xem nhanh số mẫu, giá trị trung bình và độ phân tán của dữ liệu đo.

**Input** / Dữ liệu đầu vào

**Numeric columns**

Các cột số

**How to use** / Cách dùng

**Select measurements and run summary.**

Chọn dữ liệu đo và chạy thống kê.

**Expected output** / Kết quả dự kiến

**n, mean, median, sample SD, range and quartiles.**

n, mean, median, SD mẫu, range và tứ phân vị.

**Example** / Ví dụ

**CTQ / → A  ·  5  ·  3  ·  3  ·  1.5811388300841898  ·  1  ·  5  ·  4  ·  2  ·  4**

## **Data Profiling** / Hồ sơ dữ liệu

**Purpose** / Mục đích

**Check data types, blanks, errors and unique values before analysis.**

Kiểm tra kiểu dữ liệu, ô trống, lỗi và giá trị khác nhau trước khi phân tích.

**Input** / Dữ liệu đầu vào

**Table with headers**

Bảng có tiêu đề

**How to use** / Cách dùng

**Profile each column before analysis.**

Kiểm tra từng cột trước phân tích.

**Expected output** / Kết quả dự kiến

**Counts by type, blanks, errors and distinct valid values.**

Số lượng theo kiểu, ô trống, lỗi và giá trị hợp lệ khác nhau.

**Example** / Ví dụ

**A / → A  ·  3  ·  1  ·  1  ·  0  ·  1  ·  2**

## **Descriptive Statistics Report** / Thống kê mô tả

**Purpose** / Mục đích

**Summarize distribution and spread per measure.**

Tổng hợp phân bố và độ phân tán từng đại lượng.

**Input** / Dữ liệu đầu vào

**Numeric columns**

Các cột số

**How to use** / Cách dùng

**Select measures; calculate descriptive statistics and mean CI.**

Chọn dữ liệu đo; tính thống kê mô tả và CI trung bình.

**Expected output** / Kết quả dự kiến

**Summary of distribution, spread and 95% mean interval.**

Phân bố, độ phân tán và khoảng 95% của mean.

**Example** / Ví dụ

**CTQ / → A  ·  5  ·  3  ·  3  ·  1.5811388300841898  ·  1  ·  5  ·  4  ·  2  ·  4**

## **Histogram** / Biểu đồ tần suất

**Purpose** / Mục đích

**Show the distribution of measurements by counting values in intervals.**

Xem dữ liệu đo tập trung ở đâu thông qua tần số theo từng khoảng.

**Input** / Dữ liệu đầu vào

**One numeric measurement column**

Một cột số đo

**How to use** / Cách dùng

**Run histogram; review intervals and counts.**

Chạy histogram, kiểm tra khoảng và tần số.

**Expected output** / Kết quả dự kiến

**Frequency table and histogram; counts sum to n.**

Bảng tần số và histogram; tổng bằng n.

**Example** / Ví dụ

**CTQ / 1**

## **Boxplot by Group** / Biểu đồ hộp

**Purpose** / Mục đích

**Compare group medians and IQR.**

So sánh median và IQR theo nhóm.

**Input** / Dữ liệu đầu vào

**Numeric value; optional group column**

Giá trị số; cột nhóm tùy chọn

**How to use** / Cách dùng

**Compare median and IQR by group; review flagged points.**

So median và IQR theo nhóm; xem điểm bị đánh dấu.

**Expected output** / Kết quả dự kiến

**IQR result table; full boxplot not confirmed.**

Bảng IQR; boxplot đầy đủ chưa xác nhận.

**Example** / Ví dụ

**A / 1**

## **Dot Plot** / Biểu đồ chấm

**Purpose** / Mục đích

**Display each observation as a dot, stacking repeated values.**

Hiển thị từng giá trị bằng một chấm, xếp chồng khi nhiều giá trị giống nhau.

**Input** / Dữ liệu đầu vào

**One numeric column**

Một cột số

**How to use** / Cách dùng

**Run dot plot; stack identical readings.**

Chạy dot plot; xếp chồng giá trị trùng.

**Expected output** / Kết quả dự kiến

**Dot plot and stack positions.**

Dot plot và vị trí chồng điểm.

**Example** / Ví dụ

**A / → 1  ·  1  ·  2**

## **Scatter Plot** / Biểu đồ phân tán

**Purpose** / Mục đích

**Plot paired X and Y values to see how two variables relate.**

Vẽ các cặp X và Y để quan sát mối liên hệ giữa hai đại lượng; báo dòng thiếu dữ liệu.

**Input** / Dữ liệu đầu vào

**Two numeric columns X and Y**

Hai cột số X và Y

**How to use** / Cách dùng

**Select paired data; review excluded incomplete rows.**

Chọn dữ liệu cặp; xem dòng thiếu bị loại.

**Expected output** / Kết quả dự kiến

**Scatter plot and excluded-row list.**

Scatter plot và danh sách dòng bị loại.

**Example** / Ví dụ

**A  ·  B / → 1  ·  3**

## **Correlation Matrix** / Ma trận tương quan

**Purpose** / Mục đích

**Measure pairwise linear correlation.**

Đo tương quan tuyến tính từng cặp.

**Input** / Dữ liệu đầu vào

**Two or more numeric columns**

Từ hai cột số

**How to use** / Cách dùng

**Compute pairwise Pearson correlations; review complete-pair counts.**

Tính Pearson từng cặp; kiểm tra số cặp đầy đủ.

**Expected output** / Kết quả dự kiến

**Pairwise r and n; not a causality claim.**

r và n theo cặp; không kết luận nhân quả.

**Example** / Ví dụ

**A  ·  B / → A  ·  B  ·  5  ·  1**

## **Outlier Detection** / Ngoại lệ

**Purpose** / Mục đích

**Flag unusual observations for investigation without automatically deleting them.**

Đánh dấu giá trị bất thường để kiểm tra, không tự xóa dữ liệu.

**Input** / Dữ liệu đầu vào

**Numeric value; optional group**

Giá trị số; nhóm tùy chọn

**How to use** / Cách dùng

**Review IQR-based flags; investigate before excluding values.**

Xem cờ IQR; điều tra trước khi loại dữ liệu.

**Expected output** / Kết quả dự kiến

**Outlier flags, not automatic deletion.**

Cờ outlier, không tự xóa.

**Example** / Ví dụ

**A / 1**

## **Normality Test** / Kiểm định chuẩn

**Purpose** / Mục đích

**Check whether a sample is consistent with a normal distribution using a statistical test.**

Kiểm tra dữ liệu có phù hợp với phân bố chuẩn bằng kiểm định thống kê.

**Input** / Dữ liệu đầu vào

**At least three nonconstant numeric readings**

Ít nhất ba số đo không đồng nhất

**How to use** / Cách dùng

**Run fitted-normal Anderson–Darling check; interpret p with context.**

Kiểm tra Anderson–Darling cho normal fit; xem p theo bối cảnh.

**Expected output** / Kết quả dự kiến

**AD statistic and adjusted p-value.**

Thống kê AD và p-value đã hiệu chỉnh.

**Example** / Ví dụ

**CTQ / 1**

## **Probability Plot** / Biểu đồ xác suất

**Purpose** / Mục đích

**Compare ordered observations with theoretical normal quantiles in a probability plot.**

So sánh các giá trị đo đã sắp xếp với phân vị lý thuyết của phân bố chuẩn.

**Input** / Dữ liệu đầu vào

**Numeric readings**

Dữ liệu đo dạng số

**How to use** / Cách dùng

**Compare ordered values with normal quantiles.**

So giá trị đã sắp với phân vị chuẩn.

**Expected output** / Kết quả dự kiến

**Normal probability plot.**

**Example** / Ví dụ

**CTQ / → -1.2815515655446004  ·  1**

## **Distribution Fitting** / Khớp phân phối

**Purpose** / Mục đích

**Compare normal and lognormal fits.**

So sánh fit normal và lognormal.

**Input** / Dữ liệu đầu vào

**At least three nonconstant readings; positive for lognormal**

Ít nhất ba số đo không đồng nhất; dương cho lognormal

**How to use** / Cách dùng

**Compare normal and lognormal fits; check AD p.**

So normal và lognormal; kiểm tra AD p.

**Expected output** / Kết quả dự kiến

**Fitted parameters and fit diagnostics; no Weibull fit.**

Tham số và đánh giá fit; chưa có Weibull.

**Example** / Ví dụ

**CTQ / → Normal  ·  3  ·  1.4142135623730951**

## **Confidence Interval** / Khoảng tin cậy

**Purpose** / Mục đích

**Estimate uncertainty around a sample mean or proportion.**

Ước lượng độ bất định của giá trị trung bình hoặc tỷ lệ.

**Input** / Dữ liệu đầu vào

**Numeric measurements**

Dữ liệu đo dạng số

**How to use** / Cách dùng

**Type mean or proportion, then review the 95% interval.**

Nhập mean hoặc proportion rồi xem khoảng 95%.

**Expected output** / Kết quả dự kiến

**Mean: 95% t interval. Proportion (0/1 data): 95% Wilson interval.**

Trung bình: khoảng t 95%. Tỷ lệ (dữ liệu 0/1): khoảng Wilson 95%.

**Example** / Ví dụ

**CTQ / 1**

## **Run Chart** / Biểu đồ diễn biến

**Purpose** / Mục đích

**Plot readings in time order to reveal shifts and trends around the median.**

Vẽ dữ liệu theo thứ tự thời gian để quan sát xu hướng và dịch chuyển quanh trung vị.

**Input** / Dữ liệu đầu vào

**Numeric readings in time order**

Số đo theo thứ tự thời gian

**How to use** / Cách dùng

**Confirm row order; plot readings against median.**

Xác nhận thứ tự dòng; vẽ theo median.

**Expected output** / Kết quả dự kiến

**Run chart, median and tie flags.**

Run chart, median và cờ giá trị bằng nhau.

**Example** / Ví dụ

**CTQ / → 2  ·  1  ·  3  ·  False**

## **Multi-Vari Chart** / Biến thiên đa yếu tố

**Purpose** / Mục đích

**Compare variation within parts, between parts and over time.**

So sánh biến thiên trong cùng chi tiết, giữa các chi tiết và theo thời gian.

**Input** / Dữ liệu đầu vào

**Measurement, Part, Time columns**

Cột Measurement, Part, Time

**How to use** / Cách dùng

**Compare means and ranges by part/time combination.**

So mean và range theo tổ hợp part/time.

**Expected output** / Kết quả dự kiến

**Multi-vari summary and plot; missing combinations shown.**

Tổng hợp multi-vari và biểu đồ; hiện tổ hợp thiếu.

**Example** / Ví dụ

**A  ·  B  ·  C / 1  ·  p  ·  t**

## **Chart Style Manager** / Định dạng biểu đồ

**Purpose** / Mục đích

**Chart Style Manager**

Định dạng biểu đồ

**Input** / Dữ liệu đầu vào

**Selected charts + style**

Biểu đồ chọn + kiểu

**How to use** / Cách dùng

**Apply consistent font, legend and dimensions; preserve series and axes.**

Đồng bộ font, chú giải và kích thước; giữ series và trục.

**Expected output** / Kết quả dự kiến

**Charts on the copy resized and styled consistently.**

Biểu đồ trên bản sao được chỉnh cùng kích thước và kiểu.

**Example** / Ví dụ

**EngTools → Explorer → Chart Style Manager**

## **Control Chart Wizard** / Chọn biểu đồ kiểm soát

**Purpose** / Mục đích

**Choose the appropriate control chart for measurements, defective units or defect counts.**

Chọn loại biểu đồ kiểm soát phù hợp với dữ liệu đo, số sản phẩm lỗi hoặc số lỗi.

**Input** / Dữ liệu đầu vào

**Ordered measurements or attribute counts; subgroup/exposure as needed**

Số đo hoặc dữ liệu thuộc tính có thứ tự; nhóm/mức kiểm tra nếu cần

**How to use** / Cách dùng

**Confirm data type, collection order and recommended chart.**

Xác nhận loại dữ liệu, thứ tự và chart được đề xuất.

**Expected output** / Kết quả dự kiến

**Selected control chart, limits and signals.**

Control chart, giới hạn và tín hiệu.

**Example** / Ví dụ

**Sequence, Measurement / Seed 121**

## **I-MR Chart** / Biểu đồ I-MR

**Purpose** / Mục đích

**Monitor individual readings and their moving ranges in time order.**

Theo dõi từng giá trị đo và độ chênh giữa hai lần đo liên tiếp theo thời gian.

**Input** / Dữ liệu đầu vào

**Individual measurements in time order**

Số đo đơn theo thời gian

**How to use** / Cách dùng

**Confirm measurement and order columns; run I-MR.**

Xác nhận cột đo và thứ tự; chạy I-MR.

**Expected output** / Kết quả dự kiến

**Individuals and moving-range charts with signals.**

Biểu đồ I và MR cùng tín hiệu.

**Example** / Ví dụ

**Sequence, Measurement / Seed 121**

## **Xbar-R Chart** / Biểu đồ Xbar-R

**Purpose** / Mục đích

**Monitor the average and range within each subgroup of equal size.**

Theo dõi trung bình và khoảng biến thiên của từng nhóm mẫu có cùng cỡ mẫu.

**Input** / Dữ liệu đầu vào

**Equal subgroups of 2–10 measurements**

Nhóm bằng nhau, 2–10 số đo mỗi nhóm

**How to use** / Cách dùng

**Map subgroup and order; review Xbar and R charts.**

Chọn nhóm và thứ tự; xem Xbar và R.

**Expected output** / Kết quả dự kiến

**Subgroup means, ranges and control limits.**

Mean, range từng nhóm và giới hạn kiểm soát.

**Example** / Ví dụ

**X1  ·  X2  ·  X3  ·  X4  ·  X5**

## **Xbar-S Chart** / Biểu đồ Xbar-S

**Purpose** / Mục đích

**Monitor changes in subgroup averages and sample standard deviations over time.**

Theo dõi sự thay đổi của trung bình và độ lệch chuẩn trong từng nhóm mẫu theo thời gian.

**Input** / Dữ liệu đầu vào

**Subgroups with at least two measurements each**

Mỗi nhóm ít nhất hai số đo

**How to use** / Cách dùng

**Map subgroup and order; review Xbar and S charts.**

Chọn nhóm và thứ tự; xem Xbar và S.

**Expected output** / Kết quả dự kiến

**Subgroup means, SD and control limits.**

Mean, SD từng nhóm và giới hạn kiểm soát.

**Example** / Ví dụ

**Sequence  ·  Measurement  ·  Batch / 1  ·  9  ·  1**

## **p/np Chart** / Biểu đồ p/np

**Purpose** / Mục đích

**Monitor the proportion or count of defective units in inspected samples.**

Theo dõi tỷ lệ hoặc số sản phẩm không đạt trong các mẫu kiểm tra.

**Input** / Dữ liệu đầu vào

**Defective units, inspected units and order**

Số sản phẩm lỗi, số kiểm tra và thứ tự

**How to use** / Cách dùng

**Use p for fraction, np for fixed sample size.**

Dùng p cho tỷ lệ, np khi cỡ mẫu cố định.

**Expected output** / Kết quả dự kiến

**Attribute chart and signals for defective units.**

Control chart và tín hiệu cho sản phẩm lỗi.

**Example** / Ví dụ

**Sequence  ·  Defectives  ·  Size / 1  ·  0  ·  10**

## **c/u Chart** / Biểu đồ c/u

**Purpose** / Mục đích

**Monitor defect counts or defect rates while accounting for inspection exposure.**

Theo dõi số lỗi hoặc tỷ lệ lỗi, có xét đến số đơn vị hoặc cơ hội kiểm tra.

**Input** / Dữ liệu đầu vào

**Defect counts, opportunities/exposure and order**

Số lỗi, số cơ hội/mức kiểm tra và thứ tự

**How to use** / Cách dùng

**Use c for constant exposure; u for defects per unit.**

Dùng c khi mức kiểm tra cố định; u cho tỷ suất lỗi.

**Expected output** / Kết quả dự kiến

**Defect-count or rate chart with control limits.**

Chart số lỗi hoặc tỷ suất cùng giới hạn.

**Example** / Ví dụ

**Sequence  ·  Defects  ·  Size / 1  ·  1  ·  2**

## **Nelson Rules** / Quy tắc Nelson

**Purpose** / Mục đích

**Flag control-chart patterns that may indicate a non-random process change.**

Phát hiện mẫu điểm bất thường trên biểu đồ kiểm soát để điều tra thay đổi quá trình.

**Input** / Dữ liệu đầu vào

**Ordered control-chart data and rules 1–8**

Dữ liệu SPC có thứ tự và rule 1–8

**How to use** / Cách dùng

**Select Nelson rules; review matched point windows.**

Chọn Nelson Rules; kiểm tra chuỗi điểm vi phạm.

**Expected output** / Kết quả dự kiến

**Rule-specific signal flags; investigate causes.**

Cờ theo từng rule; điều tra nguyên nhân.

**Example** / Ví dụ

**Sequence, Measurement / Seed 121**

## **Phase I / Phase II** / Giai đoạn I và II

**Purpose** / Mục đích

**Establish control limits from a reviewed baseline, then monitor new data using those limits.**

Thiết lập giới hạn kiểm soát từ dữ liệu nền đã xem xét, sau đó dùng giới hạn này theo dõi dữ liệu mới.

**Input** / Dữ liệu đầu vào

**Baseline observations, exclusions and new data**

Dữ liệu baseline, điểm loại và dữ liệu mới

**How to use** / Cách dùng

**Document exclusions; freeze eligible limits for Phase II.**

Ghi lý do loại; cố định giới hạn đủ điều kiện cho Phase II.

**Expected output** / Kết quả dự kiến

**Baseline limits and monitoring signals.**

Giới hạn baseline và tín hiệu theo dõi.

**Example** / Ví dụ

**Sequence, Measurement / Seed 121**

## **Update Chart** / Cập nhật biểu đồ

**Purpose** / Mục đích

**Add new measurements to an existing study and refresh its chart and signals.**

Thêm dữ liệu đo mới vào nghiên cứu đã có rồi cập nhật biểu đồ và tín hiệu.

**Input** / Dữ liệu đầu vào

**Identified frozen study + eligible new observations**

Study đã freeze và số đo mới hợp lệ

**How to use** / Cách dùng

**Select existing baseline and new data; confirm order.**

Chọn baseline và dữ liệu mới; xác nhận thứ tự.

**Expected output** / Kết quả dự kiến

**Updated signals using registered baseline limits.**

Tín hiệu mới theo giới hạn baseline đã lưu.

**Example** / Ví dụ

**EngTools → Explorer → Update Chart**

## **Staged Control Chart** / Kiểm soát theo giai đoạn

**Purpose** / Mục đích

**Analyze separately marked process stages with their own control limits.**

Phân tích từng giai đoạn quá trình với giới hạn kiểm soát riêng.

**Input** / Dữ liệu đầu vào

**Ordered measurements with contiguous stage labels**

Số đo có thứ tự và nhãn stage liên tục

**How to use** / Cách dùng

**Map stages; check each stage separately.**

Chọn stage; kiểm tra riêng từng stage.

**Expected output** / Kết quả dự kiến

**Stage-specific control limits and signals.**

Giới hạn kiểm soát và tín hiệu theo stage.

**Example** / Ví dụ

**Sequence  ·  Measurement  ·  Stage / 1  ·  10  ·  A**

## **EWMA**

**Purpose** / Mục đích

**Use a smoothed control chart to detect small persistent process shifts.**

Dùng biểu đồ trung bình trọng số để phát hiện dịch chuyển nhỏ kéo dài.

**Input** / Dữ liệu đầu vào

**Numeric sequence; mean, SD, lambda and L**

Chuỗi số; mean, SD, lambda và L

**How to use** / Cách dùng

**Enter reference and smoothing/limit parameters.**

Nhập tham chiếu, hệ số làm trơn và giới hạn.

**Expected output** / Kết quả dự kiến

**EWMA values, time-varying limits and signals.**

EWMA, giới hạn theo thời gian và tín hiệu.

**Example** / Ví dụ

**CTQ / 0|1|1|3 / → 1  ·  1  ·  -3  ·  3**

## **CUSUM**

**Purpose** / Mục đích

**Accumulate deviations from a target to detect persistent process shifts.**

Cộng dồn sai lệch so với mục tiêu để phát hiện dịch chuyển kéo dài.

**Input** / Dữ liệu đầu vào

**Numeric sequence; mean, SD, k and h**

Chuỗi số; mean, SD, k và h

**How to use** / Cách dùng

**Enter standardized reference allowance and threshold.**

Nhập mức tham chiếu và ngưỡng chuẩn hóa.

**Expected output** / Kết quả dự kiến

**Positive/negative CUSUM traces and signals.**

CUSUM dương/âm và tín hiệu.

**Example** / Ví dụ

**CTQ / 0|1|0.5|5 / → 1  ·  0.5  ·  0  ·  5  ·  -5**

## **Process Capability** / Năng lực quá trình

**Purpose** / Mục đích

**Assess how measured values fit specification limits, comparing short-term and overall variation.**

Đánh giá dữ liệu đo so với dung sai, so sánh năng lực ngắn hạn và biến thiên tổng thể.

**Input** / Dữ liệu đầu vào

**Measurements, LSL/USL and subgroup/order fields**

Số đo, LSL/USL và cột nhóm/thứ tự

**How to use** / Cách dùng

**Enter valid specs; check stability and distribution before interpreting.**

Nhập spec hợp lệ; kiểm tra ổn định và phân bố trước kết luận.

**Expected output** / Kết quả dự kiến

**Capability indices, histogram and warnings; verdict may be withheld.**

Chỉ số năng lực, histogram và cảnh báo; có thể chưa kết luận.

**Example** / Ví dụ

**Measurement  ·  LSL  ·  USL  ·  Target / 100.699  ·  96  ·  104  ·  100**

## **Multiple Cpk Analysis** / Nhiều chỉ số Cpk

**Purpose** / Mục đích

**Evaluate several measured characteristics together using each one's own specification limits.**

Đánh giá nhiều đặc tính đo cùng lúc, mỗi đặc tính dùng dung sai riêng.

**Input** / Dữ liệu đầu vào

**Multiple numeric CTQ columns; LSL:USL for each**

Nhiều cột CTQ số; LSL:USL cho từng cột

**How to use** / Cách dùng

**Specify each CTQ limit pair in column order.**

Nhập cặp giới hạn theo thứ tự cột.

**Expected output** / Kết quả dự kiến

**Separate within/overall estimates per CTQ.**

Ước lượng within/overall riêng từng CTQ.

**Example** / Ví dụ

**CTQ / 0:6 / → A  ·  5  ·  3  ·  1.5811388300841898  ·  1  ·  0.8862269254527579**

## **Capability Snapshot** / Tóm tắt năng lực

**Purpose** / Mục đích

**View capability results, the distribution and important warnings in one concise report.**

Xem chỉ số năng lực, phân bố và cảnh báo quan trọng trong một báo cáo gọn.

**Input** / Dữ liệu đầu vào

**Measurements with declared specs and study order**

Số đo có spec và thứ tự study

**How to use** / Cách dùng

**Run capability and review the snapshot context.**

Chạy capability; xem bối cảnh báo cáo snapshot.

**Expected output** / Kết quả dự kiến

**Capability report, histogram, assumptions and warnings.**

Báo cáo năng lực, histogram, giả định và cảnh báo.

**Example** / Ví dụ

**Measurement, LSL / USL / Seed 121**

## **One-sided Capability** / Năng lực một phía

**Purpose** / Mục đích

**Evaluate capability when the product has only an upper or lower specification limit.**

Đánh giá năng lực khi sản phẩm chỉ có một giới hạn kỹ thuật trên hoặc dưới.

**Input** / Dữ liệu đầu vào

**Numeric measurements; only LSL or USL**

Số đo; chỉ LSL hoặc USL

**How to use** / Cách dùng

**Enter one valid specification limit, not an invented second limit.**

Nhập một giới hạn hợp lệ; không tự đặt giới hạn còn lại.

**Expected output** / Kết quả dự kiến

**One-sided indices; no two-sided Cp/Cpk verdict.**

Chỉ số một phía; không kết luận Cp/Cpk hai phía.

**Example** / Ví dụ

**Sequence  ·  Measurement  ·  USL / 1  ·  10  ·  15**

## **Non-normal Capability** / Phân phối phi chuẩn

**Purpose** / Mục đích

**Assess performance using a lognormal fit.**

Đánh giá performance theo fit lognormal.

**Input** / Dữ liệu đầu vào

**At least 100 positive measurements; valid specs**

Ít nhất 100 số đo dương; spec hợp lệ

**How to use** / Cách dùng

**Fit lognormal; stop if the log-scale normality check rejects fit.**

Fit lognormal; dừng nếu kiểm tra normal trên log không đạt.

**Expected output** / Kết quả dự kiến

**Quantile-based ratios and observed PPM; lognormal only.**

Tỷ số theo phân vị và PPM quan sát; chỉ lognormal.

**Example** / Ví dụ

**A / 3:20 / 4.513009160399771**

## **Observed & Expected PPM** / PPM thực tế và dự kiến

**Purpose** / Mục đích

**Compare the actual count outside specification with the model's estimated defect rate.**

So sánh tỷ lệ vượt dung sai quan sát được với tỷ lệ lỗi ước tính từ mô hình.

**Input** / Dữ liệu đầu vào

**Numeric measurements and specification limits**

Số đo và giới hạn spec

**How to use** / Cách dùng

**Run capability; distinguish observed defects from fitted tail estimates.**

Chạy capability; tách lỗi quan sát khỏi ước lượng đuôi phân bố.

**Expected output** / Kết quả dự kiến

**Observed PPM; expected PPM only when model is valid.**

PPM quan sát; PPM kỳ vọng chỉ khi mô hình phù hợp.

**Example** / Ví dụ

**Measurement, LSL / USL / Seed 121**

## **Multi-group Capability** / Năng lực theo nhóm

**Purpose** / Mục đích

**Calculate capability separately for each lot, machine or selected group.**

Tính năng lực riêng theo lot, máy hoặc nhóm đã chọn.

**Input** / Dữ liệu đầu vào

**Measurements, grouping keys and applicable specs**

Số đo, khóa nhóm và spec áp dụng

**How to use** / Cách dùng

**Map groups; verify each group uses applicable limits.**

Chọn nhóm; xác nhận giới hạn cho từng nhóm.

**Expected output** / Kết quả dự kiến

**Separate group capability summaries and warnings.**

Tổng hợp năng lực và cảnh báo riêng từng nhóm.

**Example** / Ví dụ

**Sequence  ·  Measurement  ·  LSL  ·  USL  ·  Lot / 1  ·  10  ·  5  ·  15  ·  A**

## **Capability Ranking** / Xếp hạng năng lực

**Purpose** / Mục đích

**Rank comparable capability studies so you can review the weakest ones first.**

Xếp hạng các nghiên cứu năng lực có thể so sánh để ưu tiên nhóm yếu nhất.

**Input** / Dữ liệu đầu vào

**Multiple CTQ columns with comparable specification sidedness**

Nhiều cột CTQ có cùng kiểu giới hạn một/hai phía

**How to use** / Cách dùng

**Enter limits per column; compare like-for-like within indices.**

Nhập giới hạn từng cột; so chỉ số within tương đương.

**Expected output** / Kết quả dự kiến

**Ascending capability ranking; verify comparability.**

Xếp hạng tăng dần; kiểm tra tính so sánh được.

**Example** / Ví dụ

**CTQ / 0:6 / → A  ·  5  ·  3  ·  1.5811388300841898  ·  1  ·  0.8862269254527579**

## **Capability Confidence Interval** / Khoảng tin cậy năng lực

**Purpose** / Mục đích

**Show uncertainty around capability estimates rather than relying on a single index.**

Hiển thị độ không chắc chắn của chỉ số năng lực thay vì chỉ nhìn một giá trị.

**Input** / Dữ liệu đầu vào

**Measurements, two-sided specs, confidence level**

Số đo, spec hai phía, mức tin cậy

**How to use** / Cách dùng

**Run capability; check sample size and model assumptions.**

Chạy capability; kiểm tra cỡ mẫu và giả định.

**Expected output** / Kết quả dự kiến

**Pp/Ppk intervals when supported; small-sample warnings.**

CI của Pp/Ppk khi hỗ trợ; cảnh báo mẫu nhỏ.

**Example** / Ví dụ

**Measurement, LSL / USL / Seed 121**

## **Statistical Validity Check** / Kiểm tra điều kiện

**Purpose** / Mục đích

**Check whether a capability conclusion is supported by stable, sufficient and suitable data.**

Kiểm tra dữ liệu có đủ, ổn định và phù hợp trước khi kết luận về năng lực quá trình.

**Input** / Dữ liệu đầu vào

**Measurements, order/subgroup and specification limits**

Số đo, thứ tự/nhóm và giới hạn spec

**How to use** / Cách dùng

**Inspect sufficiency, stability, normality and limits.**

Kiểm tra đủ mẫu, ổn định, normality và giới hạn.

**Expected output** / Kết quả dự kiến

**Validity warnings and withheld verdict when unsuitable.**

Cảnh báo và chưa kết luận nếu không phù hợp.

**Example** / Ví dụ

**Measurement, LSL / USL / Seed 121**

## **Calculation Details** / Chi tiết tính toán

**Purpose** / Mục đích

**Review reported calculation details.**

Kiểm tra chi tiết tính được báo cáo.

**Input** / Dữ liệu đầu vào

**Capability study input and settings**

Dữ liệu và cài đặt capability

**How to use** / Cách dùng

**Run or inspect calculation output; review reported constants and estimates.**

Chạy hoặc xem kết quả tính; kiểm tra hằng số và ước lượng.

**Expected output** / Kết quả dự kiến

**Calculation details available in report; verify method notes.**

Chi tiết tính trong báo cáo; kiểm tra ghi chú phương pháp.

**Example** / Ví dụ

**Measurement, LSL / USL / Seed 121**

## **MSA Study Generator** / Thiết kế MSA

**Purpose** / Mục đích

**Create a measurement collection table with every required part, operator and trial.**

Tạo bảng thu thập dữ liệu MSA đầy đủ chi tiết, người đo và lần đo.

**Input** / Dữ liệu đầu vào

**Part, operator and trial counts; seed**

Số part, operator, trial và seed

**How to use** / Cách dùng

**Set study size and seed; generate collection design.**

Nhập quy mô study và seed; tạo bảng thu thập.

**Expected output** / Kết quả dự kiến

**Randomized Part/Operator/Trial/Measurement table.**

Bảng Part/Operator/Trial/Measurement ngẫu nhiên.

**Example** / Ví dụ

**Part, Operator, Trial, Measurement / Seed 121**

## **Randomized Measurement Order** / Thứ tự đo ngẫu nhiên

**Purpose** / Mục đích

**Randomize the measurement order to reduce the influence of a fixed sequence.**

Xáo trộn thứ tự đo để giảm ảnh hưởng của trình tự đo cố định.

**Input** / Dữ liệu đầu vào

**Study table and seed**

Bảng study và seed

**How to use** / Cách dùng

**Shuffle study rows with a reproducible seed.**

Xáo trộn dòng study bằng seed có thể lặp lại.

**Expected output** / Kết quả dự kiến

**Randomized measurement order with source rows.**

Thứ tự đo ngẫu nhiên kèm dòng nguồn.

**Example** / Ví dụ

**CTQ / 42 / 1**

## **Gage R&R ANOVA**

**Purpose** / Mục đích

**Separate repeatability, operator effects and part-to-part variation using a crossed ANOVA study.**

Tách biến thiên do lặp lại phép đo, người đo và khác biệt giữa các chi tiết bằng ANOVA.

**Input** / Dữ liệu đầu vào

**Part, Operator, Trial, Measurement; balanced crossed data**

Part, Operator, Trial, Measurement; crossed cân bằng

**How to use** / Cách dùng

**Map columns and tolerance if applicable; review ANOVA and GRR.**

Chọn cột và dung sai nếu áp dụng; xem ANOVA và GRR.

**Expected output** / Kết quả dự kiến

**Variance components, %GRR, ndc and study warnings.**

Thành phần phương sai, %GRR, ndc và cảnh báo.

**Example** / Ví dụ

**Part, Operator, Trial, Measurement / Seed 121**

## **Gage R&R Average & Range** / Gage R&R trung bình và khoảng

**Purpose** / Mục đích

**Estimate measurement-system variation with the average-and-range method.**

Ước lượng biến thiên của hệ thống đo bằng phương pháp trung bình và khoảng biến thiên.

**Input** / Dữ liệu đầu vào

**Balanced crossed study; 2–10 operators and repeats**

Crossed study cân bằng; 2–10 người đo và lần lặp

**How to use** / Cách dùng

**Select study table; review range-method constants.**

Chọn bảng study; xem hằng số phương pháp range.

**Expected output** / Kết quả dự kiến

**EV, AV and GRR estimates with warnings.**

Ước lượng EV, AV, GRR và cảnh báo.

**Example** / Ví dụ

**Part  ·  Operator  ·  Trial  ·  Measurement / → 0.8862269254527579**

## **Attribute Agreement Analysis** / Độ nhất trí thuộc tính

**Purpose** / Mục đích

**Check how consistently inspectors classify samples, including agreement with a reference if available.**

Kiểm tra mức nhất quán khi người kiểm tra phân loại mẫu, kể cả so với chuẩn nếu có.

**Input** / Dữ liệu đầu vào

**Part, Operator, Trial, Assessed; optional Reference; 1 = good**

Part, Operator, Trial, Assessed; Reference tùy chọn; 1 = tốt

**How to use** / Cách dùng

**Select repeated binary ratings; add known reference if available.**

Chọn kết quả đánh giá nhị phân lặp; thêm chuẩn nếu có.

**Expected output** / Kết quả dự kiến

**Agreement counts; reference-based errors when available.**

Số lượng đồng thuận; lỗi theo chuẩn nếu có.

**Example** / Ví dụ

**Part  ·  Operator  ·  Trial  ·  Assessed  ·  Reference / → A  ·  1  ·  1  ·  0  ·  2  ·  2  ·  0  ·  0  ·  1  ·  —**

## **False Accept / False Reject** / Chấp nhận sai và loại sai

**Purpose** / Mục đích

**Separate false acceptance of bad units from false rejection of good units.**

Phân biệt sản phẩm lỗi bị chấp nhận nhầm và sản phẩm tốt bị loại nhầm.

**Input** / Dữ liệu đầu vào

**Part, Operator, Trial, Assessed and Reference; 1 = good**

Part, Operator, Trial, Assessed và Reference; 1 = tốt

**How to use** / Cách dùng

**Select repeated ratings with verified reference.**

Chọn đánh giá lặp có chuẩn xác minh.

**Expected output** / Kết quả dự kiến

**False-accept/reject counts and rates by operator.**

Số và tỷ lệ nhận nhầm/loại nhầm theo người đo.

**Example** / Ví dụ

**Part  ·  Operator  ·  Trial  ·  Assessed  ·  Reference / → A  ·  1  ·  1  ·  0  ·  2  ·  2  ·  0  ·  0  ·  1  ·  —**

## **Cohen / Fleiss Kappa** / Kappa

**Purpose** / Mục đích

**Measure two-rater agreement beyond chance.**

Đo mức đồng thuận hai người ngoài ngẫu nhiên.

**Input** / Dữ liệu đầu vào

**Two rating columns for the same items**

Hai cột đánh giá cùng đối tượng

**How to use** / Cách dùng

**Select paired ratings; calculate Cohen kappa.**

Chọn cặp đánh giá; tính Cohen kappa.

**Expected output** / Kết quả dự kiến

**Observed/expected agreement and Cohen kappa; not Fleiss.**

Đồng thuận quan sát/kỳ vọng và Cohen kappa; chưa có Fleiss.

**Example** / Ví dụ

**A  ·  B / → 1  ·  0.2  ·  1**

## **Bias Study** / Độ chệch

**Purpose** / Mục đích

**Estimate how far repeated measurements differ on average from a known reference.**

Đánh giá độ lệch trung bình của các lần đo so với giá trị chuẩn đã biết.

**Input** / Dữ liệu đầu vào

**Repeated readings of a known reference**

Số đo lặp của chuẩn đã biết

**How to use** / Cách dùng

**Enter reference value; compute signed bias.**

Nhập giá trị chuẩn; tính bias có dấu.

**Expected output** / Kết quả dự kiến

**Bias, sample SD and bias confidence interval.**

Bias, SD mẫu và CI bias.

**Example** / Ví dụ

**CTQ / 3 / → 0  ·  1.5811388300841898  ·  5**

## **Linearity Study** / Độ tuyến tính

**Purpose** / Mục đích

**Check whether measurement bias changes across the measuring range.**

Kiểm tra sai lệch của hệ thống đo có tăng hoặc giảm theo dải đo không.

**Input** / Dữ liệu đầu vào

**Reference and measured values across range**

Giá trị chuẩn và số đo trên dải đo

**How to use** / Cách dùng

**Compare measured minus reference versus reference.**

So hiệu số đo trừ chuẩn theo giá trị chuẩn.

**Expected output** / Kết quả dự kiến

**Bias-regression slope and intercept.**

Slope và intercept của hồi quy bias.

**Example** / Ví dụ

**A  ·  B / → 1  ·  1**

## **Stability Study** / Độ ổn định

**Purpose** / Mục đích

**Track a stable reference over time to detect changes in the measurement system.**

Theo dõi giá trị đo của mẫu chuẩn theo thời gian để phát hiện hệ thống đo thay đổi.

**Input** / Dữ liệu đầu vào

**Ordered repeated reference measurements**

Số đo chuẩn lặp theo thứ tự

**How to use** / Cách dùng

**Run control chart for reference readings over time.**

Chạy control chart theo thời gian.

**Expected output** / Kết quả dự kiến

**Stability chart, limits and signals.**

Stability chart, giới hạn và tín hiệu.

**Example** / Ví dụ

**Sequence, Measurement / Seed 121**

## **Type 1 Gage Study** / Năng lực thiết bị loại 1

**Purpose** / Mục đích

**Check a single gage's variation and bias relative to a reference and tolerance.**

Đánh giá độ phân tán và sai lệch của một thiết bị đo so với mẫu chuẩn và dung sai.

**Input** / Dữ liệu đầu vào

**Repeated readings, reference and tolerance**

Số đo lặp, chuẩn và dung sai

**How to use** / Cách dùng

**Enter reference and tolerance; review fixed 20% / 6s convention.**

Nhập chuẩn và dung sai; xem quy ước cố định 20% / 6s.

**Expected output** / Kết quả dự kiến

**Bias, Cg and Cgk estimates.**

Bias, Cg và Cgk.

**Example** / Ví dụ

**CTQ / 3|10 / → 0  ·  0.21081851067789195**

## **Nested Gage R&R** / Gage R&R lồng nhau

**Purpose** / Mục đích

**Analyze a nested measurement study when each operator measures different parts.**

Phân tích MSA dạng nested khi mỗi người đo sử dụng các chi tiết riêng.

**Input** / Dữ liệu đầu vào

**Part, Operator, Trial, Measurement; balanced nested data**

Part, Operator, Trial, Measurement; nested cân bằng

**How to use** / Cách dùng

**Check part IDs are unique to each operator; run nested model.**

Kiểm tra ID part riêng từng operator; chạy nested model.

**Expected output** / Kết quả dự kiến

**Nested variance and mean-square estimates.**

Ước lượng phương sai và mean square nested.

**Example** / Ví dụ

**Part  ·  Operator  ·  Trial  ·  Measurement / → 0.5**

## **Measurement Method Comparison** / So sánh phương pháp đo

**Purpose** / Mục đích

**Compare measurements from two methods on the same uniquely identified parts.**

So sánh hai phương pháp đo trên cùng chi tiết dựa vào mã nhận diện.

**Input** / Dữ liệu đầu vào

**Unique paired ID, Method A and B measurements**

ID cặp duy nhất, số đo Method A và B

**How to use** / Cách dùng

**Align methods by ID before running; compare paired differences.**

Ghép theo ID trước khi chạy; so chênh lệch theo cặp.

**Expected output** / Kết quả dự kiến

**Mean bias and agreement limits.**

Mean bias và giới hạn đồng thuận.

**Example** / Ví dụ

**Part  ·  Lab  ·  Line / → 2  ·  0  ·  2  ·  2**

## **Bland-Altman Plot** / Biểu đồ Bland-Altman

**Purpose** / Mục đích

**Plot the difference between two methods against their average to assess agreement.**

Vẽ độ chênh giữa hai phương pháp theo giá trị trung bình của từng cặp để đánh giá mức phù hợp.

**Input** / Dữ liệu đầu vào

**Unique paired ID, Method A and B measurements**

ID cặp duy nhất, số đo Method A và B

**How to use** / Cách dùng

**Run Bland–Altman; review B−A against pair mean.**

Chạy Bland–Altman; xem B−A theo mean cặp.

**Expected output** / Kết quả dự kiến

**Bias, agreement limits and plot.**

Bias, giới hạn đồng thuận và biểu đồ.

**Example** / Ví dụ

**Part  ·  Lab  ·  Line / → 2  ·  0  ·  2  ·  2**

## **Deming Regression** / Hồi quy Deming

**Purpose** / Mục đích

**Fit a line between two measurement methods when both have measurement error.**

Ước lượng đường quan hệ giữa hai phương pháp đo khi cả hai đều có sai số đo.

**Input** / Dữ liệu đầu vào

**Unique paired ID, X/Y measurements; error-variance ratio Y/X**

ID cặp duy nhất, số đo X/Y; tỷ số phương sai sai số Y/X

**How to use** / Cách dùng

**Enter positive variance ratio and fit Deming regression.**

Nhập tỷ số dương và fit Deming regression.

**Expected output** / Kết quả dự kiến

**Slope and intercept for errors-in-variables model.**

Slope và intercept của mô hình sai số hai biến.

**Example** / Ví dụ

**Part  ·  Lab  ·  Line / 1 / → 1  ·  2**

## **MSA Diagnosis** / Chẩn đoán MSA

**Purpose** / Mục đích

**Identify which measurement variation is largest and what should be investigated first.**

Xác định thành phần biến thiên đo lường lớn nhất để biết cần kiểm tra yếu tố nào trước.

**Input** / Dữ liệu đầu vào

**Balanced crossed MSA study and settings**

MSA crossed cân bằng và cài đặt

**How to use** / Cách dùng

**Review GRR components, ndc and study warnings.**

Xem thành phần GRR, ndc và cảnh báo study.

**Expected output** / Kết quả dự kiến

**MSA variance diagnosis; investigate dominant sources.**

Chẩn đoán phương sai MSA; điều tra nguồn chính.

**Example** / Ví dụ

**Part, Operator, Trial, Measurement / Seed 121**

## **Statistical Test Wizard** / Chọn kiểm định

**Purpose** / Mục đích

**Choose between paired and independent t-tests.**

Chọn paired hoặc independent t-test.

**Input** / Dữ liệu đầu vào

**Two complete numeric columns**

Hai cột số đầy đủ

**How to use** / Cách dùng

**Choose paired or independent samples; confirm test.**

Chọn mẫu ghép cặp hoặc độc lập; xác nhận test.

**Expected output** / Kết quả dự kiến

**Paired or Welch t-test results.**

Kết quả paired hoặc Welch t-test.

**Example** / Ví dụ

**Before  ·  After / 1  ·  3**

## **One-Sample t-test** / Kiểm định t một mẫu

**Purpose** / Mục đích

**Check whether a sample mean differs from a specified target value.**

Kiểm tra giá trị trung bình của mẫu có khác mục tiêu đã đặt hay không.

**Input** / Dữ liệu đầu vào

**One numeric column; hypothesized mean**

Một cột số; mean giả thuyết

**How to use** / Cách dùng

**Enter target mean; run two-sided t-test.**

Nhập mean mục tiêu; chạy t-test hai phía.

**Expected output** / Kết quả dự kiến

**Difference, t, df, p and 95% CI.**

Chênh lệch, t, df, p và CI 95%.

**Example** / Ví dụ

**CTQ / 3 / → 0  ·  0  ·  4  ·  1**

## **Two-Sample t-test** / Kiểm định t hai mẫu

**Purpose** / Mục đích

**Compare the means of two independent groups, such as two suppliers.**

So sánh trung bình của hai nhóm độc lập, chẳng hạn dữ liệu từ hai nhà cung cấp.

**Input** / Dữ liệu đầu vào

**Two complete independent numeric columns of equal length**

Hai cột số độc lập đầy đủ, cùng độ dài

**How to use** / Cách dùng

**Select both groups; run two-sided Welch t-test.**

Chọn hai nhóm; chạy Welch t-test hai phía.

**Expected output** / Kết quả dự kiến

**Mean difference, t, df, p and 95% CI.**

Chênh lệch mean, t, df, p và CI 95%.

**Example** / Ví dụ

**A  ·  B / 1  ·  3**

## **Paired t-test** / Kiểm định t ghép cặp

**Purpose** / Mục đích

**Compare before and after readings from the same matched items.**

So sánh kết quả trước và sau của cùng các chi tiết đã ghép cặp.

**Input** / Dữ liệu đầu vào

**Two numeric columns paired by row**

Hai cột số đã ghép theo dòng

**How to use** / Cách dùng

**Align pairs first; run two-sided paired t-test.**

Căn đúng cặp; chạy paired t-test hai phía.

**Expected output** / Kết quả dự kiến

**B−A difference, t, df, p and 95% CI.**

Chênh lệch B−A, t, df, p và CI 95%.

**Example** / Ví dụ

**A  ·  B / → 4  ·  5.656854249492381  ·  4**

## **One-Proportion Test** / Một tỷ lệ

**Purpose** / Mục đích

**Compare an observed success or defect proportion with a target proportion.**

So sánh tỷ lệ đạt hoặc tỷ lệ lỗi quan sát được với tỷ lệ mục tiêu.

**Input** / Dữ liệu đầu vào

**Successes and trials; null proportion between 0 and 1**

Số thành công và số thử; tỷ lệ giả thuyết giữa 0 và 1

**How to use** / Cách dùng

**Enter reference proportion; run exact binomial test.**

Nhập tỷ lệ tham chiếu; chạy exact binomial.

**Expected output** / Kết quả dự kiến

**Observed proportion, exact p and Wilson 95% CI.**

Tỷ lệ quan sát, exact p và Wilson CI 95%.

**Example** / Ví dụ

**Success  ·  Trials / 0.5 / → 0  ·  0.0625**

## **Two-Proportion Test** / Hai tỷ lệ

**Purpose** / Mục đích

**Compare proportions from two independent samples using their actual counts.**

So sánh tỷ lệ của hai mẫu độc lập dựa trên số đếm và cỡ mẫu thực tế.

**Input** / Dữ liệu đầu vào

**Two rows of successes and total trials**

Hai dòng số thành công và tổng số thử

**How to use** / Cách dùng

**Compare independent proportions; check expected counts.**

So hai tỷ lệ độc lập; kiểm tra tần số kỳ vọng.

**Expected output** / Kết quả dự kiến

**Difference, z, p and Newcombe interval; small-count warning.**

Chênh lệch, z, p và CI Newcombe; cảnh báo số nhỏ.

**Example** / Ví dụ

**Success  ·  Trials / → 0  ·  0  ·  1**

## **Chi-square** / Chi bình phương

**Purpose** / Mục đích

**Check whether two categorical variables are associated using a contingency table.**

Kiểm tra hai biến phân loại có liên hệ với nhau không bằng bảng chéo tần số.

**Input** / Dữ liệu đầu vào

**2×2 contingency table of counts**

Bảng tần số 2×2

**How to use** / Cách dùng

**Run Pearson chi-square; review minimum expected count.**

Chạy Pearson chi-square; xem tần số kỳ vọng nhỏ nhất.

**Expected output** / Kết quả dự kiến

**Chi-square statistic and p-value.**

Thống kê chi-square và p-value.

**Example** / Ví dụ

**A  ·  B / → 0  ·  1**

## **Fisher Exact** / Fisher chính xác

**Purpose** / Mục đích

**Compare two categorical groups using Fisher's exact test, useful for small counts.**

So sánh hai nhóm phân loại bằng kiểm định Fisher exact, phù hợp khi số đếm nhỏ.

**Input** / Dữ liệu đầu vào

**2×2 contingency table of counts**

Bảng tần số 2×2

**How to use** / Cách dùng

**Run two-sided probability-ordering Fisher exact test.**

Chạy Fisher exact hai phía theo thứ tự xác suất.

**Expected output** / Kết quả dự kiến

**Exact p-value and expected-count information.**

Exact p-value và thông tin tần số kỳ vọng.

**Example** / Ví dụ

**A  ·  B / 1  ·  9**

## **Variance Test** / Phương sai

**Purpose** / Mục đích

**Compare two sample variances with an F-test.**

So sánh phương sai hai mẫu bằng F-test.

**Input** / Dữ liệu đầu vào

**Two independent approximately normal numeric samples**

Hai mẫu số độc lập gần normal

**How to use** / Cách dùng

**Run two-sided F-test; check normality assumptions.**

Chạy F-test hai phía; kiểm tra giả định normality.

**Expected output** / Kết quả dự kiến

**Variance ratio F, df and p; not Levene.**

Tỷ số phương sai F, df và p; chưa có Levene.

**Example** / Ví dụ

**A  ·  B / → 1  ·  4  ·  4  ·  1**

## **One-way ANOVA** / ANOVA một yếu tố

**Purpose** / Mục đích

**Compare the means of several groups defined by one factor.**

So sánh trung bình của nhiều nhóm theo một yếu tố, chẳng hạn các máy khác nhau.

**Input** / Dữ liệu đầu vào

**Numeric response and one categorical factor**

Response số và một factor phân loại

**How to use** / Cách dùng

**Select columns; check independent groups and assumptions.**

Chọn cột; kiểm tra nhóm độc lập và giả định.

**Expected output** / Kết quả dự kiến

**ANOVA SS, df, MS, F, p and group sizes.**

ANOVA SS, df, MS, F, p và cỡ nhóm.

**Example** / Ví dụ

**A  ·  B / → A  ·  9  ·  1  ·  18**

## **Two-way ANOVA** / ANOVA hai yếu tố

**Purpose** / Mục đích

**Assess the effects of two factors and their interaction when the design supports it.**

Đánh giá ảnh hưởng của hai yếu tố và tương tác của chúng khi thiết kế thí nghiệm cho phép.

**Input** / Dữ liệu đầu vào

**Numeric response and two crossed factors; balanced repeats**

Response số và hai crossed factor; lặp cân bằng

**How to use** / Cách dùng

**Select balanced design; review main effects and interaction.**

Chọn design cân bằng; xem hiệu ứng chính và tương tác.

**Expected output** / Kết quả dự kiến

**Two-way ANOVA table with interaction.**

Bảng two-way ANOVA có interaction.

**Example** / Ví dụ

**A  ·  B  ·  C / 0  ·  0  ·  0**

## **Non-parametric Tests** / Phi tham số

**Purpose** / Mục đích

**Compare samples using ranks.**

So sánh các mẫu theo thứ hạng.

**Input** / Dữ liệu đầu vào

**Two numeric sample columns**

Hai cột mẫu số

**How to use** / Cách dùng

**Type independent, paired or kruskal to match the study design.**

Nhập independent, paired hoặc kruskal theo thiết kế thử nghiệm.

**Expected output** / Kết quả dự kiến

**Mann–Whitney (independent), Wilcoxon signed rank (paired) or Kruskal–Wallis; choose in the input box.**

Mann–Whitney (mẫu độc lập), Wilcoxon signed rank (mẫu cặp) hoặc Kruskal–Wallis; chọn ở hộp nhập.

**Example** / Ví dụ

**A  ·  B / → 0  ·  0.2452781168067728**

## **Linear Regression** / Hồi quy tuyến tính

**Purpose** / Mục đích

**Estimate how a response changes with one numeric predictor.**

Ước lượng kết quả thay đổi thế nào theo một biến số đầu vào.

**Input** / Dữ liệu đầu vào

**Numeric X and Y columns**

Cột X và Y dạng số

**How to use** / Cách dùng

**Fit a straight line; inspect residuals and assumptions.**

Fit đường thẳng; xem residual và giả định.

**Expected output** / Kết quả dự kiến

**Slope, intercept, r, R² and residual plot.**

Slope, intercept, r, R² và residual plot.

**Example** / Ví dụ

**A  ·  B / → 2  ·  1  ·  1  ·  5**

## **Multiple Regression** / Hồi quy bội

**Purpose** / Mục đích

**Estimate a response using several numeric predictors while checking model validity.**

Ước lượng kết quả theo nhiều biến đầu vào và kiểm tra tính phù hợp của mô hình.

**Input** / Dữ liệu đầu vào

**Numeric predictors followed by response; sufficient rows**

Các predictor số, response ở cuối; đủ dòng

**How to use** / Cách dùng

**Select table; fit QR regression and check rank.**

Chọn bảng; fit QR regression và kiểm tra rank.

**Expected output** / Kết quả dự kiến

**Coefficients and model results; reject rank-deficient input.**

Hệ số và kết quả; từ chối dữ liệu thiếu rank.

**Example** / Ví dụ

**A  ·  B  ·  C / → Intercept  ·  1  ·  3**

## **Sample Size & Power** / Cỡ mẫu và lực kiểm định

**Purpose** / Mục đích

**Estimate how many samples are needed to detect a meaningful difference at a chosen power.**

Ước lượng số mẫu cần để phát hiện mức chênh lệch có ý nghĩa với power đã chọn.

**Input** / Dữ liệu đầu vào

**Effect, SD, alpha, target power and number of groups**

Effect, SD, alpha, power mục tiêu và số nhóm

**How to use** / Cách dùng

**Enter supported one-mean or equal-group t-study parameters.**

Nhập tham số t-study một mean hoặc nhóm bằng cỡ mẫu.

**Expected output** / Kết quả dự kiến

**Required n per group and achieved power.**

n cần cho mỗi nhóm và power đạt được.

**Example** / Ví dụ

**CTQ / 1|2|0.05|0.8|1 / 1**

## **DOE** / Thiết kế thí nghiệm

**Purpose** / Mục đích

**Generate randomized two-level factorial designs.**

Tạo factorial design hai mức ngẫu nhiên.

**Input** / Dữ liệu đầu vào

**Factor count, replicates and seed**

Số factor, số lặp và seed

**How to use** / Cách dùng

**Generate randomized two-level full factorial runs.**

Tạo full factorial hai mức theo thứ tự ngẫu nhiên.

**Expected output** / Kết quả dự kiến

**Design matrix for data collection; response analysis pending.**

Ma trận thiết kế để thu dữ liệu; chưa phân tích response.

**Example** / Ví dụ

**CTQ / 3|2|121 / 1**

## **Pareto Chart** / Biểu đồ Pareto

**Purpose** / Mục đích

**Rank defect categories by frequency so you can focus on the largest contributors.**

Xếp hạng các dạng lỗi theo số lượng để ưu tiên những lỗi đóng góp nhiều nhất.

**Input** / Dữ liệu đầu vào

**Defect category and optional count/group fields**

Loại lỗi và cột count/nhóm tùy chọn

**How to use** / Cách dùng

**Select categories; review frequency and cumulative share.**

Chọn loại lỗi; xem tần số và tỷ lệ tích lũy.

**Expected output** / Kết quả dự kiến

**Pareto chart and vital-few categories.**

Pareto chart và nhóm lỗi ưu tiên.

**Example** / Ví dụ

**Category, Count / Seed 121**

## **Drill-down Pareto** / Phân rã Pareto

**Purpose** / Mục đích

**Break one defect category into its contributing lots, machines or subcategories.**

Chia nhỏ một dạng lỗi theo lot, máy hoặc nhóm nguyên nhân để tìm điểm tập trung.

**Input** / Dữ liệu đầu vào

**Parent category, child category and count; chosen parent**

Loại cha, loại con và count; chọn loại cha

**How to use** / Cách dùng

**Select parent; review child groups including missing labels.**

Chọn loại cha; xem nhóm con kể cả nhãn thiếu.

**Expected output** / Kết quả dự kiến

**Drill-down frequency ranking.**

Xếp hạng tần số chi tiết.

**Example** / Ví dụ

**A  ·  B  ·  C / a / → B  ·  2**

## **Weighted Pareto** / Pareto có trọng số

**Purpose** / Mục đích

**Rank defects by weighted impact rather than count alone.**

Xếp hạng lỗi theo mức ảnh hưởng có trọng số, thay vì chỉ theo số lượng.

**Input** / Dữ liệu đầu vào

**Category, count and nonnegative weight**

Loại lỗi, count và trọng số không âm

**How to use** / Cách dùng

**Multiply counts by explicit weights; compare impact.**

Nhân số lượng với trọng số rõ ràng; so tác động.

**Expected output** / Kết quả dự kiến

**Weighted Pareto and cumulative impact share.**

Pareto có trọng số và tỷ lệ tích lũy.

**Example** / Ví dụ

**A  ·  B  ·  C / → a  ·  10  ·  5  ·  —  ·  0.5555555555555556**

## **Fishbone Generator** / Sơ đồ xương cá

**Purpose** / Mục đích

**Organize possible causes into a fishbone diagram and retain their evidence status.**

Sắp xếp nguyên nhân khả dĩ theo sơ đồ xương cá, phân biệt giả thuyết và bằng chứng.

**Input** / Dữ liệu đầu vào

**6M, Cause, Status, Evidence or reason**

**How to use** / Cách dùng

**Enter causes and evidence status; review diagram.**

Nhập nguyên nhân và trạng thái bằng chứng; xem sơ đồ.

**Expected output** / Kết quả dự kiến

**Fishbone with suspected/verified/rejected causes; not root-cause proof.**

Fishbone với trạng thái nghi ngờ/xác minh/loại; không tự chứng minh root cause.

**Example** / Ví dụ

**6M  ·  Cause  ·  Status  ·  Evidence or reason / Machine  ·  Wear  ·  Suspected  ·  Check spindle**

## **Stratification Analysis** / Phân tầng

**Purpose** / Mục đích

**Compare defect rates across groups.**

So sánh tỷ suất lỗi theo nhóm.

**Input** / Dữ liệu đầu vào

**Group, defect count and exposure columns**

Nhóm, số lỗi và mức kiểm tra

**How to use** / Cách dùng

**Aggregate counts and exposure by group.**

Gộp số lỗi và mức kiểm tra theo nhóm.

**Expected output** / Kết quả dự kiến

**Group rates and denominator information.**

Tỷ suất từng nhóm kèm mẫu số.

**Example** / Ví dụ

**A  ·  B  ·  C / → a  ·  0.1  ·  3  ·  30**

## **Before/After Effectiveness** / Trước và sau

**Purpose** / Mục đích

**Compare paired before/after measurements.**

So sánh số đo trước/sau theo cặp.

**Input** / Dữ liệu đầu vào

**Two numeric columns paired before and after**

Hai cột số ghép cặp trước và sau

**How to use** / Cách dùng

**Align pairs; run paired comparison of after minus before.**

Căn đúng cặp; so chênh lệch sau trừ trước.

**Expected output** / Kết quả dự kiến

**Mean difference, CI and paired test results.**

Mean difference, CI và kết quả paired test.

**Example** / Ví dụ

**A  ·  B / → 4  ·  5.656854249492381**

## **Defect Heatmap** / Bản đồ lỗi

**Purpose** / Mục đích

**Compare defect rates by defect and group.**

So sánh tỷ suất theo lỗi và nhóm.

**Input** / Dữ liệu đầu vào

**Defect, machine/group, count and exposure columns**

Cột defect, machine/nhóm, count và mức kiểm tra

**How to use** / Cách dùng

**Aggregate by defect/group; compare rates.**

Gộp theo lỗi/nhóm; so tỷ suất.

**Expected output** / Kết quả dự kiến

**Rate table and bar chart; full matrix display unconfirmed.**

Bảng tỷ suất và bar chart; ma trận đầy đủ chưa xác nhận.

**Example** / Ví dụ

**A  ·  B  ·  C  ·  D / a  ·  b  ·  2  ·  0**

## **Trend Analysis** / Xu hướng

**Purpose** / Mục đích

**Track quality rates in chronological order.**

Theo dõi tỷ suất chất lượng theo thời gian.

**Input** / Dữ liệu đầu vào

**ISO period labels, defect count and exposure**

Nhãn kỳ ISO, số lỗi và mức kiểm tra

**How to use** / Cách dùng

**Aggregate by period; review date order and missing periods.**

Gộp theo kỳ; xem thứ tự ngày và kỳ thiếu.

**Expected output** / Kết quả dự kiến

**Chronological rate trend; verify gaps.**

Xu hướng tỷ suất theo thời gian; kiểm tra khoảng thiếu.

**Example** / Ví dụ

**A  ·  B  ·  C / → 2025-01-01  ·  0.2**

## **Quality Dashboard** / Bảng chất lượng

**Purpose** / Mục đích

**Summarize quality measurements and chart signals across selected characteristics or groups.**

Tổng hợp chỉ số chất lượng và tín hiệu biểu đồ của các đặc tính hoặc nhóm đã chọn.

**Input** / Dữ liệu đầu vào

**Measurement table, specs and selected groups**

Bảng số đo, spec và nhóm đã chọn

**How to use** / Cách dùng

**Map CTQ and groups; review stability and metrics.**

Chọn CTQ và nhóm; xem ổn định và chỉ số.

**Expected output** / Kết quả dự kiến

**Dashboard with linked metrics and charts on copy.**

Dashboard với chỉ số và chart liên kết trên bản sao.

**Example** / Ví dụ

**Sequence, Measurement / Seed 121**

## **AQL Sampling** / Lấy mẫu AQL

**Purpose** / Mục đích

**Evaluate inspection against an approved sampling plan.**

Đánh giá kiểm tra theo sampling plan đã duyệt.

**Input** / Dữ liệu đầu vào

**Approved single-sampling plan and actual inspection counts**

Sampling plan đơn được duyệt và kết quả kiểm thực tế

**How to use** / Cách dùng

**Enter revision, lot, n, Ac/Re and observed count or use approved lookup; never invent plan.**

Nhập revision, lot, n, Ac/Re và count hoặc tra bảng đã duyệt; không tự đặt plan.

**Expected output** / Kết quả dự kiến

**Sampling outcome or incomplete/required instruction; no shipment authorization.**

Kết quả lấy mẫu hoặc chưa đủ/cần hướng dẫn; không phải phép xuất hàng.

**Example** / Ví dụ

**PlanRevision  ·  LotSize  ·  SampleSize  ·  Ac  ·  Re  ·  Inspected  ·  Count / → TRAIN v1  ·  Reject**

## **Defect Concentration Analysis** / Tập trung lỗi

**Purpose** / Mục đích

**Rank defect frequency by location ID.**

Xếp hạng tần số lỗi theo ID vị trí.

**Input** / Dữ liệu đầu vào

**Location ID column; one row per defect occurrence**

Cột ID vị trí; mỗi dòng một lần lỗi

**How to use** / Cách dùng

**Count occurrences by location ID.**

Đếm số lần lỗi theo ID vị trí.

**Expected output** / Kết quả dự kiến

**Location frequency ranking; no XY spatial analysis yet.**

Xếp hạng tần số vị trí; chưa phân tích XY.

**Example** / Ví dụ

**A / → X  ·  2**

## **Screening Effectiveness** / Hiệu quả sàng lọc

**Purpose** / Mục đích

**Compare screening decisions with verified results to identify escapes and false rejects.**

So sánh kết quả sàng lọc với kết quả xác minh để tìm lỗi lọt và lỗi loại nhầm.

**Input** / Dữ liệu đầu vào

**Unique unit ID, screening result and verified result; 1 = good**

ID sản phẩm duy nhất, kết quả sàng lọc và xác minh; 1 = tốt

**How to use** / Cách dùng

**Align verification before running; leave unknown reference blank.**

Ghép kết quả xác minh trước chạy; để trống chuẩn chưa biết.

**Expected output** / Kết quả dự kiến

**Escapes, false rejects and unverified count.**

Lỗi lọt, loại nhầm và số chưa xác minh.

**Example** / Ví dụ

**A  ·  B  ·  C / → 1  ·  2  ·  1  ·  2  ·  1**

## **Save Preset** / Lưu cấu hình

**Purpose** / Mục đích

**Save validated analysis settings so you do not have to configure the same study again.**

Lưu cấu hình phân tích đã xác nhận để lần sau không phải nhập lại.

**Input** / Dữ liệu đầu vào

**Analysis settings and preset name**

Cài đặt phân tích và tên preset

**How to use** / Cách dùng

**Validate mappings/settings; save locally under a valid name.**

Kiểm tra mapping/cài đặt; lưu cục bộ với tên hợp lệ.

**Expected output** / Kết quả dự kiến

**Reusable local preset.**

Preset cục bộ tái sử dụng.

**Example** / Ví dụ

**EngTools → Explorer → Save Preset**

## **Run Preset** / Chạy cấu hình

**Purpose** / Mục đích

**Apply a saved analysis preset to a new table after checking required columns.**

Chạy lại cấu hình đã lưu trên bảng dữ liệu mới sau khi kiểm tra cột bắt buộc.

**Input** / Dữ liệu đầu vào

**Saved preset and compatible input table**

Preset đã lưu và bảng tương thích

**How to use** / Cách dùng

**Choose preset; verify required columns before running.**

Chọn preset; kiểm tra cột bắt buộc trước chạy.

**Expected output** / Kết quả dự kiến

**Result of validated preset run.**

Kết quả chạy preset đã xác thực.

**Example** / Ví dụ

**EngTools → Explorer → Run Preset**

## **Saved Workflow** / Quy trình đã lưu

**Purpose** / Mục đích

**Save a supported sequence of analysis steps so it can be repeated later.**

Lưu một chuỗi bước xử lý được hỗ trợ để tái sử dụng cho lần sau.

**Input** / Dữ liệu đầu vào

**Folder, inspection preset and supported workflow steps**

Thư mục, inspection preset và bước workflow hỗ trợ

**How to use** / Cách dùng

**Choose allowed sequence and required settings; verify inputs.**

Chọn chuỗi bước được phép và cài đặt; kiểm tra đầu vào.

**Expected output** / Kết quả dự kiến

**Reusable workflow/configuration and run output where supported.**

Workflow/cấu hình tái dùng và kết quả khi hỗ trợ.

**Example** / Ví dụ

**EngTools → Explorer → Saved Workflow**

## **Batch Processing** / Xử lý hàng loạt

**Purpose** / Mục đích

**Apply a validated workflow to multiple inputs and track each result separately.**

Áp dụng workflow đã xác nhận cho nhiều đầu vào, theo dõi riêng từng kết quả.

**Input** / Dữ liệu đầu vào

**Input folder and validated workflow**

Thư mục nguồn và workflow đã kiểm tra

**How to use** / Cách dùng

**Confirm input selection and destinations; review each file log.**

Xác nhận nguồn và đích; xem log từng tệp.

**Expected output** / Kết quả dự kiến

**Batch results with skipped/failed inputs identified.**

Kết quả batch kèm tệp bị bỏ qua/lỗi.

**Example** / Ví dụ

**EngTools → Explorer → Batch Processing**

## **Favorite Tools** / Yêu thích

**Purpose** / Mục đích

**Pin frequently used tools so they are easier to find.**

Ghim các công cụ thường dùng để mở nhanh từ danh sách yêu thích.

**Input** / Dữ liệu đầu vào

**Tool ID in Explorer**

ID tool trong Explorer

**How to use** / Cách dùng

**Pin or unpin a tool; open Favorites filter.**

Ghim hoặc bỏ ghim tool; mở bộ lọc Favorites.

**Expected output** / Kết quả dự kiến

**Saved favorite tool list.**

Danh sách tool yêu thích đã lưu.

**Example** / Ví dụ

**EngTools → Explorer → Favorite Tools**

## **Recent Tools** / Gần đây

**Purpose** / Mục đích

**Reopen tools from your recent successful actions.**

Mở lại các công cụ đã sử dụng thành công gần đây.

**Input** / Dữ liệu đầu vào

**Recently successful tool actions**

Tool đã chạy thành công gần đây

**How to use** / Cách dùng

**Open Recent Tools and select a recorded tool.**

Mở Recent Tools và chọn tool đã ghi.

**Expected output** / Kết quả dự kiến

**Recent tool list without raw workbook values.**

Danh sách gần đây, không chứa dữ liệu workbook gốc.

**Example** / Ví dụ

**EngTools → Explorer → Recent Tools**

## **Search Tool** / Tìm công cụ

**Purpose** / Mục đích

**Find a tool by name, acronym or task, even if you do not remember its full name.**

Tìm công cụ theo tên, chữ viết tắt hoặc công việc cần làm, không cần nhớ tên đầy đủ.

**Input** / Dữ liệu đầu vào

**Tool name, ID, acronym or keyword**

Tên, ID, viết tắt hoặc từ khóa tool

**How to use** / Cách dùng

**Type in search; filter and select the desired tool.**

Nhập tìm kiếm, lọc và chọn tool.

**Expected output** / Kết quả dự kiến

**Matching tool list; selection alone does not run it.**

Danh sách khớp; chọn chưa thực thi.

**Example** / Ví dụ

**EngTools → Explorer → Search Tool**

## **Custom Keyboard Shortcuts** / Phím tắt

**Purpose** / Mục đích

**Assign shortcuts inside the launcher and check for duplicate bindings.**

Gán phím tắt trong trình mở công cụ và kiểm tra trùng phím.

**Input** / Dữ liệu đầu vào

**Unused letter and tool ID**

Chữ cái chưa dùng và ID tool

**How to use** / Cách dùng

**Bind letter; enter slash plus letter in Explorer search.**

Gán chữ cái; nhập dấu / cùng chữ cái trong Explorer.

**Expected output** / Kết quả dự kiến

**Launcher shortcut, not a global keyboard hook.**

Shortcut của launcher, không phải phím tắt toàn hệ thống.

**Example** / Ví dụ

**EngTools → Explorer → Custom Keyboard Shortcuts**

## **Preview Before Apply** / Xem trước

**Purpose** / Mục đích

**Review selected data before applying a tool.**

Xem dữ liệu đã chọn trước khi chạy tool.

**Input** / Dữ liệu đầu vào

**Selected table or range**

Bảng hoặc vùng chọn

**How to use** / Cách dùng

**Open preview and inspect range, dimensions and copy policy.**

Mở preview, xem vùng, kích thước và quy tắc sao chép.

**Expected output** / Kết quả dự kiến

**Selection summary; no data edits.**

Tóm tắt vùng chọn; không sửa dữ liệu.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Safe Output** / Đầu ra an toàn

**Purpose** / Mục đích

**Review source and copy policy.**

Xem nguồn và quy tắc tạo bản sao.

**Input** / Dữ liệu đầu vào

**Selected table or range**

Bảng hoặc vùng chọn

**How to use** / Cách dùng

**Review source address and working-copy policy before run.**

Xem địa chỉ nguồn và quy tắc bản sao trước chạy.

**Expected output** / Kết quả dự kiến

**Safe-output summary; original unchanged.**

Tóm tắt safe output; giữ nguyên gốc.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Undo Last Operation** / Hoàn tác

**Purpose** / Mục đích

**Safely remove an eligible disposable copy.**

Xóa an toàn bản sao tạm đủ điều kiện.

**Input** / Dữ liệu đầu vào

**Last eligible disposable B13 copy in unsaved workbook**

Bản sao B13 tạm gần nhất đủ điều kiện trong workbook chưa lưu

**How to use** / Cách dùng

**Confirm exact unchanged copy; refuse if edited or dependencies uncertain.**

Xác nhận đúng bản sao chưa chỉnh; từ chối nếu đã sửa hoặc phụ thuộc chưa rõ.

**Expected output** / Kết quả dự kiến

**Removal only after safety checks; never general Excel Undo.**

Chỉ xóa sau kiểm tra an toàn; không phải Undo chung của Excel.

**Example** / Ví dụ

**EngTools → Explorer → Undo Last Operation**

## **Live Report** / Báo cáo động

**Purpose** / Mục đích

**Keep a report linked to its working data so supported metrics respond to edits.**

Giữ báo cáo liên kết với dữ liệu làm việc để chỉ số hỗ trợ tự cập nhật khi sửa số liệu.

**Input** / Dữ liệu đầu vào

**Supported analysis and working data range**

Phân tích hỗ trợ và vùng dữ liệu làm việc

**How to use** / Cách dùng

**Choose linked output; review formula and chart dependencies.**

Chọn output liên kết; xem phụ thuộc công thức/chart.

**Expected output** / Kết quả dự kiến

**Live report on copy; refresh/re-run if structure changes.**

Live report trên bản sao; chạy lại nếu đổi cấu trúc.

**Example** / Ví dụ

**Sequence, Measurement / Seed 121**

## **Standalone Report** / Báo cáo độc lập

**Purpose** / Mục đích

**Export a standalone report snapshot.**

Xuất snapshot báo cáo độc lập.

**Input** / Dữ liệu đầu vào

**Registered EngTools output and destination folder**

Kết quả EngTools đã đăng ký và thư mục đích

**How to use** / Cách dùng

**Export calculated values and chart pictures; inspect reopened file.**

Xuất giá trị đã tính và ảnh chart; kiểm tra tệp mở lại.

**Expected output** / Kết quả dự kiến

**Independent XLSX snapshot, not editable live report.**

XLSX snapshot độc lập, không phải live report chỉnh sửa được.

**Example** / Ví dụ

**EngTools → Explorer → Standalone Report**

## **Export Report PDF** / Xuất PDF

**Purpose** / Mục đích

**Export selected report pages to a PDF with a unique filename.**

Xuất các trang báo cáo đã chọn ra PDF với tên file không trùng.

**Input** / Dữ liệu đầu vào

**Report pages or selected range; destination folder**

Trang hoặc vùng báo cáo; thư mục đích

**How to use** / Cách dùng

**Confirm print area and PDF destination; review exported layout.**

Xác nhận vùng in và đích PDF; kiểm tra layout xuất.

**Expected output** / Kết quả dự kiến

**PDF report; verify file name and pagination.**

Báo cáo PDF; kiểm tra tên tệp và phân trang.

**Example** / Ví dụ

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Settings Import/Export** / Nhập xuất thiết lập

**Purpose** / Mục đích

**Export settings for backup or import a compatible settings file after validation.**

Sao lưu cấu hình hoặc nhập file cấu hình tương thích sau khi kiểm tra.

**Input** / Dữ liệu đầu vào

**Compatible local settings file or export location**

Tệp cài đặt cục bộ tương thích hoặc nơi xuất

**How to use** / Cách dùng

**Validate import before replacing preferences; export backup.**

Xác thực import trước thay cài đặt; xuất backup.

**Expected output** / Kết quả dự kiến

**Imported settings or UTF-8 backup file.**

Cài đặt nhập hoặc tệp backup UTF-8.

**Example** / Ví dụ

**EngTools → Explorer → Settings Import/Export**

## **Diagnostic Log** / Nhật ký

**Purpose** / Mục đích

**Review diagnostic records to understand a failed build or tool run without exposing raw measurements.**

Xem nhật ký chẩn đoán để tìm bước bị lỗi mà không lộ dữ liệu đo thô.

**Input** / Dữ liệu đầu vào

**Local diagnostic history**

Lịch sử chẩn đoán cục bộ

**How to use** / Cách dùng

**Open log and inspect relevant build/run entries.**

Mở log; xem mục build/run liên quan.

**Expected output** / Kết quả dự kiến

**Diagnostic information; not raw measurement data.**

Thông tin chẩn đoán; không phải số đo thô.

**Example** / Ví dụ

**EngTools → Explorer → Diagnostic Log**

## **Help & Example Data** / Trợ giúp và ví dụ

**Purpose** / Mục đích

**Read a short guide, inspect an example and load synthetic data to practice.**

Xem hướng dẫn ngắn, ví dụ trực quan và nạp dữ liệu giả lập để thực hành.

**Input** / Dữ liệu đầu vào

**Tool selected in Help Center**

Tool đã chọn trong Help Center

**How to use** / Cách dùng

**Read guide and preview; load synthetic data only when available.**

Đọc hướng dẫn và ví dụ; chỉ tải dữ liệu mẫu khi có.

**Expected output** / Kết quả dự kiến

**Help and teaching example; manual steps for unavailable loaders.
More (Shift + click): J28 Multilingual Glossary
Wheel unavailable? Use scrollbars and arrow keys.**

Help và ví dụ minh họa; thao tác tay nếu chưa có loader.
Chức năng thêm (Shift + bấm): J28 Multilingual Glossary
Con lăn không hoạt động? Dùng thanh cuộn và phím mũi tên.

**Example** / Ví dụ

**EngTools → Explorer → Help & Example Data**

## **English / Vietnamese / Chinese** / Ngôn ngữ

**Purpose** / Mục đích

**Choose interface language preferences.**

Chọn tùy chọn ngôn ngữ giao diện.

**Input** / Dữ liệu đầu vào

**Language preference**

Tùy chọn ngôn ngữ

**How to use** / Cách dùng

**In Help choose VN or ZH; English stays visible. Ribbon uses its own settings.**

Trong Help chọn VN hoặc ZH; luôn có English. Ribbon có cài đặt riêng.

**Expected output** / Kết quả dự kiến

**Localized interface; workbook data unchanged.**

Giao diện theo ngôn ngữ; dữ liệu không đổi.

**Example** / Ví dụ

**EngTools → Explorer → English / Vietnamese / Chinese**

## **Refresh Analysis** / Làm mới

**Purpose** / Mục đích

**Rerun a registered analysis after confirming its source and settings are still compatible.**

Chạy lại phân tích đã đăng ký sau khi kiểm tra nguồn dữ liệu và cấu hình còn phù hợp.

**Input** / Dữ liệu đầu vào

**Registered dashboard, capability, gage or Pareto output**

Kết quả dashboard, capability, gage hoặc Pareto đã đăng ký

**How to use** / Cách dùng

**Select registered data; confirm current configuration and rerun.**

Chọn dữ liệu đã đăng ký; xác nhận cấu hình hiện tại và chạy lại.

**Expected output** / Kết quả dự kiến

**Refreshed analysis on working copy.**

Phân tích cập nhật trên bản sao.

**Example** / Ví dụ

**EngTools → Explorer → Refresh Analysis**

## **Analysis History** / Lịch sử

**Purpose** / Mục đích

**List registered analysis outputs.**

Liệt kê kết quả phân tích đã đăng ký.

**Input** / Dữ liệu đầu vào

**Workbook with registered EngTools outputs**

Workbook có kết quả EngTools đã đăng ký

**How to use** / Cách dùng

**Open History and review recorded output names and modes.**

Mở History; xem tên và mode đã ghi.

**Expected output** / Kết quả dự kiến

**Registered output list; missing-output handling requires final validation.**

Danh sách kết quả; xử lý output mất cần kiểm chứng cuối.

**Example** / Ví dụ

**EngTools → Explorer → Analysis History**

