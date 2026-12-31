# Kiểm thử EngTools bằng Excel trên Windows

**RC2 · HOLD** — [Current change report](../CHANGE_REPORT.md) and [Windows verification](../docs/rc2/Windows.md) supersede historical status and earlier counts below. Source baseline 098e68ca6ce0. All new Excel checks are pending.

1. Giải nén **Engtools-v1.0.zip** vào thư mục mới có quyền ghi. Chờ Drive tải đủ tệp. Dùng Excel Microsoft 365 x64 với môi trường được phép build VBA. Không cần cài Python hay kết nối mạng.
2. Chạy **Build-EngTools.cmd** và chờ **BUILD PASSED**. Xem **dist/BUILD.json** để đối chiếu mã nguồn và SHA-256 của **dist/EngTools.xlam**.
3. Mở Command Prompt tại thư mục vừa giải nén. Chạy **Run-EngTools-Tests.cmd qa** để kiểm tra 123 ca và 16 lượt benchmark. Sau đó chạy **Run-EngTools-Tests.cmd full** cho toàn bộ 438 ca và 16 lượt benchmark. Không dùng cửa sổ Excel do runner mở để làm việc riêng.
4. Lấy ZIP tại đường dẫn **Results**. Xem **Summary.json**, sau đó đối chiếu **Coverage.csv**, **TestResults.csv** và **Failures/**. Kiểm tra nội dung trước khi chuyển cho người đánh giá.

| Chế độ | Lệnh | Phạm vi |
|---|---|---|
| 1 · Full Regression | Run-EngTools-Tests.cmd full | 438 ca và bốn nhóm benchmark |
| 2 · Retest Failed Cases | Run-EngTools-Tests.cmd failed | Chạy lại FAIL và BLOCKED và nhóm benchmark có lỗi. Không kế thừa PASS |
| 3 · Resume Interrupted Test | Run-EngTools-Tests.cmd resume | Tiếp tục phần chưa chạy của cùng bản build, kể cả benchmark |
| 4 · Test Selected Group | Run-EngTools-Tests.cmd group E | Chọn A đến I. Nhóm E gồm 69 ca SPC và Capability |
| 5 · QA Delta Retest | Run-EngTools-Tests.cmd qa | 41 công cụ theo baseline a426d5609082 và 16 benchmark |

Dùng **--from-run "thư mục chứa checkpoint.json"** với failed hoặc resume để chỉ định lần chạy. Khi build lại, có thể dùng failed với checkpoint cũ để chọn ca. Phải chạy full trên phiên bản mới trước khi xét phát hành.

## Phục hồi và lưu bằng chứng

- Mỗi ca dùng workbook riêng và dữ liệu giả lập. Runner kiểm tra PID của Excel mới trước khi dùng. Không đóng các phiên Excel đang có.
- Mặc định chờ khởi động và phản hồi từng ca tối đa 120 giây mỗi bước. Chỉnh bằng **--timeout 180**. I17 và benchmark có ít nhất 300 giây. Khi quá hạn, runner dừng tiến trình Python con và mở Excel mới cho ca tiếp theo. Excel đang treo có thể còn mở. Đối chiếu PID trong Environment.json và kiểm tra workbook chưa lưu trước khi đóng thủ công.
- Sau ba lần liên tiếp không khởi động được phiên Excel, kiểm tra hộp thoại Excel và log rồi dùng **resume**. Nếu nhấn Ctrl+C hoặc mất điện, giữ thư mục cũ để chạy lại ca bị gián đoạn.
- **dist/Validation/<timestamp>/checkpoint.json** lưu tiến độ. Mỗi lần resume tạo thư mục mới. ZIP bằng chứng không kèm checkpoint.
- **EngTools-TestResults_<revision>_<timestamp>.zip** được tạo và kiểm tra CRC tại %LOCALAPPDATA%\EngTools\Validation\run-* trước khi chuyển tới thư mục đồng bộ hoặc dist/Validation. Xem [khôi phục từ checkpoint](QA-A4.md). Runner ưu tiên sao chép vào thư mục đã tồn tại do **ENGTOOLS_RESULTS_DIR** chỉ định, sau đó thử thư mục Drive chứa bộ công cụ hoặc **My Drive\6. Codex\1. Engtools Add-in** trên ổ đồng bộ. Không gọi API. Khi không ghi được, dùng bản cục bộ. Kiểm tra trạng thái đồng bộ trong Google Drive.
- Nếu lỗi xảy ra trước checkpoint, kiểm tra giải nén, build và SHA-256. Không sửa BUILD.json để bỏ qua kiểm tra.

## Reading the evidence

**PASS** requires an executed action or expected rejection, corresponding assertions and a matching case identifier. **FAIL** indicates a mismatch, execution error or timeout. **BLOCKED** includes missing prerequisites and incomplete checks. **NOT RUN** covers pending and unselected cases. A nonzero exit code means the run was not all green or could not start.

The runner compares Ribbon XML with source and checks callbacks, group selection, confirmation, continuous bilingual Help and route lookup. Excel Application.Run calls the production XLAM with synthetic parameters. Utility and cancellation checks use the underlying routines or finder directly. Physical clicks and dialog behavior require manual review. Repeat changes Excel decimal separators. Source digests cover used values, formulas, addresses and shape counts. Formatting and other workbook properties still need review.

Workloads include 50,000 rows × 8 text columns, two sheets of 25,000 rows each, 10,000 subgroups of five, and 1,000 parts × 3 operators × 3 trials. Summary records median action time after one warm-up and three measured runs. Per-case time includes setup and teardown. Working set is sampled. Failures include available data and chart exports. A hung COM call may leave only the fixture, error and timing.

See [RunnerCoverage.csv](validation/RunnerCoverage.csv) for each functional expectation. Only 107 functional contracts currently allow automated credit. The other 39 require further checks or product work. Examples include numerical methods, PDF readability and saved workflows. Complete the [manual checklist](validation/Manual-Excel.xlsx) independently. Check Help, group menus, Unicode and clipping at 100%, 125%, 150% and 200% on Windows. Confirm each working copy stays independent, edit a chart input and verify its series.
