# EngTools 1.0

## **Advanced Selection** / 高级选择

**Purpose** / 用途

**Select only cells that meet a condition, such as blanks, errors or a chosen color.**

快速选中符合条件的单元格，例如空白、错误或指定颜色的单元格。

**Input** / 输入

**Cell range**

单元格区域

**How to use** / 使用方法

**Choose blank, error, number, text or color criteria.**

选择空白、错误、数字、文本或颜色条件。

**Expected output** / 预期输出

**Matching cells selected; values unchanged.
More (Shift + click): J08 Conditional Row Manager**

选中匹配单元格，不修改值。
更多功能（按住 Shift 单击）: J08 Conditional Row Manager

**Example** / 示例

**ID  ·  Value / A  ·  10**

## **Filter by List** / 按列表筛选

**Purpose** / 用途

**Keep records whose key appears in your reference list.**

只保留编号在参考清单中的记录。

**Input** / 输入

**Data table + lookup list; key in first column**

数据表和查找列表；首列为键

**How to use** / 使用方法

**Select both tables; match keys exactly, including text type.**

选择两表，按键值及数据类型精确匹配。

**Expected output** / 预期输出

**Rows with matching keys.
More (Shift + click): J08 Conditional Row Manager**

匹配的记录行。
更多功能（按住 Shift 单击）: J08 Conditional Row Manager

**Example** / 示例

**A / + A / → 1**

## **Select Same/Different** / 相同与不同

**Purpose** / 用途

**Compare keys in two lists.**

比较两份列表中的键。

**Input** / 输入

**Two tables; first column is key**

两张表；首列为键

**How to use** / 使用方法

**Choose same or different; compare first-table keys to second table.**

选择 same 或 different 比较第一表与第二表的键。

**Expected output** / 预期输出

**Matching or nonmatching rows from first table.**

第一表中匹配或不匹配的行。

**Example** / 示例

**A / + A / different / → 001**

## **Duplicate Manager** / 重复项管理

**Purpose** / 用途

**Flag repeated keys before cleanup.**

清理前标记重复键。

**Input** / 输入

**Table; key in first column**

数据表；首列为键

**How to use** / 使用方法

**Select the table; review repeat keys before any removal.**

选择表格，删除前先核对重复键。

**Expected output** / 预期输出

**Review column: First or Duplicate; no automatic deletion.**

Review 列标记 First 或 Duplicate，不自动删除。

**Example** / 示例

**A / → 001  ·  First**

## **Smart Data Cleaning** / 数据清洗

**Purpose** / 用途

**Remove unwanted spaces and hidden characters without changing meaningful text.**

去掉多余空格及隐藏字符，保留有效文本。

**Input** / 输入

**Table with text cells**

含文本的表格

**How to use** / 使用方法

**Run cleanup to trim and normalize spaces and hidden characters.**

运行清洗，整理空格与隐藏字符。

**Expected output** / 预期输出

**Cleaned text on working copy.**

工作副本中的清洗文本。

**Example** / 示例

**A / → a b**

## **Text Toolkit** / 文本处理

**Purpose** / 用途

**Split text by a delimiter.**

按分隔符拆分文本。

**Input** / 输入

**One text column; delimiter**

一列文本；分隔符

**How to use** / 使用方法

**Enter the delimiter; split text into fields.**

输入分隔符拆分文本。

**Expected output** / 预期输出

**Separate columns; empty fields retained.**

拆分后的列，保留空字段。

**Example** / 示例

**A / : / → a  ·    ·  b**

## **Number Conversion** / 数字转换

**Purpose** / 用途

**Convert numeric text to numbers while keeping identifiers such as 001 as text.**

将数字文本转换为数值，同时保留编号中的前导零。

**Input** / 输入

**Numeric-text columns; decimal and thousands setting**

数字文本列；小数与千位设置

**How to use** / 使用方法

**Specify separators and intended columns; keep IDs as text.**

指定分隔符和目标列，标识符保留文本。

**Expected output** / 预期输出

**Numbers in selected fields, unchanged identifier text.**

目标字段转为数字，标识符不变。

**Example** / 示例

**A / , / → 1.5**

## **Date Conversion** / 日期转换

**Purpose** / 用途

**Convert text dates into a consistent date format using the correct day and month order.**

按正确的日、月、年顺序统一文本日期格式。

**Input** / 输入

**Text dates; DMY, MDY or ISO**

文本日期；DMY、MDY 或 ISO

**How to use** / 使用方法

**Choose source format; reject invalid calendar dates.**

选择源格式，拒绝无效日期。

**Expected output** / 预期输出

**Consistent ISO date text.**

统一的 ISO 日期文本。

**Example** / 示例

**A / DMY / → 2024-02-29**

## **Fill Blank Cells** / 填充空白

**Purpose** / 用途

**Forward-fill blanks within each group.**

按组向下填充空白。

**Input** / 输入

**Table; group key in first column**

数据表；首列为组键

**How to use** / 使用方法

**Run forward fill within group; leave formulas and nonblank cells alone.**

在组内向下填充，保留公式和非空单元格。

**Expected output** / 预期输出

**True blanks filled from earlier group values.
More (Shift + click): J13 Advanced Fill**

按组使用先前值填充真正空白。
更多功能（按住 Shift 单击）: J13 Advanced Fill

**Example** / 示例

**A  ·  B / → A  ·  0**

## **Unmerge & Fill** / 取消合并并填充

**Purpose** / 用途

**Unmerge a complete merged area and repeat its original value in each cell.**

取消完整合并区域，并将原值填入每个单元格。

**Input** / 输入

**Complete merged area**

完整合并区域

**How to use** / 使用方法

**Select all merged cells; run on a working copy.**

选择完整区域，在工作副本上运行。

**Expected output** / 预期输出

**Unmerged cells filled with original merged value.**

取消合并并填入原值。

**Example** / 示例

**Lot  ·  Item / A  ·  X**

## **Visible Cells Only** / 仅可见单元格

**Purpose** / 用途

**Select visible cells only, leaving hidden rows out of the selection.**

只选中可见单元格，排除隐藏行。

**Input** / 输入

**Range with hidden or filtered cells**

含隐藏或筛选单元格的区域

**How to use** / 使用方法

**Select range and run Visible Cells Only.**

选择区域并运行。

**Expected output** / 预期输出

**Visible cells selected, data unchanged.**

仅选中可见单元格，数据不变。

**Example** / 示例

**ID  ·  Value / A  ·  10**

## **Advanced Find & Replace** / 查找替换

**Purpose** / 用途

**Replace matching text in a chosen range without accidentally editing unrelated cells.**

仅替换指定区域中的匹配文本，避免误改其他单元格。

**Input** / 输入

**Text table; find and replacement**

文本表；查找和替换内容

**How to use** / 使用方法

**Enter find and replacement separated by a vertical bar; review copy.**

用竖线分隔查找与替换文本，核对副本。

**Expected output** / 预期输出

**Literal text replaced; formulas protected.
More (Shift + click): J10 Formula Token Replace; J18 Find Across Workbooks**

替换匹配文本，保护公式。
更多功能（按住 Shift 单击）: J10 Formula Token Replace; J18 Find Across Workbooks

**Example** / 示例

**A / A|B / → BB**

## **Fuzzy Matching** / 模糊匹配

**Purpose** / 用途

**Rank similar text pairs for review.**

排列相似文本对供核对。

**Input** / 输入

**One text-key column; up to 500 short keys**

一列文本键；最多 500 个短键

**How to use** / 使用方法

**Select column; review similar pairs and scores before any merge.**

选择列，合并前核对候选对及分数。

**Expected output** / 预期输出

**Ranked pairs, row numbers and similarity 0–1.**

排序后的候选对、行号及 0–1 相似度。

**Example** / 示例

**AB12  /  AB13  →  0.75**

## **Random Sampling** / 随机抽样

**Purpose** / 用途

**Draw a random sample of records without selecting the same record twice.**

从记录中随机抽样，不重复抽取同一条记录。

**Input** / 输入

**Table; sample size and seed**

数据表；样本量和随机种子

**How to use** / 使用方法

**Set sample size and seed; sample without replacement.**

设置样本量与种子，不放回抽样。

**Expected output** / 预期输出

**Random subset with source row IDs.**

随机样本及源行号。

**Example** / 示例

**CTQ / 3|121 / 1**

## **Advanced Sorting** / 高级排序

**Purpose** / 用途

**Sort complete rows by the first column.**

按首列对整行排序。

**Input** / 输入

**Table; first column as sort key**

数据表；首列为排序键

**How to use** / 使用方法

**Choose ascending or descending order.**

选择升序或降序。

**Expected output** / 预期输出

**Sorted complete rows; ties retain source order.**

整行排序，相同值保留原顺序。

**Example** / 示例

**CTQ / desc / → 5**

## **Data Validation Inspector** / 数据验证检查

**Purpose** / 用途

**Find cells with missing or violated validation rules.**

查找缺少数据验证规则或违反规则的单元格。

**Input** / 输入

**Selected cells with validation rules**

含数据验证规则的选区

**How to use** / 使用方法

**Inspect existing rules and flagged cells.**

检查现有规则和标记单元格。

**Expected output** / 预期输出

**Cell addresses and validation findings.**

单元格地址及检查结果。

**Example** / 示例

**ID  ·  Value / A  ·  10**

## **Auto Format Table** / 表格格式化

**Purpose** / 用途

**Format a data range as a readable table.**

将数据区域设置为易读的表格。

**Input** / 输入

**Range + style**

区域与样式

**How to use** / 使用方法

**Choose range and style; preview header, borders and number formats.**

选择区域和样式；预览表头、边框和数字格式。

**Expected output** / 预期输出

**A numbered copy formatted as a table with a bold header; values unchanged.
More (Shift + click): J16 Conditional Format Manager; J23 Custom Table Templates**

编号副本按表格格式化，标题加粗，数值不变。
更多功能（按住 Shift 单击）: J16 Conditional Format Manager; J23 Custom Table Templates

**Example** / 示例

**EngTools → Explorer → Auto Format Table**

## **Image Manager** / 图片管理

**Purpose** / 用途

**Insert pictures from a folder next to matching names.**

按名称将文件夹中的图片插入对应行。

**Input** / 输入

**Folder + key column + target range**

文件夹、键列和目标区域

**How to use** / 使用方法

**Match embedded PNG/JPEG files by exact filename stem; preview unmatched and duplicate keys.**

按文件名匹配嵌入式 PNG/JPEG；检查缺失和重复键。

**Expected output** / 预期输出

**A numbered copy with one picture placed for each matching name.
More (Shift + click): J03 Resize & Align Images; J24 Watermark & Stamp**

编号副本中每个匹配名称对应一张图片。
更多功能（按住 Shift 单击）: J03 Resize & Align Images; J24 Watermark & Stamp

**Example** / 示例

**EngTools → Explorer → Image Manager**

## **Copy Multiple Ranges** / 复制多个区域

**Purpose** / 用途

**Copy Multiple Ranges**

复制多个区域

**Input** / 输入

**Ranges + destination + layout**

多个区域、目标及布局

**How to use** / 使用方法

**Select ranges and stack vertically or horizontally; check dimensions and collisions.**

选择区域并纵向或横向排列；检查尺寸和冲突。

**Expected output** / 预期输出

**A numbered copy with the selected ranges stacked into one block.**

编号副本中所选区域合并为一个数据块。

**Example** / 示例

**EngTools → Explorer → Copy Multiple Ranges**

## **Paste Special Plus** / 增强选择性粘贴

**Purpose** / 用途

**Paste Special Plus**

增强选择性粘贴

**Input** / 输入

**Source range + target + mode**

源区域、目标及模式

**How to use** / 使用方法

**Choose values, formats, transpose or skip blanks; preview destination footprint.**

选择值、格式、转置或跳过空白；预览目标范围。

**Expected output** / 预期输出

**A numbered copy with values pasted as chosen (for example, transposed).**

编号副本按所选方式粘贴（例如行列转置）。

**Example** / 示例

**EngTools → Explorer → Paste Special Plus**

## **Insert Rows / Columns** / 插入行列

**Purpose** / 用途

**Insert Rows / Columns**

插入行列

**Input** / 输入

**Range + interval + count**

区域、间隔与数量

**How to use** / 使用方法

**Choose axis and interval; preview inserted positions and check worksheet bounds.**

选择方向及间隔；预览插入位置并检查工作表边界。

**Expected output** / 预期输出

**A numbered copy with blank rows or columns inserted at the chosen interval.**

编号副本按所选间隔插入空行或空列。

**Example** / 示例

**EngTools → Explorer → Insert Rows / Columns**

## **Advanced Numbering** / 高级编号

**Purpose** / 用途

**Advanced Numbering**

高级编号

**Input** / 输入

**Target + start + step + group**

目标、起始值、步长与分组

**How to use** / 使用方法

**Set start, step, padding and optional group reset; preview text IDs.**

设置起始值、步长、位数及分组重置；预览文本编号。

**Expected output** / 预期输出

**A numbered copy with a new padded ID column.**

编号副本新增补零编号列。

**Example** / 示例

**EngTools → Explorer → Advanced Numbering**

## **Cross Join** / 笛卡尔积

**Purpose** / 用途

**Cross Join**

笛卡尔积

**Input** / 输入

**Two or more lists**

两个或多个列表

**How to use** / 使用方法

**Select lists; preview product of counts before generating combinations.**

选择列表；生成前预览数量乘积。

**Expected output** / 预期输出

**Every combination of the selected lists, one per row.**

所选列表的全部组合，每行一个。

**Example** / 示例

**EngTools → Explorer → Cross Join**

## **Batch Notes** / 批量批注

**Purpose** / 用途

**Batch Notes**

批量批注

**Input** / 输入

**Cell range + note text**

区域与批注文本

**How to use** / 使用方法

**Add, replace or export legacy cell notes; preview existing notes and skip threaded comments.**

添加、替换或导出旧式批注；检查现有批注并跳过线程评论。

**Expected output** / 预期输出

**A numbered copy with notes added to the selected cells.**

编号副本中所选单元格带批注。

**Example** / 示例

**EngTools → Explorer → Batch Notes**

## **Unit Conversion** / 单位换算

**Purpose** / 用途

**Unit Conversion**

单位换算

**Input** / 输入

**Values + dimension + from/to units**

数值、量纲及源目标单位

**How to use** / 使用方法

**Choose compatible units and precision; reject incompatible dimensions.**

选择兼容单位与精度；拒绝不同量纲。

**Expected output** / 预期输出

**A numbered copy with values converted to the chosen unit and precision.**

编号副本中数值换算为所选单位和精度。

**Example** / 示例

**EngTools → Explorer → Unit Conversion**

## **Working Day Calculator** / 工作日计算

**Purpose** / 用途

**Working Day Calculator**

工作日计算

**Input** / 输入

**Dates + weekend + holiday list**

日期、周末及节假日列表

**How to use** / 使用方法

**Choose count or offset; declare inclusive endpoints and holiday calendar.**

选择计数或偏移；明确端点规则与节假日历。

**Expected output** / 预期输出

**Working-day count or target date for each row.**

每行的工作日数或目标日期。

**Example** / 示例

**EngTools → Explorer → Working Day Calculator**

## **Advanced Random Generator** / 高级随机生成器

**Purpose** / 用途

**Advanced Random Generator**

高级随机生成器

**Input** / 输入

**Mode + parameters + shape + seed**

模式、参数、输出形状及种子

**How to use** / 使用方法

**Choose distribution, bounds, precision, count and uniqueness; preview fixed values before applying.**

选择分布、边界、精度、数量及唯一性；预览固定值后应用。

**Expected output** / 预期输出

**Fixed random values (no formulas); the same seed repeats them.**

固定随机值（无公式）；相同种子结果一致。

**Example** / 示例

**EngTools → Explorer → Advanced Random Generator**

## **Combine Files** / 合并文件

**Purpose** / 用途

**Append records from several compatible files and keep their source information.**

合并多个结构相容的文件，并保留来源信息。

**Input** / 输入

**Folder of compatible CSV/XLSX/XLSM files**

兼容 CSV/XLSX/XLSM 文件夹

**How to use** / 使用方法

**Choose folder and header aliases; review file log and skipped inputs.**

选择文件夹及列别名，核对日志与跳过的文件。

**Expected output** / 预期输出

**Combined table with file and row identifiers.**

合并表及文件、行标识。

**Example** / 示例

**EngTools → Explorer → Combine Files**

## **Combine Worksheets** / 合并工作表

**Purpose** / 用途

**Append rows from worksheets in workbook tab order, with source sheet information.**

按工作簿标签顺序合并工作表，并保留来源工作表信息。

**Input** / 输入

**Selected worksheets with compatible headers**

表头兼容的工作表

**How to use** / 使用方法

**Choose sheets and combine in tab order; check source labels.**

选择工作表并按标签顺序合并，核对来源。

**Expected output** / 预期输出

**Appended records with source identifiers.**

合并记录及来源标识。

**Example** / 示例

**EngTools → Explorer → Combine Worksheets**

## **Split Data** / 拆分数据

**Purpose** / 用途

**Split one table into separate sheets or files using a chosen key.**

按指定字段将一个表拆分为多个工作表或文件。

**Input** / 输入

**Table; one or more key fields**

数据表；一个或多个键字段

**How to use** / 使用方法

**Choose grouping key and sheet/file option; review names.**

选择分组键及工作表/文件选项，核对名称。

**Expected output** / 预期输出

**Separate tables for each key group.**

各键组的独立表格。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Advanced Compare** / 高级比较

**Purpose** / 用途

**Compare two tables by unique key.**

按唯一键比较两表。

**Input** / 输入

**Two tables with unique keys**

两张含唯一键的表

**How to use** / 使用方法

**Select both tables and common keys; compare values.**

选择两表及共同键，比较值。

**Expected output** / 预期输出

**Changed, added and missing records.**

变更、新增及缺失记录。

**Example** / 示例

**ID  ·  Value / + ID  ·  Value / A  ·  10**

## **Compare with Tolerance** / 容差比较

**Purpose** / 用途

**Compare numeric values using an allowed tolerance instead of exact equality.**

按允许的偏差比较数值，而非要求完全相等。

**Input** / 输入

**Two key/value tables; absolute and relative tolerances**

两张键值表；绝对及相对容差

**How to use** / 使用方法

**Enter nonnegative tolerances; compare numeric values by unique key.**

输入非负容差，按唯一键比较数值。

**Expected output** / 预期输出

**Left/right values, tolerance flag or missing key.**

两侧数值、容差标记或缺失键。

**Example** / 示例

**A  ·  B / + A  ·  B / 1|0 / → 1  ·  3  ·  4  ·  True**

## **Merge by Key** / 按键合并

**Purpose** / 用途

**Bring matching columns from a lookup table into the main table by key.**

按共同编号将查询表中的匹配字段合并到主表。

**Input** / 输入

**Primary table + lookup; common key**

主表和查找表；共同键

**How to use** / 使用方法

**Choose tables and key fields; check duplicate lookup keys.**

选择两表及键字段，检查查找键重复。

**Expected output** / 预期输出

**Left-joined rows and unused lookup records.**

左连接记录及未使用查找记录。

**Example** / 示例

**ID  ·  Value / + ID  ·  Lot / A  ·  10**

## **Stack / Unstack** / 堆叠与还原

**Purpose** / 用途

**Change a wide table into a long table, or reverse the transformation.**

将宽表转换为长表，或反向转换。

**Input** / 输入

**ID columns, values; variable/value fields for unstack**

ID 列、值列；展开时需变量和值字段

**How to use** / 使用方法

**Choose stack or unstack; specify unique keys and fields.**

选择堆叠或展开，指定唯一键及字段。

**Expected output** / 预期输出

**Long or wide result table.**

长表或宽表。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Batch Rename Sheets** / 批量重命名

**Purpose** / 用途

**Assign display aliases to new working copies.**

为新工作副本设置显示别名。

**Input** / 输入

**Selected EngTools working sheets; display prefix**

选定 EngTools 工作表；显示前缀

**How to use** / 使用方法

**Enter prefix and confirm; preserve numbered tab names.**

输入前缀并确认，保留编号标签名。

**Expected output** / 预期输出

**New copies with History display aliases, not renamed source tabs.**

新副本带历史显示别名，不重命名源标签。

**Example** / 示例

**EngTools → Explorer → Batch Rename Sheets**

## **Worksheet Index** / 工作表目录

**Purpose** / 用途

**List worksheets for review and navigation.**

列出工作表供核对和导航。

**Input** / 输入

**Open workbook**

打开的工作簿

**How to use** / 使用方法

**Open Worksheet Index; review listed sheet names.**

打开工作表索引，查看表名。

**Expected output** / 预期输出

**Sheet-name list; navigation links require final validation.
More (Shift + click): J25 Table of Contents**

工作表列表；导航链接待最终验证。
更多功能（按住 Shift 单击）: J25 Table of Contents

**Example** / 示例

**EngTools → Explorer → Worksheet Index**

## **Batch PDF Export** / 批量导出PDF

**Purpose** / 用途

**Export selected sheets or print areas to PDF without overwriting existing files.**

将选定工作表或打印区域导出为 PDF，不覆盖旧文件。

**Input** / 输入

**Selected sheets or report ranges; destination folder**

选定工作表或报告区域；目标文件夹

**How to use** / 使用方法

**Confirm print areas and export location.**

确认打印区域及导出位置。

**Expected output** / 预期输出

**PDF output files; review pagination and names.**

PDF 文件，核对分页和文件名。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **CSV Export** / 导出CSV

**Purpose** / 用途

**Export a table as UTF-8 CSV.**

将表格导出为 UTF-8 CSV。

**Input** / 输入

**Table range; destination folder**

表格区域；目标文件夹

**How to use** / 使用方法

**Select data and export; review formula-like text handling.**

选择数据并导出，检查类似公式的文本。

**Expected output** / 预期输出

**CSV file with escaped fields.**

字段已转义的 CSV 文件。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Snapshot & Compare** / 快照比较

**Purpose** / 用途

**Compare two snapshots by key.**

按键比较两份快照。

**Input** / 输入

**Original and comparison table; unique keys**

原表和对比表；唯一键

**How to use** / 使用方法

**Select both snapshots and common keys; compare values.**

选择两份快照及共同键，比较值。

**Expected output** / 预期输出

**Changed, added and missing records; review formula coverage.**

变更、新增、缺失记录；核对公式覆盖范围。

**Example** / 示例

**ID  ·  Value / + ID  ·  Value / A  ·  10**

## **Workbook Cleanup** / 清理工作簿

**Purpose** / 用途

**Reset formatting on a controlled copy.**

重置受控副本的格式。

**Input** / 输入

**Selected rectangle, up to 100,000 cells**

选定矩形区域，最多 100,000 个单元格

**How to use** / 使用方法

**Create cleanup copy; review retained values and supported formulas.**

创建清理副本，核对保留的值及受支持公式。

**Expected output** / 预期输出

**Numbered copy with reset formatting.**

重置格式后的编号副本。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Sheet Manager** / 工作表管理

**Purpose** / 用途

**Navigate to a visible worksheet.**

跳转至可见工作表。

**Input** / 输入

**Open workbook; visible target sheet name**

打开的工作簿；可见目标表名

**How to use** / 使用方法

**Enter the target name and navigate.**

输入目标名称并跳转。

**Expected output** / 预期输出

**Target visible sheet activated; no rename.
More (Shift + click): J26 Sheet Protection Manager**

激活可见工作表，不重命名。
更多功能（按住 Shift 单击）: J26 Sheet Protection Manager

**Example** / 示例

**EngTools → Explorer → Sheet Manager**

## **Batch File Converter** / 批量转换

**Purpose** / 用途

**Convert CSV files to XLSX.**

将 CSV 转换为 XLSX。

**Input** / 输入

**Folder of CSV files; output folder**

CSV 文件夹；目标文件夹

**How to use** / 使用方法

**Choose input and destination; confirm conversion.**

选择源与目标，确认转换。

**Expected output** / 预期输出

**XLSX exports from CSV; other formats unsupported.**

CSV 转 XLSX；不支持其他格式。

**Example** / 示例

**EngTools → Explorer → Batch File Converter**

## **Column Mapping** / 列映射

**Purpose** / 用途

**Map headers to consistent names.**

将表头映射为统一名称。

**Input** / 输入

**Table; one new header per existing column**

数据表；每列一个新表头

**How to use** / 使用方法

**Enter unique new headers in order, separated by vertical bars.**

按顺序输入唯一表头，用竖线分隔。

**Expected output** / 预期输出

**Copy with mapped column names.**

表头映射后的副本。

**Example** / 示例

**A  ·  B / ID|Measure / → 1  ·  3**

## **Batch Print Setup** / 批量页面设置

**Purpose** / 用途

**Batch Print Setup**

批量页面设置

**Input** / 输入

**Selected sheets + print options**

选中工作表与打印选项

**How to use** / 使用方法

**Preview orientation, margins, scaling and print areas on working sheets.**

预览工作副本的方向、边距、缩放及打印区域。

**Expected output** / 预期输出

**A numbered copy with print area, orientation, margins and scaling set.**

编号副本已设置打印区域、方向、页边距和缩放。

**Example** / 示例

**EngTools → Explorer → Batch Print Setup**

## **Hyperlink Manager** / 超链接管理

**Purpose** / 用途

**Hyperlink Manager**

超链接管理

**Input** / 输入

**Range + link mapping**

区域与链接映射

**How to use** / 使用方法

**Preview link creation or edits; inspect addresses without opening external targets.**

预览创建或修改链接；不打开外部目标。

**Expected output** / 预期输出

**A numbered copy whose first-column cells link to the chosen sheet and cell.**

编号副本首列单元格链接到所选工作表和单元格。

**Example** / 示例

**EngTools → Explorer → Hyperlink Manager**

## **File & Folder Inventory** / 文件夹清单

**Purpose** / 用途

**File & Folder Inventory**

文件夹清单

**Input** / 输入

**Folder + recursion option**

文件夹与递归选项

**How to use** / 使用方法

**List names, extensions, sizes and paths; bound depth and skip reparse points.**

列出名称、扩展名、大小及路径；限制深度并跳过重解析点。

**Expected output** / 预期输出

**A file list with names, extensions, sizes and paths from the chosen folder.**

所选文件夹的文件清单：名称、扩展名、大小和路径。

**Example** / 示例

**EngTools → Explorer → File & Folder Inventory**

## **Formula Inconsistency** / 公式不一致

**Purpose** / 用途

**Find formulas differing from nearby patterns.**

查找与相邻模式不同的公式。

**Input** / 输入

**Selected formula block**

选定公式区域

**How to use** / 使用方法

**Compare each formula with matching vertical neighbors.**

与上下相同模式的相邻公式比较。

**Expected output** / 预期输出

**Addresses of differing formula patterns.**

公式模式不同的单元格地址。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Hardcoded Cell Detection** / 常量检测

**Purpose** / 用途

**Find manually entered values inside a block that should contain formulas.**

找出公式区域中被手工输入数值替代的单元格。

**Input** / 输入

**Formula region with constants**

含常量的公式区域

**How to use** / 使用方法

**Inspect constants between matching vertical formulas.**

检查上下相同公式之间的常量。

**Expected output** / 预期输出

**Addresses of suspected hardcoded cells.**

疑似硬编码单元格地址。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Missing Formula** / 缺少公式

**Purpose** / 用途

**Find blank cells that interrupt a repeated formula pattern.**

找出重复公式区域中缺失公式的空白单元格。

**Input** / 输入

**Formula block with blank gaps**

含空白的公式区域

**How to use** / 使用方法

**Check true blanks between matching vertical formulas.**

检查上下相同公式之间的真正空白。

**Expected output** / 预期输出

**Addresses of suspected missing formulas.**

疑似缺失公式的单元格地址。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Formula Heatmap** / 公式热图

**Purpose** / 用途

**Distinguish formula cells from other cells.**

区分公式与其他单元格。

**Input** / 输入

**Selected cell range**

选定单元格区域

**How to use** / 使用方法

**Run formula/type audit and review color legend.**

运行公式/类型检查，查看颜色说明。

**Expected output** / 预期输出

**Color-coded formula versus other cells on copy, with audit list.**

副本中区分公式与其他单元格，并附检查表。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Error Scanner** / 错误扫描

**Purpose** / 用途

**Find spreadsheet errors and show their exact cell locations.**

找出公式错误并显示准确的单元格地址。

**Input** / 输入

**Selected cells**

选定单元格

**How to use** / 使用方法

**Scan for Excel error values; inspect addresses and types.**

扫描 Excel 错误值，查看地址与类型。

**Expected output** / 预期输出

**List of detected errors.**

检测到的错误列表。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **External Link Scanner** / 外部链接

**Purpose** / 用途

**Flag possible external references in formulas.**

标记公式中的疑似外部引用。

**Input** / 输入

**Selected formulas**

选定公式

**How to use** / 使用方法

**Scan formula text for possible external references; do not refresh links.**

扫描公式文本中的外部引用线索，不刷新链接。

**Expected output** / 预期输出

**Suspected external-reference addresses; not a connection inventory.**

疑似外部引用地址，不是连接清单。

**Example** / 示例

**EngTools → Explorer → External Link Scanner**

## **Hidden Data Inspector** / 隐藏数据

**Purpose** / 用途

**Find cells in hidden rows or columns.**

查找隐藏行列中的单元格。

**Input** / 输入

**Selected cells in hidden rows or columns**

含隐藏行列的选区

**How to use** / 使用方法

**Inspect hidden-row/column flags without unhiding data.**

检查隐藏标记，不取消隐藏。

**Expected output** / 预期输出

**Hidden-cell addresses within selection.**

选区内隐藏单元格地址。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Hardcoded Number in Formula** / 公式中的数字

**Purpose** / 用途

**Find numbers written directly inside formulas that may need review or parameterization.**

找出直接写入公式的数值，便于核对是否应改为参数。

**Input** / 输入

**Selected formulas**

选定公式

**How to use** / 使用方法

**Scan numeric literals; review possible hardcoded constants.**

扫描数字字面量，核对疑似硬编码常量。

**Expected output** / 预期输出

**Addresses and candidate numeric literals; not automatic corrections.**

地址及候选数字，不自动修正。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Formula to Value** / 公式转数值

**Purpose** / 用途

**Freeze calculated results as values on a working copy.**

在工作副本中将公式结果固定为数值。

**Input** / 输入

**Calculated formula range**

已计算的公式区域

**How to use** / 使用方法

**Confirm working copy; freeze selected calculated values.**

确认工作副本，固定计算值。

**Expected output** / 预期输出

**Values instead of selected formulas on copy.**

副本中以值替换所选公式。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Reference Switch** / 切换引用

**Purpose** / 用途

**Switch cell references between relative, absolute and mixed forms.**

在相对、绝对和混合单元格引用之间切换。

**Input** / 输入

**Simple local A1 formulas within selection**

选区内简单 A1 公式

**How to use** / 使用方法

**Choose absolute, relative, row or column; confirm preview.**

选择绝对、相对、行或列模式，确认预览。

**Expected output** / 预期输出

**Supported references updated on copy; unsupported formulas refused.
More (Shift + click): J10 Formula Token Replace**

副本中更新受支持引用，拒绝不支持公式。
更多功能（按住 Shift 单击）: J10 Formula Token Replace

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Formula Dependency** / 公式依赖

**Purpose** / 用途

**Trace supported local formula precedents.**

跟踪受支持局部公式的引用源。

**Input** / 输入

**Selected local formulas**

选定局部公式

**How to use** / 使用方法

**Trace supported references; inspect unresolved expressions and cycles.**

跟踪支持的引用，核对未解析表达式及循环。

**Expected output** / 预期输出

**Local precedent edges and unresolved references; not workbook-wide tracing.**

局部引用关系和未解析引用，不是全工作簿追踪。

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Workbook Audit Report** / 工作簿审核

**Purpose** / 用途

**Summarize selected-range audit findings.**

汇总选区检查结果。

**Input** / 输入

**Selected cell block**

选定单元格区域

**How to use** / 使用方法

**Review formula gaps, constants, errors and external-reference flags.**

检查公式缺口、常量、错误与外部引用标记。

**Expected output** / 预期输出

**Audit findings with addresses and evidence.
More (Shift + click): J20 Workbook Statistics**

检查结果、地址及证据。
更多功能（按住 Shift 单击）: J20 Workbook Statistics

**Example** / 示例

**X  ·  Y / 1  ·  —**

## **Named Range Manager** / 名称管理

**Purpose** / 用途

**Named Range Manager**

名称管理

**Input** / 输入

**Workbook + named ranges**

工作簿与名称区域

**How to use** / 使用方法

**List scope and references; flag broken names; edit only explicitly selected safe names.**

列出作用域与引用；标记损坏名称；仅编辑明确选择的安全名称。

**Expected output** / 预期输出

**A list of named ranges with scope, reference and broken flag.**

名称清单：范围、引用及失效标记。

**Example** / 示例

**EngTools → Explorer → Named Range Manager**

## **Formula Generator** / 公式生成器

**Purpose** / 用途

**Formula Generator**

公式生成器

**Input** / 输入

**Supported formula template + mapped columns**

支持的公式模板与映射列

**How to use** / 使用方法

**Choose a fixed allowlisted template and preview formulas before writing to copy.**

选择允许的固定模板；预览公式后写入副本。

**Expected output** / 预期输出

**A numbered copy with a formula column added (for example =B2*C2).**

编号副本新增公式列（例如 =B2*C2）。

**Example** / 示例

**EngTools → Explorer → Formula Generator**

## **Quick Statistics** / 快速统计

**Purpose** / 用途

**Get a quick summary of the size, center and spread of a numeric sample.**

快速查看数值样本数量、中心位置和离散程度。

**Input** / 输入

**Numeric columns**

数值列

**How to use** / 使用方法

**Select measurements and run summary.**

选择测量值并运行汇总。

**Expected output** / 预期输出

**n, mean, median, sample SD, range and quartiles.**

n、均值、中位数、样本标准差、极差及四分位数。

**Example** / 示例

**CTQ / → A  ·  5  ·  3  ·  3  ·  1.5811388300841898  ·  1  ·  5  ·  4  ·  2  ·  4**

## **Data Profiling** / 数据概况

**Purpose** / 用途

**Check data types, blanks, errors and unique values before analysis.**

分析前检查数据类型、空白、错误及不同值。

**Input** / 输入

**Table with headers**

含表头的表格

**How to use** / 使用方法

**Profile each column before analysis.**

分析前检查各列。

**Expected output** / 预期输出

**Counts by type, blanks, errors and distinct valid values.**

按类型计数、空白、错误及不同有效值。

**Example** / 示例

**A / → A  ·  3  ·  1  ·  1  ·  0  ·  1  ·  2**

## **Descriptive Statistics Report** / 描述统计

**Purpose** / 用途

**Summarize distribution and spread per measure.**

按测量列汇总分布及离散度。

**Input** / 输入

**Numeric columns**

数值列

**How to use** / 使用方法

**Select measures; calculate descriptive statistics and mean CI.**

选择测量值，计算描述统计及均值区间。

**Expected output** / 预期输出

**Summary of distribution, spread and 95% mean interval.**

分布、离散度及均值 95% 置信区间。

**Example** / 示例

**CTQ / → A  ·  5  ·  3  ·  3  ·  1.5811388300841898  ·  1  ·  5  ·  4  ·  2  ·  4**

## **Histogram** / 直方图

**Purpose** / 用途

**Show the distribution of measurements by counting values in intervals.**

按区间统计频数，查看测量值的分布情况。

**Input** / 输入

**One numeric measurement column**

一列数值测量值

**How to use** / 使用方法

**Run histogram; review intervals and counts.**

运行直方图，核对区间和频数。

**Expected output** / 预期输出

**Frequency table and histogram; counts sum to n.**

频数表及直方图，频数之和为 n。

**Example** / 示例

**CTQ / 1**

## **Boxplot by Group** / 分组箱线图

**Purpose** / 用途

**Compare group medians and IQR.**

比较各组中位数和 IQR。

**Input** / 输入

**Numeric value; optional group column**

数值；可选分组列

**How to use** / 使用方法

**Compare median and IQR by group; review flagged points.**

按组比较中位数与 IQR，核对标记点。

**Expected output** / 预期输出

**IQR result table; full boxplot not confirmed.**

IQR 结果表；完整箱线图尚未确认。

**Example** / 示例

**A / 1**

## **Dot Plot** / 点图

**Purpose** / 用途

**Display each observation as a dot, stacking repeated values.**

用点表示每个观测值，重复值纵向堆叠。

**Input** / 输入

**One numeric column**

一列数值

**How to use** / 使用方法

**Run dot plot; stack identical readings.**

运行点图，堆叠相同读数。

**Expected output** / 预期输出

**Dot plot and stack positions.**

点图及堆叠位置。

**Example** / 示例

**A / → 1  ·  1  ·  2**

## **Scatter Plot** / 散点图

**Purpose** / 用途

**Plot paired X and Y values to see how two variables relate.**

绘制配对的 X、Y 值，查看变量关系，并报告缺失数据行。

**Input** / 输入

**Two numeric columns X and Y**

两列数值 X 和 Y

**How to use** / 使用方法

**Select paired data; review excluded incomplete rows.**

选择配对数据，核对排除的不完整行。

**Expected output** / 预期输出

**Scatter plot and excluded-row list.**

散点图及排除行列表。

**Example** / 示例

**A  ·  B / → 1  ·  3**

## **Correlation Matrix** / 相关矩阵

**Purpose** / 用途

**Measure pairwise linear correlation.**

测量两两线性相关。

**Input** / 输入

**Two or more numeric columns**

两列或更多数值

**How to use** / 使用方法

**Compute pairwise Pearson correlations; review complete-pair counts.**

计算两两 Pearson 相关，核对完整配对数。

**Expected output** / 预期输出

**Pairwise r and n; not a causality claim.**

各列对的 r 和 n，不代表因果关系。

**Example** / 示例

**A  ·  B / → A  ·  B  ·  5  ·  1**

## **Outlier Detection** / 异常值

**Purpose** / 用途

**Flag unusual observations for investigation without automatically deleting them.**

标记异常观测值供调查，不自动删除数据。

**Input** / 输入

**Numeric value; optional group**

数值；可选分组

**How to use** / 使用方法

**Review IQR-based flags; investigate before excluding values.**

查看 IQR 标记，排除数据前调查。

**Expected output** / 预期输出

**Outlier flags, not automatic deletion.**

异常值标记，不自动删除。

**Example** / 示例

**A / 1**

## **Normality Test** / 正态性检验

**Purpose** / 用途

**Check whether a sample is consistent with a normal distribution using a statistical test.**

通过统计检验判断样本是否与正态分布相符。

**Input** / 输入

**At least three nonconstant numeric readings**

至少三个非恒定数值

**How to use** / 使用方法

**Run fitted-normal Anderson–Darling check; interpret p with context.**

执行拟合正态的 Anderson–Darling 检验，结合情境解释 p。

**Expected output** / 预期输出

**AD statistic and adjusted p-value.**

AD 统计量及调整后的 p 值。

**Example** / 示例

**CTQ / 1**

## **Probability Plot** / 概率图

**Purpose** / 用途

**Compare ordered observations with theoretical normal quantiles in a probability plot.**

在概率图中比较排序后的观测值与理论正态分位数。

**Input** / 输入

**Numeric readings**

数值读数

**How to use** / 使用方法

**Compare ordered values with normal quantiles.**

将排序值与正态分位数比较。

**Expected output** / 预期输出

**Normal probability plot.**

正态概率图。

**Example** / 示例

**CTQ / → -1.2815515655446004  ·  1**

## **Distribution Fitting** / 分布拟合

**Purpose** / 用途

**Compare normal and lognormal fits.**

比较正态及对数正态拟合。

**Input** / 输入

**At least three nonconstant readings; positive for lognormal**

至少三个非恒定读数；对数正态要求正值

**How to use** / 使用方法

**Compare normal and lognormal fits; check AD p.**

比较正态及对数正态拟合，检查 AD p。

**Expected output** / 预期输出

**Fitted parameters and fit diagnostics; no Weibull fit.**

拟合参数和诊断；不含 Weibull 拟合。

**Example** / 示例

**CTQ / → Normal  ·  3  ·  1.4142135623730951**

## **Confidence Interval** / 置信区间

**Purpose** / 用途

**Estimate uncertainty around a sample mean or proportion.**

估计样本均值或比例的不确定性。

**Input** / 输入

**Numeric measurements**

数值测量值

**How to use** / 使用方法

**Type mean or proportion, then review the 95% interval.**

输入 mean 或 proportion，查看 95% 区间。

**Expected output** / 预期输出

**Mean: 95% t interval. Proportion (0/1 data): 95% Wilson interval.**

均值：95% t 区间。比例（0/1 数据）：95% Wilson 区间。

**Example** / 示例

**CTQ / 1**

## **Run Chart** / 运行图

**Purpose** / 用途

**Plot readings in time order to reveal shifts and trends around the median.**

按时间顺序绘制读数，观察中位数附近的趋势和偏移。

**Input** / 输入

**Numeric readings in time order**

按时间排序的数值

**How to use** / 使用方法

**Confirm row order; plot readings against median.**

确认行序，与中位数对比绘图。

**Expected output** / 预期输出

**Run chart, median and tie flags.**

运行图、中位数及相等值标记。

**Example** / 示例

**CTQ / → 2  ·  1  ·  3  ·  False**

## **Multi-Vari Chart** / 多变异图

**Purpose** / 用途

**Compare variation within parts, between parts and over time.**

比较零件内部、零件之间以及随时间变化的变差。

**Input** / 输入

**Measurement, Part, Time columns**

Measurement、Part、Time 列

**How to use** / 使用方法

**Compare means and ranges by part/time combination.**

比较零件与时间组合的均值、极差。

**Expected output** / 预期输出

**Multi-vari summary and plot; missing combinations shown.**

多变异汇总和图，显示缺失组合。

**Example** / 示例

**A  ·  B  ·  C / 1  ·  p  ·  t**

## **Chart Style Manager** / 图表样式管理

**Purpose** / 用途

**Chart Style Manager**

图表样式管理

**Input** / 输入

**Selected charts + style**

选中图表与样式

**How to use** / 使用方法

**Apply consistent font, legend and dimensions; preserve series and axes.**

统一字体、图例及尺寸；保留系列与坐标轴。

**Expected output** / 预期输出

**Charts on the copy resized and styled consistently.**

副本中的图表统一尺寸和样式。

**Example** / 示例

**EngTools → Explorer → Chart Style Manager**

## **Control Chart Wizard** / 控制图向导

**Purpose** / 用途

**Choose the appropriate control chart for measurements, defective units or defect counts.**

根据测量值、不合格品数或缺陷数选择合适的控制图。

**Input** / 输入

**Ordered measurements or attribute counts; subgroup/exposure as needed**

有序测量值或计数数据；按需提供子组及机会数

**How to use** / 使用方法

**Confirm data type, collection order and recommended chart.**

确认数据类型、顺序及推荐图。

**Expected output** / 预期输出

**Selected control chart, limits and signals.**

控制图、控制限及信号。

**Example** / 示例

**Sequence, Measurement / Seed 121**

## **I-MR Chart** / 单值移动极差图

**Purpose** / 用途

**Monitor individual readings and their moving ranges in time order.**

按时间顺序监控单个读数及相邻读数的移动极差。

**Input** / 输入

**Individual measurements in time order**

按时间排序的单值测量

**How to use** / 使用方法

**Confirm measurement and order columns; run I-MR.**

确认测量列及顺序，运行 I-MR。

**Expected output** / 预期输出

**Individuals and moving-range charts with signals.**

单值图及移动极差图与信号。

**Example** / 示例

**Sequence, Measurement / Seed 121**

## **Xbar-R Chart** / 均值极差图

**Purpose** / 用途

**Monitor the average and range within each subgroup of equal size.**

监控等容量子组的均值及极差。

**Input** / 输入

**Equal subgroups of 2–10 measurements**

每组 2–10 个读数的等大小子组

**How to use** / 使用方法

**Map subgroup and order; review Xbar and R charts.**

指定子组及顺序，查看 Xbar 和 R 图。

**Expected output** / 预期输出

**Subgroup means, ranges and control limits.**

子组均值、极差及控制限。

**Example** / 示例

**X1  ·  X2  ·  X3  ·  X4  ·  X5**

## **Xbar-S Chart** / 均值标准差图

**Purpose** / 用途

**Monitor changes in subgroup averages and sample standard deviations over time.**

按时间顺序监控各子组的均值及样本标准差。

**Input** / 输入

**Subgroups with at least two measurements each**

每个子组至少两个测量值

**How to use** / 使用方法

**Map subgroup and order; review Xbar and S charts.**

指定子组及顺序，查看 Xbar 和 S 图。

**Expected output** / 预期输出

**Subgroup means, SD and control limits.**

子组均值、标准差及控制限。

**Example** / 示例

**Sequence  ·  Measurement  ·  Batch / 1  ·  9  ·  1**

## **p/np Chart** / p与np图

**Purpose** / 用途

**Monitor the proportion or count of defective units in inspected samples.**

监控抽检样本中不合格品的比例或数量。

**Input** / 输入

**Defective units, inspected units and order**

不合格品数、检验数及顺序

**How to use** / 使用方法

**Use p for fraction, np for fixed sample size.**

比例用 p 图，固定样本量可用 np 图。

**Expected output** / 预期输出

**Attribute chart and signals for defective units.**

不合格品控制图及信号。

**Example** / 示例

**Sequence  ·  Defectives  ·  Size / 1  ·  0  ·  10**

## **c/u Chart** / c与u图

**Purpose** / 用途

**Monitor defect counts or defect rates while accounting for inspection exposure.**

在考虑检验机会数的情况下监控缺陷数或缺陷率。

**Input** / 输入

**Defect counts, opportunities/exposure and order**

缺陷数、机会数/暴露量及顺序

**How to use** / 使用方法

**Use c for constant exposure; u for defects per unit.**

机会数恒定用 c 图，单位缺陷率用 u 图。

**Expected output** / 预期输出

**Defect-count or rate chart with control limits.**

缺陷数或缺陷率控制图及控制限。

**Example** / 示例

**Sequence  ·  Defects  ·  Size / 1  ·  1  ·  2**

## **Nelson Rules** / 纳尔逊规则

**Purpose** / 用途

**Flag control-chart patterns that may indicate a non-random process change.**

识别控制图上的非随机模式，便于调查过程变化。

**Input** / 输入

**Ordered control-chart data and rules 1–8**

有序控制图数据及规则 1–8

**How to use** / 使用方法

**Select Nelson rules; review matched point windows.**

选择 Nelson 规则，核对触发的点序列。

**Expected output** / 预期输出

**Rule-specific signal flags; investigate causes.**

各规则信号；调查原因。

**Example** / 示例

**Sequence, Measurement / Seed 121**

## **Phase I / Phase II** / 第一和第二阶段

**Purpose** / 用途

**Establish control limits from a reviewed baseline, then monitor new data using those limits.**

根据已审核基线建立控制限，再用冻结控制限监控新数据。

**Input** / 输入

**Baseline observations, exclusions and new data**

基线数据、排除点及新数据

**How to use** / 使用方法

**Document exclusions; freeze eligible limits for Phase II.**

记录排除原因，冻结符合条件的限值用于第二阶段。

**Expected output** / 预期输出

**Baseline limits and monitoring signals.**

基线控制限及监控信号。

**Example** / 示例

**Sequence, Measurement / Seed 121**

## **Update Chart** / 更新图表

**Purpose** / 用途

**Add new measurements to an existing study and refresh its chart and signals.**

向现有研究追加测量值并更新图表及信号。

**Input** / 输入

**Identified frozen study + eligible new observations**

已冻结研究及合格新观测值

**How to use** / 使用方法

**Select existing baseline and new data; confirm order.**

选择基线与新数据，确认顺序。

**Expected output** / 预期输出

**Updated signals using registered baseline limits.**

基于已登记控制限的更新信号。

**Example** / 示例

**EngTools → Explorer → Update Chart**

## **Staged Control Chart** / 分阶段控制图

**Purpose** / 用途

**Analyze separately marked process stages with their own control limits.**

为标记的各过程阶段分别计算控制限。

**Input** / 输入

**Ordered measurements with contiguous stage labels**

有序测量值及连续阶段标签

**How to use** / 使用方法

**Map stages; check each stage separately.**

指定阶段，逐阶段检查。

**Expected output** / 预期输出

**Stage-specific control limits and signals.**

各阶段控制限及信号。

**Example** / 示例

**Sequence  ·  Measurement  ·  Stage / 1  ·  10  ·  A**

## **EWMA** / 指数加权移动平均

**Purpose** / 用途

**Use a smoothed control chart to detect small persistent process shifts.**

使用指数加权控制图识别持续的小幅过程偏移。

**Input** / 输入

**Numeric sequence; mean, SD, lambda and L**

数值序列；均值、标准差、lambda 及 L

**How to use** / 使用方法

**Enter reference and smoothing/limit parameters.**

输入参考值、平滑及限值参数。

**Expected output** / 预期输出

**EWMA values, time-varying limits and signals.**

EWMA 值、时变控制限及信号。

**Example** / 示例

**CTQ / 0|1|1|3 / → 1  ·  1  ·  -3  ·  3**

## **CUSUM** / 累积和

**Purpose** / 用途

**Accumulate deviations from a target to detect persistent process shifts.**

累积相对目标的偏差，识别持续过程偏移。

**Input** / 输入

**Numeric sequence; mean, SD, k and h**

数值序列；均值、标准差、k 及 h

**How to use** / 使用方法

**Enter standardized reference allowance and threshold.**

输入标准化参考量和阈值。

**Expected output** / 预期输出

**Positive/negative CUSUM traces and signals.**

正负 CUSUM 曲线及信号。

**Example** / 示例

**CTQ / 0|1|0.5|5 / → 1  ·  0.5  ·  0  ·  5  ·  -5**

## **Process Capability** / 过程能力

**Purpose** / 用途

**Assess how measured values fit specification limits, comparing short-term and overall variation.**

评估测量值与规格限的匹配程度，并比较组内与总体变差。

**Input** / 输入

**Measurements, LSL/USL and subgroup/order fields**

测量值、LSL/USL 及子组/顺序字段

**How to use** / 使用方法

**Enter valid specs; check stability and distribution before interpreting.**

输入有效规格，解释前检查稳定性及分布。

**Expected output** / 预期输出

**Capability indices, histogram and warnings; verdict may be withheld.**

能力指数、直方图和警告；可能不给出判定。

**Example** / 示例

**Measurement  ·  LSL  ·  USL  ·  Target / 100.699  ·  96  ·  104  ·  100**

## **Multiple Cpk Analysis** / 多个Cpk分析

**Purpose** / 用途

**Evaluate several measured characteristics together using each one's own specification limits.**

同时评估多个测量特性，每个特性使用自己的规格限。

**Input** / 输入

**Multiple numeric CTQ columns; LSL:USL for each**

多个数值 CTQ 列；每列 LSL:USL

**How to use** / 使用方法

**Specify each CTQ limit pair in column order.**

按列顺序指定每个 CTQ 的限值。

**Expected output** / 预期输出

**Separate within/overall estimates per CTQ.**

各 CTQ 的组内及整体估计。

**Example** / 示例

**CTQ / 0:6 / → A  ·  5  ·  3  ·  1.5811388300841898  ·  1  ·  0.8862269254527579**

## **Capability Snapshot** / 能力概览

**Purpose** / 用途

**View capability results, the distribution and important warnings in one concise report.**

在一份简明报告中查看能力指数、分布和重要警告。

**Input** / 输入

**Measurements with declared specs and study order**

含规格及顺序的测量值

**How to use** / 使用方法

**Run capability and review the snapshot context.**

运行能力分析，核对快照上下文。

**Expected output** / 预期输出

**Capability report, histogram, assumptions and warnings.**

能力报告、直方图、假设及警告。

**Example** / 示例

**Measurement, LSL / USL / Seed 121**

## **One-sided Capability** / 单侧能力

**Purpose** / 用途

**Evaluate capability when the product has only an upper or lower specification limit.**

产品只有上限或下限时，评估单侧过程能力。

**Input** / 输入

**Numeric measurements; only LSL or USL**

数值测量；仅 LSL 或 USL

**How to use** / 使用方法

**Enter one valid specification limit, not an invented second limit.**

输入一个有效规格限，不虚构另一侧限值。

**Expected output** / 预期输出

**One-sided indices; no two-sided Cp/Cpk verdict.**

单侧指数，不作双侧 Cp/Cpk 判定。

**Example** / 示例

**Sequence  ·  Measurement  ·  USL / 1  ·  10  ·  15**

## **Non-normal Capability** / 非正态能力

**Purpose** / 用途

**Assess performance using a lognormal fit.**

使用对数正态拟合评估性能。

**Input** / 输入

**At least 100 positive measurements; valid specs**

至少 100 个正值测量；有效规格

**How to use** / 使用方法

**Fit lognormal; stop if the log-scale normality check rejects fit.**

拟合对数正态；对数正态性检验拒绝时停止。

**Expected output** / 预期输出

**Quantile-based ratios and observed PPM; lognormal only.**

分位数比值及观测 PPM；仅对数正态。

**Example** / 示例

**A / 3:20 / 4.513009160399771**

## **Observed & Expected PPM** / 实测和预期PPM

**Purpose** / 用途

**Compare the actual count outside specification with the model's estimated defect rate.**

比较实际超规格比例与模型估计的不合格率。

**Input** / 输入

**Numeric measurements and specification limits**

测量值及规格限

**How to use** / 使用方法

**Run capability; distinguish observed defects from fitted tail estimates.**

运行能力分析，区分实际不合格与拟合尾部估计。

**Expected output** / 预期输出

**Observed PPM; expected PPM only when model is valid.**

观测 PPM；模型有效时才给预期 PPM。

**Example** / 示例

**Measurement, LSL / USL / Seed 121**

## **Multi-group Capability** / 分组能力

**Purpose** / 用途

**Calculate capability separately for each lot, machine or selected group.**

按批次、设备或指定分组分别计算过程能力。

**Input** / 输入

**Measurements, grouping keys and applicable specs**

测量值、分组键及适用规格

**How to use** / 使用方法

**Map groups; verify each group uses applicable limits.**

指定分组，确认各组适用限值。

**Expected output** / 预期输出

**Separate group capability summaries and warnings.**

各组独立能力汇总及警告。

**Example** / 示例

**Sequence  ·  Measurement  ·  LSL  ·  USL  ·  Lot / 1  ·  10  ·  5  ·  15  ·  A**

## **Capability Ranking** / 能力排名

**Purpose** / 用途

**Rank comparable capability studies so you can review the weakest ones first.**

对可比较的能力研究排序，优先审核能力较低的组。

**Input** / 输入

**Multiple CTQ columns with comparable specification sidedness**

多个 CTQ 列，规格限侧数应可比

**How to use** / 使用方法

**Enter limits per column; compare like-for-like within indices.**

按列输入限值，比较同类组内指数。

**Expected output** / 预期输出

**Ascending capability ranking; verify comparability.**

能力升序排名；确认可比性。

**Example** / 示例

**CTQ / 0:6 / → A  ·  5  ·  3  ·  1.5811388300841898  ·  1  ·  0.8862269254527579**

## **Capability Confidence Interval** / 能力置信区间

**Purpose** / 用途

**Show uncertainty around capability estimates rather than relying on a single index.**

显示能力指数估计的不确定性，而非只依赖单个数值。

**Input** / 输入

**Measurements, two-sided specs, confidence level**

测量值、双侧规格、置信水平

**How to use** / 使用方法

**Run capability; check sample size and model assumptions.**

运行能力分析，检查样本量与模型假设。

**Expected output** / 预期输出

**Pp/Ppk intervals when supported; small-sample warnings.**

支持时给出 Pp/Ppk 区间；小样本警告。

**Example** / 示例

**Measurement, LSL / USL / Seed 121**

## **Statistical Validity Check** / 统计有效性

**Purpose** / 用途

**Check whether a capability conclusion is supported by stable, sufficient and suitable data.**

在得出能力结论前，检查数据是否充分、稳定且适用。

**Input** / 输入

**Measurements, order/subgroup and specification limits**

测量值、顺序/子组及规格限

**How to use** / 使用方法

**Inspect sufficiency, stability, normality and limits.**

检查样本充分性、稳定性、正态性及限值。

**Expected output** / 预期输出

**Validity warnings and withheld verdict when unsuitable.**

有效性警告；不适合时不判定。

**Example** / 示例

**Measurement, LSL / USL / Seed 121**

## **Calculation Details** / 计算详情

**Purpose** / 用途

**Review reported calculation details.**

核对报告中的计算细节。

**Input** / 输入

**Capability study input and settings**

能力分析输入及设置

**How to use** / 使用方法

**Run or inspect calculation output; review reported constants and estimates.**

运行或查看计算结果，核对常数与估计值。

**Expected output** / 预期输出

**Calculation details available in report; verify method notes.**

报告中的计算细节；核对方法说明。

**Example** / 示例

**Measurement, LSL / USL / Seed 121**

## **MSA Study Generator** / 测量系统研究设计

**Purpose** / 用途

**Create a measurement collection table with every required part, operator and trial.**

创建包含全部零件、测量员和测量次数的 MSA 采集表。

**Input** / 输入

**Part, operator and trial counts; seed**

零件数、测量员数、试验次数及种子

**How to use** / 使用方法

**Set study size and seed; generate collection design.**

设置研究规模及种子，生成采集设计。

**Expected output** / 预期输出

**Randomized Part/Operator/Trial/Measurement table.**

随机化的 Part/Operator/Trial/Measurement 表。

**Example** / 示例

**Part, Operator, Trial, Measurement / Seed 121**

## **Randomized Measurement Order** / 随机测量顺序

**Purpose** / 用途

**Randomize the measurement order to reduce the influence of a fixed sequence.**

随机化测量顺序，减少固定顺序带来的影响。

**Input** / 输入

**Study table and seed**

研究表及随机种子

**How to use** / 使用方法

**Shuffle study rows with a reproducible seed.**

使用可复现种子打乱研究行。

**Expected output** / 预期输出

**Randomized measurement order with source rows.**

随机测量顺序及源行号。

**Example** / 示例

**CTQ / 42 / 1**

## **Gage R&R ANOVA** / 量具分析方差法

**Purpose** / 用途

**Separate repeatability, operator effects and part-to-part variation using a crossed ANOVA study.**

使用交叉 ANOVA 研究区分重复性、测量员效应及零件间变差。

**Input** / 输入

**Part, Operator, Trial, Measurement; balanced crossed data**

Part、Operator、Trial、Measurement；平衡交叉设计

**How to use** / 使用方法

**Map columns and tolerance if applicable; review ANOVA and GRR.**

指定列及适用公差，查看 ANOVA 和 GRR。

**Expected output** / 预期输出

**Variance components, %GRR, ndc and study warnings.**

方差分量、%GRR、ndc 及研究警告。

**Example** / 示例

**Part, Operator, Trial, Measurement / Seed 121**

## **Gage R&R Average & Range** / 量具分析均值极差法

**Purpose** / 用途

**Estimate measurement-system variation with the average-and-range method.**

使用均值与极差法估计测量系统变差。

**Input** / 输入

**Balanced crossed study; 2–10 operators and repeats**

平衡交叉研究；2–10 名测量员及重复次数

**How to use** / 使用方法

**Select study table; review range-method constants.**

选择研究表，核对极差法常数。

**Expected output** / 预期输出

**EV, AV and GRR estimates with warnings.**

EV、AV、GRR 估计及警告。

**Example** / 示例

**Part  ·  Operator  ·  Trial  ·  Measurement / → 0.8862269254527579**

## **Attribute Agreement Analysis** / 属性一致性

**Purpose** / 用途

**Check how consistently inspectors classify samples, including agreement with a reference if available.**

评估检验员分类的一致性，并在有参考标准时比较其准确性。

**Input** / 输入

**Part, Operator, Trial, Assessed; optional Reference; 1 = good**

Part、Operator、Trial、Assessed；可选 Reference；1 为合格

**How to use** / 使用方法

**Select repeated binary ratings; add known reference if available.**

选择重复二元判定；有参考值时添加。

**Expected output** / 预期输出

**Agreement counts; reference-based errors when available.**

一致性计数；有参考值时计算错误。

**Example** / 示例

**Part  ·  Operator  ·  Trial  ·  Assessed  ·  Reference / → A  ·  1  ·  1  ·  0  ·  2  ·  2  ·  0  ·  0  ·  1  ·  —**

## **False Accept / False Reject** / 误收和误拒

**Purpose** / 用途

**Separate false acceptance of bad units from false rejection of good units.**

区分不良品被误接收和良品被误拒收。

**Input** / 输入

**Part, Operator, Trial, Assessed and Reference; 1 = good**

Part、Operator、Trial、Assessed、Reference；1 为合格

**How to use** / 使用方法

**Select repeated ratings with verified reference.**

选择带已验证参考值的重复判定。

**Expected output** / 预期输出

**False-accept/reject counts and rates by operator.**

各测量员误收、误拒计数及比率。

**Example** / 示例

**Part  ·  Operator  ·  Trial  ·  Assessed  ·  Reference / → A  ·  1  ·  1  ·  0  ·  2  ·  2  ·  0  ·  0  ·  1  ·  —**

## **Cohen / Fleiss Kappa** / 卡帕系数

**Purpose** / 用途

**Measure two-rater agreement beyond chance.**

测量超出随机因素的两人一致性。

**Input** / 输入

**Two rating columns for the same items**

同一对象的两列判定

**How to use** / 使用方法

**Select paired ratings; calculate Cohen kappa.**

选择配对判定，计算 Cohen kappa。

**Expected output** / 预期输出

**Observed/expected agreement and Cohen kappa; not Fleiss.**

观测/期望一致性及 Cohen kappa；不含 Fleiss。

**Example** / 示例

**A  ·  B / → 1  ·  0.2  ·  1**

## **Bias Study** / 偏倚

**Purpose** / 用途

**Estimate how far repeated measurements differ on average from a known reference.**

估计重复测量相对已知参考值的平均偏差。

**Input** / 输入

**Repeated readings of a known reference**

已知参考值的重复测量

**How to use** / 使用方法

**Enter reference value; compute signed bias.**

输入参考值，计算有符号偏倚。

**Expected output** / 预期输出

**Bias, sample SD and bias confidence interval.**

偏倚、样本标准差及置信区间。

**Example** / 示例

**CTQ / 3 / → 0  ·  1.5811388300841898  ·  5**

## **Linearity Study** / 线性

**Purpose** / 用途

**Check whether measurement bias changes across the measuring range.**

检查测量偏差是否随测量范围变化。

**Input** / 输入

**Reference and measured values across range**

量程内参考值及测量值

**How to use** / 使用方法

**Compare measured minus reference versus reference.**

将测量值减参考值与参考值作比较。

**Expected output** / 预期输出

**Bias-regression slope and intercept.**

偏倚回归斜率及截距。

**Example** / 示例

**A  ·  B / → 1  ·  1**

## **Stability Study** / 稳定性

**Purpose** / 用途

**Track a stable reference over time to detect changes in the measurement system.**

随时间监控参考件读数，识别测量系统的变化。

**Input** / 输入

**Ordered repeated reference measurements**

按顺序重复测量的参考值

**How to use** / 使用方法

**Run control chart for reference readings over time.**

对参考读数运行时间控制图。

**Expected output** / 预期输出

**Stability chart, limits and signals.**

稳定性图、控制限及信号。

**Example** / 示例

**Sequence, Measurement / Seed 121**

## **Type 1 Gage Study** / 一型量具

**Purpose** / 用途

**Check a single gage's variation and bias relative to a reference and tolerance.**

根据参考值和公差评估单一量具的变差及偏差。

**Input** / 输入

**Repeated readings, reference and tolerance**

重复测量、参考值及公差

**How to use** / 使用方法

**Enter reference and tolerance; review fixed 20% / 6s convention.**

输入参考值与公差，核对固定 20% / 6s 规则。

**Expected output** / 预期输出

**Bias, Cg and Cgk estimates.**

偏倚、Cg 及 Cgk。

**Example** / 示例

**CTQ / 3|10 / → 0  ·  0.21081851067789195**

## **Nested Gage R&R** / 嵌套量具

**Purpose** / 用途

**Analyze a nested measurement study when each operator measures different parts.**

当不同测量员测量各自的零件时，分析嵌套式 MSA 研究。

**Input** / 输入

**Part, Operator, Trial, Measurement; balanced nested data**

Part、Operator、Trial、Measurement；平衡嵌套设计

**How to use** / 使用方法

**Check part IDs are unique to each operator; run nested model.**

确认零件 ID 不跨测量员，运行嵌套模型。

**Expected output** / 预期输出

**Nested variance and mean-square estimates.**

嵌套方差及均方估计。

**Example** / 示例

**Part  ·  Operator  ·  Trial  ·  Measurement / → 0.5**

## **Measurement Method Comparison** / 测量方法比较

**Purpose** / 用途

**Compare measurements from two methods on the same uniquely identified parts.**

根据唯一零件编号比较两种测量方法的配对结果。

**Input** / 输入

**Unique paired ID, Method A and B measurements**

唯一配对 ID、方法 A 和 B 测量值

**How to use** / 使用方法

**Align methods by ID before running; compare paired differences.**

运行前按 ID 对齐，比较配对差值。

**Expected output** / 预期输出

**Mean bias and agreement limits.**

平均偏倚及一致性界限。

**Example** / 示例

**Part  ·  Lab  ·  Line / → 2  ·  0  ·  2  ·  2**

## **Bland-Altman Plot** / 布兰德奥特曼图

**Purpose** / 用途

**Plot the difference between two methods against their average to assess agreement.**

将两种方法的差值对其平均值作图，评估一致性。

**Input** / 输入

**Unique paired ID, Method A and B measurements**

唯一配对 ID、方法 A 和 B 测量值

**How to use** / 使用方法

**Run Bland–Altman; review B−A against pair mean.**

运行 Bland–Altman，查看 B−A 与配对均值。

**Expected output** / 预期输出

**Bias, agreement limits and plot.**

偏倚、一致性界限及图。

**Example** / 示例

**Part  ·  Lab  ·  Line / → 2  ·  0  ·  2  ·  2**

## **Deming Regression** / 戴明回归

**Purpose** / 用途

**Fit a line between two measurement methods when both have measurement error.**

当两种测量方法都存在测量误差时，拟合它们之间的关系。

**Input** / 输入

**Unique paired ID, X/Y measurements; error-variance ratio Y/X**

唯一配对 ID、X/Y 测量值；误差方差比 Y/X

**How to use** / 使用方法

**Enter positive variance ratio and fit Deming regression.**

输入正方差比，拟合 Deming 回归。

**Expected output** / 预期输出

**Slope and intercept for errors-in-variables model.**

考虑两变量误差模型的斜率及截距。

**Example** / 示例

**Part  ·  Lab  ·  Line / 1 / → 1  ·  2**

## **MSA Diagnosis** / 测量系统诊断

**Purpose** / 用途

**Identify which measurement variation is largest and what should be investigated first.**

识别主要测量变差来源并建议优先调查方向。

**Input** / 输入

**Balanced crossed MSA study and settings**

平衡交叉 MSA 研究及设置

**How to use** / 使用方法

**Review GRR components, ndc and study warnings.**

查看 GRR 分量、ndc 及研究警告。

**Expected output** / 预期输出

**MSA variance diagnosis; investigate dominant sources.**

MSA 方差诊断；调查主要来源。

**Example** / 示例

**Part, Operator, Trial, Measurement / Seed 121**

## **Statistical Test Wizard** / 检验向导

**Purpose** / 用途

**Choose between paired and independent t-tests.**

选择配对或独立样本 t 检验。

**Input** / 输入

**Two complete numeric columns**

两列完整数值

**How to use** / 使用方法

**Choose paired or independent samples; confirm test.**

选择配对或独立样本，确认检验。

**Expected output** / 预期输出

**Paired or Welch t-test results.**

配对或 Welch t 检验结果。

**Example** / 示例

**Before  ·  After / 1  ·  3**

## **One-Sample t-test** / 单样本t检验

**Purpose** / 用途

**Check whether a sample mean differs from a specified target value.**

检验样本均值是否不同于指定目标值。

**Input** / 输入

**One numeric column; hypothesized mean**

一列数值；假设均值

**How to use** / 使用方法

**Enter target mean; run two-sided t-test.**

输入目标均值，运行双侧 t 检验。

**Expected output** / 预期输出

**Difference, t, df, p and 95% CI.**

差值、t、df、p 及 95% 区间。

**Example** / 示例

**CTQ / 3 / → 0  ·  0  ·  4  ·  1**

## **Two-Sample t-test** / 双样本t检验

**Purpose** / 用途

**Compare the means of two independent groups, such as two suppliers.**

比较两个独立组的均值，例如两个供应商的数据。

**Input** / 输入

**Two complete independent numeric columns of equal length**

等长的两列完整独立数值

**How to use** / 使用方法

**Select both groups; run two-sided Welch t-test.**

选择两组，运行双侧 Welch t 检验。

**Expected output** / 预期输出

**Mean difference, t, df, p and 95% CI.**

均值差、t、df、p 及 95% 区间。

**Example** / 示例

**A  ·  B / 1  ·  3**

## **Paired t-test** / 配对t检验

**Purpose** / 用途

**Compare before and after readings from the same matched items.**

比较同一批配对对象的前后测量值。

**Input** / 输入

**Two numeric columns paired by row**

按行配对的两列数值

**How to use** / 使用方法

**Align pairs first; run two-sided paired t-test.**

先对齐配对，运行双侧配对 t 检验。

**Expected output** / 预期输出

**B−A difference, t, df, p and 95% CI.**

B−A 差值、t、df、p 及 95% 区间。

**Example** / 示例

**A  ·  B / → 4  ·  5.656854249492381  ·  4**

## **One-Proportion Test** / 单比例检验

**Purpose** / 用途

**Compare an observed success or defect proportion with a target proportion.**

将观察到的成功率或不良率与目标比例比较。

**Input** / 输入

**Successes and trials; null proportion between 0 and 1**

成功数及试验数；假设比例介于 0 和 1

**How to use** / 使用方法

**Enter reference proportion; run exact binomial test.**

输入参考比例，运行精确二项检验。

**Expected output** / 预期输出

**Observed proportion, exact p and Wilson 95% CI.**

观测比例、精确 p 及 Wilson 95% 区间。

**Example** / 示例

**Success  ·  Trials / 0.5 / → 0  ·  0.0625**

## **Two-Proportion Test** / 双比例检验

**Purpose** / 用途

**Compare proportions from two independent samples using their actual counts.**

根据实际计数及样本量比较两个独立样本的比例。

**Input** / 输入

**Two rows of successes and total trials**

两行成功数及总试验数

**How to use** / 使用方法

**Compare independent proportions; check expected counts.**

比较独立比例，检查期望频数。

**Expected output** / 预期输出

**Difference, z, p and Newcombe interval; small-count warning.**

差值、z、p 及 Newcombe 区间；小计数警告。

**Example** / 示例

**Success  ·  Trials / → 0  ·  0  ·  1**

## **Chi-square** / 卡方检验

**Purpose** / 用途

**Check whether two categorical variables are associated using a contingency table.**

通过列联表检验两个分类变量是否相关。

**Input** / 输入

**2×2 contingency table of counts**

2×2 列联频数表

**How to use** / 使用方法

**Run Pearson chi-square; review minimum expected count.**

运行 Pearson 卡方检验，核对最小期望频数。

**Expected output** / 预期输出

**Chi-square statistic and p-value.**

卡方统计量及 p 值。

**Example** / 示例

**A  ·  B / → 0  ·  1**

## **Fisher Exact** / 费舍尔精确检验

**Purpose** / 用途

**Compare two categorical groups using Fisher's exact test, useful for small counts.**

使用 Fisher 精确检验比较两个分类组，适用于较小计数。

**Input** / 输入

**2×2 contingency table of counts**

2×2 列联频数表

**How to use** / 使用方法

**Run two-sided probability-ordering Fisher exact test.**

运行双侧概率排序 Fisher 精确检验。

**Expected output** / 预期输出

**Exact p-value and expected-count information.**

精确 p 值及期望频数信息。

**Example** / 示例

**A  ·  B / 1  ·  9**

## **Variance Test** / 方差检验

**Purpose** / 用途

**Compare two sample variances with an F-test.**

用 F 检验比较两样本方差。

**Input** / 输入

**Two independent approximately normal numeric samples**

两个近似正态的独立数值样本

**How to use** / 使用方法

**Run two-sided F-test; check normality assumptions.**

运行双侧 F 检验，检查正态假设。

**Expected output** / 预期输出

**Variance ratio F, df and p; not Levene.**

方差比 F、df 及 p；不含 Levene。

**Example** / 示例

**A  ·  B / → 1  ·  4  ·  4  ·  1**

## **One-way ANOVA** / 单因素方差分析

**Purpose** / 用途

**Compare the means of several groups defined by one factor.**

按单一因素比较多个组的均值，例如不同设备。

**Input** / 输入

**Numeric response and one categorical factor**

数值响应及一个分类因子

**How to use** / 使用方法

**Select columns; check independent groups and assumptions.**

选择列，检查独立组及假设。

**Expected output** / 预期输出

**ANOVA SS, df, MS, F, p and group sizes.**

ANOVA SS、df、MS、F、p 及组样本量。

**Example** / 示例

**A  ·  B / → A  ·  9  ·  1  ·  18**

## **Two-way ANOVA** / 双因素方差分析

**Purpose** / 用途

**Assess the effects of two factors and their interaction when the design supports it.**

在试验设计支持时，评估两个因素及其交互作用。

**Input** / 输入

**Numeric response and two crossed factors; balanced repeats**

数值响应及两个交叉因子；平衡重复

**How to use** / 使用方法

**Select balanced design; review main effects and interaction.**

选择平衡设计，查看主效应及交互作用。

**Expected output** / 预期输出

**Two-way ANOVA table with interaction.**

含交互项的双因素 ANOVA 表。

**Example** / 示例

**A  ·  B  ·  C / 0  ·  0  ·  0**

## **Non-parametric Tests** / 非参数检验

**Purpose** / 用途

**Compare samples using ranks.**

通过秩比较样本。

**Input** / 输入

**Two numeric sample columns**

两列数值样本

**How to use** / 使用方法

**Type independent, paired or kruskal to match the study design.**

按试验设计输入 independent、paired 或 kruskal。

**Expected output** / 预期输出

**Mann–Whitney (independent), Wilcoxon signed rank (paired) or Kruskal–Wallis; choose in the input box.**

Mann–Whitney（独立）、Wilcoxon 符号秩（配对）或 Kruskal–Wallis，在输入框中选择。

**Example** / 示例

**A  ·  B / → 0  ·  0.2452781168067728**

## **Linear Regression** / 线性回归

**Purpose** / 用途

**Estimate how a response changes with one numeric predictor.**

估计响应值随一个数值预测变量的变化关系。

**Input** / 输入

**Numeric X and Y columns**

数值 X 和 Y 列

**How to use** / 使用方法

**Fit a straight line; inspect residuals and assumptions.**

拟合直线，检查残差及假设。

**Expected output** / 预期输出

**Slope, intercept, r, R² and residual plot.**

斜率、截距、r、R² 及残差图。

**Example** / 示例

**A  ·  B / → 2  ·  1  ·  1  ·  5**

## **Multiple Regression** / 多元回归

**Purpose** / 用途

**Estimate a response using several numeric predictors while checking model validity.**

使用多个数值预测变量估计响应，并检查模型有效性。

**Input** / 输入

**Numeric predictors followed by response; sufficient rows**

数值预测列，最后为响应；足够行数

**How to use** / 使用方法

**Select table; fit QR regression and check rank.**

选择表格，拟合 QR 回归并检查秩。

**Expected output** / 预期输出

**Coefficients and model results; reject rank-deficient input.**

系数及模型结果；拒绝秩亏输入。

**Example** / 示例

**A  ·  B  ·  C / → Intercept  ·  1  ·  3**

## **Sample Size & Power** / 样本量和功效

**Purpose** / 用途

**Estimate how many samples are needed to detect a meaningful difference at a chosen power.**

估计在指定检验功效下检测有意义差异所需的样本量。

**Input** / 输入

**Effect, SD, alpha, target power and number of groups**

效应、标准差、alpha、目标功效及组数

**How to use** / 使用方法

**Enter supported one-mean or equal-group t-study parameters.**

输入支持的单均值或等样本组 t 研究参数。

**Expected output** / 预期输出

**Required n per group and achieved power.**

每组所需 n 及实际功效。

**Example** / 示例

**CTQ / 1|2|0.05|0.8|1 / 1**

## **DOE** / 试验设计

**Purpose** / 用途

**Generate randomized two-level factorial designs.**

生成随机化双水平全因子设计。

**Input** / 输入

**Factor count, replicates and seed**

因子数、重复次数及种子

**How to use** / 使用方法

**Generate randomized two-level full factorial runs.**

生成随机化双水平全因子试验。

**Expected output** / 预期输出

**Design matrix for data collection; response analysis pending.**

用于采集数据的设计矩阵；响应分析待支持。

**Example** / 示例

**CTQ / 3|2|121 / 1**

## **Pareto Chart** / 排列图

**Purpose** / 用途

**Rank defect categories by frequency so you can focus on the largest contributors.**

按缺陷频数排序，优先关注主要缺陷类别。

**Input** / 输入

**Defect category and optional count/group fields**

缺陷类别及可选计数/分组字段

**How to use** / 使用方法

**Select categories; review frequency and cumulative share.**

选择类别，查看频数与累计占比。

**Expected output** / 预期输出

**Pareto chart and vital-few categories.**

Pareto 图及关键少数类别。

**Example** / 示例

**Category, Count / Seed 121**

## **Drill-down Pareto** / 下钻排列图

**Purpose** / 用途

**Break one defect category into its contributing lots, machines or subcategories.**

将一个缺陷类别按批次、设备或子类别细分，找出集中来源。

**Input** / 输入

**Parent category, child category and count; chosen parent**

父类别、子类别及计数；指定父类别

**How to use** / 使用方法

**Select parent; review child groups including missing labels.**

选择父类别，查看子组及缺失标签。

**Expected output** / 预期输出

**Drill-down frequency ranking.**

下钻频数排名。

**Example** / 示例

**A  ·  B  ·  C / a / → B  ·  2**

## **Weighted Pareto** / 加权排列图

**Purpose** / 用途

**Rank defects by weighted impact rather than count alone.**

按加权影响对缺陷排序，而非仅按频数。

**Input** / 输入

**Category, count and nonnegative weight**

类别、计数及非负权重

**How to use** / 使用方法

**Multiply counts by explicit weights; compare impact.**

将计数乘以明确权重，比较影响。

**Expected output** / 预期输出

**Weighted Pareto and cumulative impact share.**

加权 Pareto 及累计影响占比。

**Example** / 示例

**A  ·  B  ·  C / → a  ·  10  ·  5  ·  —  ·  0.5555555555555556**

## **Fishbone Generator** / 鱼骨图

**Purpose** / 用途

**Organize possible causes into a fishbone diagram and retain their evidence status.**

将潜在原因整理为鱼骨图，并保留证据及确认状态。

**Input** / 输入

**6M, Cause, Status, Evidence or reason**

6M、Cause、Status、Evidence or reason

**How to use** / 使用方法

**Enter causes and evidence status; review diagram.**

输入原因及证据状态，查看图。

**Expected output** / 预期输出

**Fishbone with suspected/verified/rejected causes; not root-cause proof.**

带疑似/验证/排除状态的鱼骨图；不自动证明根因。

**Example** / 示例

**6M  ·  Cause  ·  Status  ·  Evidence or reason / Machine  ·  Wear  ·  Suspected  ·  Check spindle**

## **Stratification Analysis** / 分层分析

**Purpose** / 用途

**Compare defect rates across groups.**

比较各组缺陷率。

**Input** / 输入

**Group, defect count and exposure columns**

分组、缺陷数及机会数列

**How to use** / 使用方法

**Aggregate counts and exposure by group.**

按组汇总缺陷数与机会数。

**Expected output** / 预期输出

**Group rates and denominator information.**

各组比率及分母信息。

**Example** / 示例

**A  ·  B  ·  C / → a  ·  0.1  ·  3  ·  30**

## **Before/After Effectiveness** / 前后对比

**Purpose** / 用途

**Compare paired before/after measurements.**

比较配对的前后测量值。

**Input** / 输入

**Two numeric columns paired before and after**

前后配对的两列数值

**How to use** / 使用方法

**Align pairs; run paired comparison of after minus before.**

对齐配对，比较后值减前值。

**Expected output** / 预期输出

**Mean difference, CI and paired test results.**

均值差、置信区间及配对检验结果。

**Example** / 示例

**A  ·  B / → 4  ·  5.656854249492381**

## **Defect Heatmap** / 缺陷热图

**Purpose** / 用途

**Compare defect rates by defect and group.**

按缺陷及分组比较比率。

**Input** / 输入

**Defect, machine/group, count and exposure columns**

缺陷、机器/分组、计数及机会数列

**How to use** / 使用方法

**Aggregate by defect/group; compare rates.**

按缺陷和分组汇总，比较比率。

**Expected output** / 预期输出

**Rate table and bar chart; full matrix display unconfirmed.**

比率表及柱图；完整矩阵尚未确认。

**Example** / 示例

**A  ·  B  ·  C  ·  D / a  ·  b  ·  2  ·  0**

## **Trend Analysis** / 趋势分析

**Purpose** / 用途

**Track quality rates in chronological order.**

按时间顺序跟踪质量比率。

**Input** / 输入

**ISO period labels, defect count and exposure**

ISO 时期标签、缺陷数及机会数

**How to use** / 使用方法

**Aggregate by period; review date order and missing periods.**

按时期汇总，核对日期顺序及缺失时期。

**Expected output** / 预期输出

**Chronological rate trend; verify gaps.**

按时间排序的比率趋势；核对缺口。

**Example** / 示例

**A  ·  B  ·  C / → 2025-01-01  ·  0.2**

## **Quality Dashboard** / 质量看板

**Purpose** / 用途

**Summarize quality measurements and chart signals across selected characteristics or groups.**

汇总选定特性或分组的质量指标与图表信号。

**Input** / 输入

**Measurement table, specs and selected groups**

测量表、规格及选定分组

**How to use** / 使用方法

**Map CTQ and groups; review stability and metrics.**

指定 CTQ 和分组，查看稳定性及指标。

**Expected output** / 预期输出

**Dashboard with linked metrics and charts on copy.**

副本上关联指标和图表的仪表板。

**Example** / 示例

**Sequence, Measurement / Seed 121**

## **AQL Sampling** / AQL抽样

**Purpose** / 用途

**Evaluate inspection against an approved sampling plan.**

按已批准抽样方案评估检验结果。

**Input** / 输入

**Approved single-sampling plan and actual inspection counts**

已批准的单次抽样方案及实际检验计数

**How to use** / 使用方法

**Enter revision, lot, n, Ac/Re and observed count or use approved lookup; never invent plan.**

输入版本、批量、n、Ac/Re 及观测数，或查批准表；不得虚构方案。

**Expected output** / 预期输出

**Sampling outcome or incomplete/required instruction; no shipment authorization.**

抽样结论或未完成/需指示；非出货授权。

**Example** / 示例

**PlanRevision  ·  LotSize  ·  SampleSize  ·  Ac  ·  Re  ·  Inspected  ·  Count / → TRAIN v1  ·  Reject**

## **Defect Concentration Analysis** / 缺陷集中度

**Purpose** / 用途

**Rank defect frequency by location ID.**

按位置 ID 排列缺陷频数。

**Input** / 输入

**Location ID column; one row per defect occurrence**

位置 ID 列；每行一次缺陷

**How to use** / 使用方法

**Count occurrences by location ID.**

按位置 ID 计数。

**Expected output** / 预期输出

**Location frequency ranking; no XY spatial analysis yet.**

位置频数排名；尚无 XY 空间分析。

**Example** / 示例

**A / → X  ·  2**

## **Screening Effectiveness** / 筛选有效性

**Purpose** / 用途

**Compare screening decisions with verified results to identify escapes and false rejects.**

比较筛选判定与验证结果，识别漏检和误拒。

**Input** / 输入

**Unique unit ID, screening result and verified result; 1 = good**

唯一产品 ID、筛查及验证结果；1 为合格

**How to use** / 使用方法

**Align verification before running; leave unknown reference blank.**

运行前对齐验证结果，未知参考留空。

**Expected output** / 预期输出

**Escapes, false rejects and unverified count.**

漏检、误拒及未验证数量。

**Example** / 示例

**A  ·  B  ·  C / → 1  ·  2  ·  1  ·  2  ·  1**

## **Save Preset** / 保存预设

**Purpose** / 用途

**Save validated analysis settings so you do not have to configure the same study again.**

保存已验证的分析设置，下次无需重复配置。

**Input** / 输入

**Analysis settings and preset name**

分析设置及预设名称

**How to use** / 使用方法

**Validate mappings/settings; save locally under a valid name.**

验证映射与设置，以有效名称本地保存。

**Expected output** / 预期输出

**Reusable local preset.**

可复用本地预设。

**Example** / 示例

**EngTools → Explorer → Save Preset**

## **Run Preset** / 运行预设

**Purpose** / 用途

**Apply a saved analysis preset to a new table after checking required columns.**

检查所需字段后，将已保存的分析预设应用到新表。

**Input** / 输入

**Saved preset and compatible input table**

已保存预设及兼容输入表

**How to use** / 使用方法

**Choose preset; verify required columns before running.**

选择预设，运行前验证必需列。

**Expected output** / 预期输出

**Result of validated preset run.**

已验证预设的运行结果。

**Example** / 示例

**EngTools → Explorer → Run Preset**

## **Saved Workflow** / 保存的流程

**Purpose** / 用途

**Save a supported sequence of analysis steps so it can be repeated later.**

保存受支持的处理步骤序列，便于以后重复执行。

**Input** / 输入

**Folder, inspection preset and supported workflow steps**

文件夹、检验预设及受支持流程步骤

**How to use** / 使用方法

**Choose allowed sequence and required settings; verify inputs.**

选择允许的顺序及设置，验证输入。

**Expected output** / 预期输出

**Reusable workflow/configuration and run output where supported.**

可复用流程/配置及受支持的运行结果。

**Example** / 示例

**EngTools → Explorer → Saved Workflow**

## **Batch Processing** / 批处理

**Purpose** / 用途

**Apply a validated workflow to multiple inputs and track each result separately.**

将已验证的工作流应用于多个输入，并分别记录结果。

**Input** / 输入

**Input folder and validated workflow**

输入文件夹及已验证流程

**How to use** / 使用方法

**Confirm input selection and destinations; review each file log.**

确认输入与目标，查看各文件日志。

**Expected output** / 预期输出

**Batch results with skipped/failed inputs identified.**

批量结果及跳过/失败输入标识。

**Example** / 示例

**EngTools → Explorer → Batch Processing**

## **Favorite Tools** / 收藏

**Purpose** / 用途

**Pin frequently used tools so they are easier to find.**

收藏常用工具，便于快速打开。

**Input** / 输入

**Tool ID in Explorer**

Explorer 中的工具 ID

**How to use** / 使用方法

**Pin or unpin a tool; open Favorites filter.**

固定或取消固定工具，打开 Favorites 筛选。

**Expected output** / 预期输出

**Saved favorite tool list.**

已保存的收藏工具列表。

**Example** / 示例

**EngTools → Explorer → Favorite Tools**

## **Recent Tools** / 最近使用

**Purpose** / 用途

**Reopen tools from your recent successful actions.**

从最近成功执行的操作中重新打开工具。

**Input** / 输入

**Recently successful tool actions**

最近成功的工具操作

**How to use** / 使用方法

**Open Recent Tools and select a recorded tool.**

打开 Recent Tools 并选择已记录工具。

**Expected output** / 预期输出

**Recent tool list without raw workbook values.**

近期工具列表，不含工作簿原始值。

**Example** / 示例

**EngTools → Explorer → Recent Tools**

## **Search Tool** / 查找工具

**Purpose** / 用途

**Find a tool by name, acronym or task, even if you do not remember its full name.**

按名称、缩写或任务查找工具，无需记住全名。

**Input** / 输入

**Tool name, ID, acronym or keyword**

工具名称、ID、缩写或关键词

**How to use** / 使用方法

**Type in search; filter and select the desired tool.**

输入搜索内容，筛选并选择工具。

**Expected output** / 预期输出

**Matching tool list; selection alone does not run it.**

匹配列表；仅选择不会执行。

**Example** / 示例

**EngTools → Explorer → Search Tool**

## **Custom Keyboard Shortcuts** / 快捷键

**Purpose** / 用途

**Assign shortcuts inside the launcher and check for duplicate bindings.**

在启动器中分配快捷键并检查重复绑定。

**Input** / 输入

**Unused letter and tool ID**

未用字母及工具 ID

**How to use** / 使用方法

**Bind letter; enter slash plus letter in Explorer search.**

绑定字母，在 Explorer 搜索框输入 / 加字母。

**Expected output** / 预期输出

**Launcher shortcut, not a global keyboard hook.**

启动器快捷方式，非全局键盘钩子。

**Example** / 示例

**EngTools → Explorer → Custom Keyboard Shortcuts**

## **Preview Before Apply** / 预览

**Purpose** / 用途

**Review selected data before applying a tool.**

执行工具前查看选区。

**Input** / 输入

**Selected table or range**

选定表格或区域

**How to use** / 使用方法

**Open preview and inspect range, dimensions and copy policy.**

打开预览，查看范围、尺寸及副本规则。

**Expected output** / 预期输出

**Selection summary; no data edits.**

选区摘要，不修改数据。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Safe Output** / 安全输出

**Purpose** / 用途

**Review source and copy policy.**

核对源数据及副本规则。

**Input** / 输入

**Selected table or range**

选定表格或区域

**How to use** / 使用方法

**Review source address and working-copy policy before run.**

运行前核对源地址与工作副本规则。

**Expected output** / 预期输出

**Safe-output summary; original unchanged.**

安全输出摘要，原数据不变。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Undo Last Operation** / 撤销

**Purpose** / 用途

**Safely remove an eligible disposable copy.**

安全删除符合条件的临时副本。

**Input** / 输入

**Last eligible disposable B13 copy in unsaved workbook**

未保存工作簿中最后一个符合条件的 B13 临时副本

**How to use** / 使用方法

**Confirm exact unchanged copy; refuse if edited or dependencies uncertain.**

确认确切且未修改的副本；已编辑或依赖不明时拒绝。

**Expected output** / 预期输出

**Removal only after safety checks; never general Excel Undo.**

仅安全检查通过后删除；不是通用 Excel 撤销。

**Example** / 示例

**EngTools → Explorer → Undo Last Operation**

## **Live Report** / 动态报告

**Purpose** / 用途

**Keep a report linked to its working data so supported metrics respond to edits.**

保持报告与工作数据关联，使受支持的指标随编辑更新。

**Input** / 输入

**Supported analysis and working data range**

受支持分析及工作数据范围

**How to use** / 使用方法

**Choose linked output; review formula and chart dependencies.**

选择关联输出，核对公式和图表依赖。

**Expected output** / 预期输出

**Live report on copy; refresh/re-run if structure changes.**

副本上的实时报告；结构变化时刷新或重跑。

**Example** / 示例

**Sequence, Measurement / Seed 121**

## **Standalone Report** / 独立报告

**Purpose** / 用途

**Export a standalone report snapshot.**

导出独立报告快照。

**Input** / 输入

**Registered EngTools output and destination folder**

已登记 EngTools 结果及目标文件夹

**How to use** / 使用方法

**Export calculated values and chart pictures; inspect reopened file.**

导出计算值和图表图片，检查重新打开的文件。

**Expected output** / 预期输出

**Independent XLSX snapshot, not editable live report.**

独立 XLSX 快照，非可编辑实时报告。

**Example** / 示例

**EngTools → Explorer → Standalone Report**

## **Export Report PDF** / 导出PDF

**Purpose** / 用途

**Export selected report pages to a PDF with a unique filename.**

使用唯一文件名将选定报告页面导出为 PDF。

**Input** / 输入

**Report pages or selected range; destination folder**

报告页或选区；目标文件夹

**How to use** / 使用方法

**Confirm print area and PDF destination; review exported layout.**

确认打印区域与 PDF 目标，检查导出布局。

**Expected output** / 预期输出

**PDF report; verify file name and pagination.**

PDF 报告；核对文件名及分页。

**Example** / 示例

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Settings Import/Export** / 设置导入导出

**Purpose** / 用途

**Export settings for backup or import a compatible settings file after validation.**

备份设置，或验证后导入兼容的设置文件。

**Input** / 输入

**Compatible local settings file or export location**

兼容本地设置文件或导出位置

**How to use** / 使用方法

**Validate import before replacing preferences; export backup.**

替换设置前验证导入；导出备份。

**Expected output** / 预期输出

**Imported settings or UTF-8 backup file.**

导入设置或 UTF-8 备份文件。

**Example** / 示例

**EngTools → Explorer → Settings Import/Export**

## **Diagnostic Log** / 诊断日志

**Purpose** / 用途

**Review diagnostic records to understand a failed build or tool run without exposing raw measurements.**

查看诊断记录以定位构建或运行失败，同时不暴露原始测量数据。

**Input** / 输入

**Local diagnostic history**

本地诊断历史

**How to use** / 使用方法

**Open log and inspect relevant build/run entries.**

打开日志，查看相关构建/运行记录。

**Expected output** / 预期输出

**Diagnostic information; not raw measurement data.**

诊断信息，不含原始测量数据。

**Example** / 示例

**EngTools → Explorer → Diagnostic Log**

## **Help & Example Data** / 帮助和示例

**Purpose** / 用途

**Read a short guide, inspect an example and load synthetic data to practice.**

阅读简明帮助、查看直观示例并加载合成数据练习。

**Input** / 输入

**Tool selected in Help Center**

Help Center 中选定工具

**How to use** / 使用方法

**Read guide and preview; load synthetic data only when available.**

阅读指南和示例；仅在可用时加载合成数据。

**Expected output** / 预期输出

**Help and teaching example; manual steps for unavailable loaders.
More (Shift + click): J28 Multilingual Glossary
Wheel unavailable? Use scrollbars and arrow keys.**

帮助及教学示例；无加载器时按手动步骤。
更多功能（按住 Shift 单击）: J28 Multilingual Glossary
滚轮不可用时，请用滚动条和方向键。

**Example** / 示例

**EngTools → Explorer → Help & Example Data**

## **English / Vietnamese / Chinese** / 语言

**Purpose** / 用途

**Choose interface language preferences.**

选择界面语言偏好。

**Input** / 输入

**Language preference**

语言偏好

**How to use** / 使用方法

**In Help choose VN or ZH; English stays visible. Ribbon uses its own settings.**

Help 选择 VN 或 ZH，始终显示英语。Ribbon 使用独立设置。

**Expected output** / 预期输出

**Localized interface; workbook data unchanged.**

本地化界面，工作簿数据不变。

**Example** / 示例

**EngTools → Explorer → English / Vietnamese / Chinese**

## **Refresh Analysis** / 刷新分析

**Purpose** / 用途

**Rerun a registered analysis after confirming its source and settings are still compatible.**

确认来源及设置仍兼容后，重新运行已登记的分析。

**Input** / 输入

**Registered dashboard, capability, gage or Pareto output**

已登记的 dashboard、capability、gage 或 Pareto 结果

**How to use** / 使用方法

**Select registered data; confirm current configuration and rerun.**

选择已登记数据，确认当前配置并重跑。

**Expected output** / 预期输出

**Refreshed analysis on working copy.**

工作副本中的更新分析。

**Example** / 示例

**EngTools → Explorer → Refresh Analysis**

## **Analysis History** / 分析历史

**Purpose** / 用途

**List registered analysis outputs.**

列出已登记的分析结果。

**Input** / 输入

**Workbook with registered EngTools outputs**

含已登记 EngTools 结果的工作簿

**How to use** / 使用方法

**Open History and review recorded output names and modes.**

打开 History，核对结果名称及模式。

**Expected output** / 预期输出

**Registered output list; missing-output handling requires final validation.**

已登记结果列表；缺失结果处理待最终验证。

**Example** / 示例

**EngTools → Explorer → Analysis History**

