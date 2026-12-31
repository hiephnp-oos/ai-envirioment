# EngTools 1.0

## **Advanced Selection**

**Purpose**

**Select only cells that meet a condition, such as blanks, errors or a chosen color.**

**Input**

**Cell range**

**How to use**

**Choose blank, error, number, text or color criteria.**

**Expected output**

**Matching cells selected; values unchanged.
More (Shift + click): J08 Conditional Row Manager**

**Example**

**ID  ·  Value / A  ·  10**

## **Filter by List**

**Purpose**

**Keep records whose key appears in your reference list.**

**Input**

**Data table + lookup list; key in first column**

**How to use**

**Select both tables; match keys exactly, including text type.**

**Expected output**

**Rows with matching keys.
More (Shift + click): J08 Conditional Row Manager**

**Example**

**A / + A / → 1**

## **Select Same/Different**

**Purpose**

**Compare keys in two lists.**

**Input**

**Two tables; first column is key**

**How to use**

**Choose same or different; compare first-table keys to second table.**

**Expected output**

**Matching or nonmatching rows from first table.**

**Example**

**A / + A / different / → 001**

## **Duplicate Manager**

**Purpose**

**Flag repeated keys before cleanup.**

**Input**

**Table; key in first column**

**How to use**

**Select the table; review repeat keys before any removal.**

**Expected output**

**Review column: First or Duplicate; no automatic deletion.**

**Example**

**A / → 001  ·  First**

## **Smart Data Cleaning**

**Purpose**

**Remove unwanted spaces and hidden characters without changing meaningful text.**

**Input**

**Table with text cells**

**How to use**

**Run cleanup to trim and normalize spaces and hidden characters.**

**Expected output**

**Cleaned text on working copy.**

**Example**

**A / → a b**

## **Text Toolkit**

**Purpose**

**Split text by a delimiter.**

**Input**

**One text column; delimiter**

**How to use**

**Enter the delimiter; split text into fields.**

**Expected output**

**Separate columns; empty fields retained.**

**Example**

**A / : / → a  ·    ·  b**

## **Number Conversion**

**Purpose**

**Convert numeric text to numbers while keeping identifiers such as 001 as text.**

**Input**

**Numeric-text columns; decimal and thousands setting**

**How to use**

**Specify separators and intended columns; keep IDs as text.**

**Expected output**

**Numbers in selected fields, unchanged identifier text.**

**Example**

**A / , / → 1.5**

## **Date Conversion**

**Purpose**

**Convert text dates into a consistent date format using the correct day and month order.**

**Input**

**Text dates; DMY, MDY or ISO**

**How to use**

**Choose source format; reject invalid calendar dates.**

**Expected output**

**Consistent ISO date text.**

**Example**

**A / DMY / → 2024-02-29**

## **Fill Blank Cells**

**Purpose**

**Forward-fill blanks within each group.**

**Input**

**Table; group key in first column**

**How to use**

**Run forward fill within group; leave formulas and nonblank cells alone.**

**Expected output**

**True blanks filled from earlier group values.
More (Shift + click): J13 Advanced Fill**

**Example**

**A  ·  B / → A  ·  0**

## **Unmerge & Fill**

**Purpose**

**Unmerge a complete merged area and repeat its original value in each cell.**

**Input**

**Complete merged area**

**How to use**

**Select all merged cells; run on a working copy.**

**Expected output**

**Unmerged cells filled with original merged value.**

**Example**

**Lot  ·  Item / A  ·  X**

## **Visible Cells Only**

**Purpose**

**Select visible cells only, leaving hidden rows out of the selection.**

**Input**

**Range with hidden or filtered cells**

**How to use**

**Select range and run Visible Cells Only.**

**Expected output**

**Visible cells selected, data unchanged.**

**Example**

**ID  ·  Value / A  ·  10**

## **Advanced Find & Replace**

**Purpose**

**Replace matching text in a chosen range without accidentally editing unrelated cells.**

**Input**

**Text table; find and replacement**

**How to use**

**Enter find and replacement separated by a vertical bar; review copy.**

**Expected output**

**Literal text replaced; formulas protected.
More (Shift + click): J10 Formula Token Replace; J18 Find Across Workbooks**

**Example**

**A / A|B / → BB**

## **Fuzzy Matching**

**Purpose**

**Rank similar text pairs for review.**

**Input**

**One text-key column; up to 500 short keys**

**How to use**

**Select column; review similar pairs and scores before any merge.**

**Expected output**

**Ranked pairs, row numbers and similarity 0–1.**

**Example**

**AB12  /  AB13  →  0.75**

## **Random Sampling**

**Purpose**

**Draw a random sample of records without selecting the same record twice.**

**Input**

**Table; sample size and seed**

**How to use**

**Set sample size and seed; sample without replacement.**

**Expected output**

**Random subset with source row IDs.**

**Example**

**CTQ / 3|121 / 1**

## **Advanced Sorting**

**Purpose**

**Sort complete rows by the first column.**

**Input**

**Table; first column as sort key**

**How to use**

**Choose ascending or descending order.**

**Expected output**

**Sorted complete rows; ties retain source order.**

**Example**

**CTQ / desc / → 5**

## **Data Validation Inspector**

**Purpose**

**Find cells with missing or violated validation rules.**

**Input**

**Selected cells with validation rules**

**How to use**

**Inspect existing rules and flagged cells.**

**Expected output**

**Cell addresses and validation findings.**

**Example**

**ID  ·  Value / A  ·  10**

## **Auto Format Table**

**Purpose**

**Format a data range as a readable table.**

**Input**

**Range + style**

**How to use**

**Choose range and style; preview header, borders and number formats.**

**Expected output**

**A numbered copy formatted as a table with a bold header; values unchanged.
More (Shift + click): J16 Conditional Format Manager; J23 Custom Table Templates**

**Example**

**EngTools → Explorer → Auto Format Table**

## **Image Manager**

**Purpose**

**Insert pictures from a folder next to matching names.**

**Input**

**Folder + key column + target range**

**How to use**

**Match embedded PNG/JPEG files by exact filename stem; preview unmatched and duplicate keys.**

**Expected output**

**A numbered copy with one picture placed for each matching name.
More (Shift + click): J03 Resize & Align Images; J24 Watermark & Stamp**

**Example**

**EngTools → Explorer → Image Manager**

## **Copy Multiple Ranges**

**Purpose**

**Copy Multiple Ranges**

**Input**

**Ranges + destination + layout**

**How to use**

**Select ranges and stack vertically or horizontally; check dimensions and collisions.**

**Expected output**

**A numbered copy with the selected ranges stacked into one block.**

**Example**

**EngTools → Explorer → Copy Multiple Ranges**

## **Paste Special Plus**

**Purpose**

**Paste Special Plus**

**Input**

**Source range + target + mode**

**How to use**

**Choose values, formats, transpose or skip blanks; preview destination footprint.**

**Expected output**

**A numbered copy with values pasted as chosen (for example, transposed).**

**Example**

**EngTools → Explorer → Paste Special Plus**

## **Insert Rows / Columns**

**Purpose**

**Insert Rows / Columns**

**Input**

**Range + interval + count**

**How to use**

**Choose axis and interval; preview inserted positions and check worksheet bounds.**

**Expected output**

**A numbered copy with blank rows or columns inserted at the chosen interval.**

**Example**

**EngTools → Explorer → Insert Rows / Columns**

## **Advanced Numbering**

**Purpose**

**Advanced Numbering**

**Input**

**Target + start + step + group**

**How to use**

**Set start, step, padding and optional group reset; preview text IDs.**

**Expected output**

**A numbered copy with a new padded ID column.**

**Example**

**EngTools → Explorer → Advanced Numbering**

## **Cross Join**

**Purpose**

**Cross Join**

**Input**

**Two or more lists**

**How to use**

**Select lists; preview product of counts before generating combinations.**

**Expected output**

**Every combination of the selected lists, one per row.**

**Example**

**EngTools → Explorer → Cross Join**

## **Batch Notes**

**Purpose**

**Batch Notes**

**Input**

**Cell range + note text**

**How to use**

**Add, replace or export legacy cell notes; preview existing notes and skip threaded comments.**

**Expected output**

**A numbered copy with notes added to the selected cells.**

**Example**

**EngTools → Explorer → Batch Notes**

## **Unit Conversion**

**Purpose**

**Unit Conversion**

**Input**

**Values + dimension + from/to units**

**How to use**

**Choose compatible units and precision; reject incompatible dimensions.**

**Expected output**

**A numbered copy with values converted to the chosen unit and precision.**

**Example**

**EngTools → Explorer → Unit Conversion**

## **Working Day Calculator**

**Purpose**

**Working Day Calculator**

**Input**

**Dates + weekend + holiday list**

**How to use**

**Choose count or offset; declare inclusive endpoints and holiday calendar.**

**Expected output**

**Working-day count or target date for each row.**

**Example**

**EngTools → Explorer → Working Day Calculator**

## **Advanced Random Generator**

**Purpose**

**Advanced Random Generator**

**Input**

**Mode + parameters + shape + seed**

**How to use**

**Choose distribution, bounds, precision, count and uniqueness; preview fixed values before applying.**

**Expected output**

**Fixed random values (no formulas); the same seed repeats them.**

**Example**

**EngTools → Explorer → Advanced Random Generator**

## **Combine Files**

**Purpose**

**Append records from several compatible files and keep their source information.**

**Input**

**Folder of compatible CSV/XLSX/XLSM files**

**How to use**

**Choose folder and header aliases; review file log and skipped inputs.**

**Expected output**

**Combined table with file and row identifiers.**

**Example**

**EngTools → Explorer → Combine Files**

## **Combine Worksheets**

**Purpose**

**Append rows from worksheets in workbook tab order, with source sheet information.**

**Input**

**Selected worksheets with compatible headers**

**How to use**

**Choose sheets and combine in tab order; check source labels.**

**Expected output**

**Appended records with source identifiers.**

**Example**

**EngTools → Explorer → Combine Worksheets**

## **Split Data**

**Purpose**

**Split one table into separate sheets or files using a chosen key.**

**Input**

**Table; one or more key fields**

**How to use**

**Choose grouping key and sheet/file option; review names.**

**Expected output**

**Separate tables for each key group.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Advanced Compare**

**Purpose**

**Compare two tables by unique key.**

**Input**

**Two tables with unique keys**

**How to use**

**Select both tables and common keys; compare values.**

**Expected output**

**Changed, added and missing records.**

**Example**

**ID  ·  Value / + ID  ·  Value / A  ·  10**

## **Compare with Tolerance**

**Purpose**

**Compare numeric values using an allowed tolerance instead of exact equality.**

**Input**

**Two key/value tables; absolute and relative tolerances**

**How to use**

**Enter nonnegative tolerances; compare numeric values by unique key.**

**Expected output**

**Left/right values, tolerance flag or missing key.**

**Example**

**A  ·  B / + A  ·  B / 1|0 / → 1  ·  3  ·  4  ·  True**

## **Merge by Key**

**Purpose**

**Bring matching columns from a lookup table into the main table by key.**

**Input**

**Primary table + lookup; common key**

**How to use**

**Choose tables and key fields; check duplicate lookup keys.**

**Expected output**

**Left-joined rows and unused lookup records.**

**Example**

**ID  ·  Value / + ID  ·  Lot / A  ·  10**

## **Stack / Unstack**

**Purpose**

**Change a wide table into a long table, or reverse the transformation.**

**Input**

**ID columns, values; variable/value fields for unstack**

**How to use**

**Choose stack or unstack; specify unique keys and fields.**

**Expected output**

**Long or wide result table.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Batch Rename Sheets**

**Purpose**

**Assign display aliases to new working copies.**

**Input**

**Selected EngTools working sheets; display prefix**

**How to use**

**Enter prefix and confirm; preserve numbered tab names.**

**Expected output**

**New copies with History display aliases, not renamed source tabs.**

**Example**

**EngTools → Explorer → Batch Rename Sheets**

## **Worksheet Index**

**Purpose**

**List worksheets for review and navigation.**

**Input**

**Open workbook**

**How to use**

**Open Worksheet Index; review listed sheet names.**

**Expected output**

**Sheet-name list; navigation links require final validation.
More (Shift + click): J25 Table of Contents**

**Example**

**EngTools → Explorer → Worksheet Index**

## **Batch PDF Export**

**Purpose**

**Export selected sheets or print areas to PDF without overwriting existing files.**

**Input**

**Selected sheets or report ranges; destination folder**

**How to use**

**Confirm print areas and export location.**

**Expected output**

**PDF output files; review pagination and names.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **CSV Export**

**Purpose**

**Export a table as UTF-8 CSV.**

**Input**

**Table range; destination folder**

**How to use**

**Select data and export; review formula-like text handling.**

**Expected output**

**CSV file with escaped fields.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Snapshot & Compare**

**Purpose**

**Compare two snapshots by key.**

**Input**

**Original and comparison table; unique keys**

**How to use**

**Select both snapshots and common keys; compare values.**

**Expected output**

**Changed, added and missing records; review formula coverage.**

**Example**

**ID  ·  Value / + ID  ·  Value / A  ·  10**

## **Workbook Cleanup**

**Purpose**

**Reset formatting on a controlled copy.**

**Input**

**Selected rectangle, up to 100,000 cells**

**How to use**

**Create cleanup copy; review retained values and supported formulas.**

**Expected output**

**Numbered copy with reset formatting.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Sheet Manager**

**Purpose**

**Navigate to a visible worksheet.**

**Input**

**Open workbook; visible target sheet name**

**How to use**

**Enter the target name and navigate.**

**Expected output**

**Target visible sheet activated; no rename.
More (Shift + click): J26 Sheet Protection Manager**

**Example**

**EngTools → Explorer → Sheet Manager**

## **Batch File Converter**

**Purpose**

**Convert CSV files to XLSX.**

**Input**

**Folder of CSV files; output folder**

**How to use**

**Choose input and destination; confirm conversion.**

**Expected output**

**XLSX exports from CSV; other formats unsupported.**

**Example**

**EngTools → Explorer → Batch File Converter**

## **Column Mapping**

**Purpose**

**Map headers to consistent names.**

**Input**

**Table; one new header per existing column**

**How to use**

**Enter unique new headers in order, separated by vertical bars.**

**Expected output**

**Copy with mapped column names.**

**Example**

**A  ·  B / ID|Measure / → 1  ·  3**

## **Batch Print Setup**

**Purpose**

**Batch Print Setup**

**Input**

**Selected sheets + print options**

**How to use**

**Preview orientation, margins, scaling and print areas on working sheets.**

**Expected output**

**A numbered copy with print area, orientation, margins and scaling set.**

**Example**

**EngTools → Explorer → Batch Print Setup**

## **Hyperlink Manager**

**Purpose**

**Hyperlink Manager**

**Input**

**Range + link mapping**

**How to use**

**Preview link creation or edits; inspect addresses without opening external targets.**

**Expected output**

**A numbered copy whose first-column cells link to the chosen sheet and cell.**

**Example**

**EngTools → Explorer → Hyperlink Manager**

## **File & Folder Inventory**

**Purpose**

**File & Folder Inventory**

**Input**

**Folder + recursion option**

**How to use**

**List names, extensions, sizes and paths; bound depth and skip reparse points.**

**Expected output**

**A file list with names, extensions, sizes and paths from the chosen folder.**

**Example**

**EngTools → Explorer → File & Folder Inventory**

## **Formula Inconsistency**

**Purpose**

**Find formulas differing from nearby patterns.**

**Input**

**Selected formula block**

**How to use**

**Compare each formula with matching vertical neighbors.**

**Expected output**

**Addresses of differing formula patterns.**

**Example**

**X  ·  Y / 1  ·  —**

## **Hardcoded Cell Detection**

**Purpose**

**Find manually entered values inside a block that should contain formulas.**

**Input**

**Formula region with constants**

**How to use**

**Inspect constants between matching vertical formulas.**

**Expected output**

**Addresses of suspected hardcoded cells.**

**Example**

**X  ·  Y / 1  ·  —**

## **Missing Formula**

**Purpose**

**Find blank cells that interrupt a repeated formula pattern.**

**Input**

**Formula block with blank gaps**

**How to use**

**Check true blanks between matching vertical formulas.**

**Expected output**

**Addresses of suspected missing formulas.**

**Example**

**X  ·  Y / 1  ·  —**

## **Formula Heatmap**

**Purpose**

**Distinguish formula cells from other cells.**

**Input**

**Selected cell range**

**How to use**

**Run formula/type audit and review color legend.**

**Expected output**

**Color-coded formula versus other cells on copy, with audit list.**

**Example**

**X  ·  Y / 1  ·  —**

## **Error Scanner**

**Purpose**

**Find spreadsheet errors and show their exact cell locations.**

**Input**

**Selected cells**

**How to use**

**Scan for Excel error values; inspect addresses and types.**

**Expected output**

**List of detected errors.**

**Example**

**X  ·  Y / 1  ·  —**

## **External Link Scanner**

**Purpose**

**Flag possible external references in formulas.**

**Input**

**Selected formulas**

**How to use**

**Scan formula text for possible external references; do not refresh links.**

**Expected output**

**Suspected external-reference addresses; not a connection inventory.**

**Example**

**EngTools → Explorer → External Link Scanner**

## **Hidden Data Inspector**

**Purpose**

**Find cells in hidden rows or columns.**

**Input**

**Selected cells in hidden rows or columns**

**How to use**

**Inspect hidden-row/column flags without unhiding data.**

**Expected output**

**Hidden-cell addresses within selection.**

**Example**

**X  ·  Y / 1  ·  —**

## **Hardcoded Number in Formula**

**Purpose**

**Find numbers written directly inside formulas that may need review or parameterization.**

**Input**

**Selected formulas**

**How to use**

**Scan numeric literals; review possible hardcoded constants.**

**Expected output**

**Addresses and candidate numeric literals; not automatic corrections.**

**Example**

**X  ·  Y / 1  ·  —**

## **Formula to Value**

**Purpose**

**Freeze calculated results as values on a working copy.**

**Input**

**Calculated formula range**

**How to use**

**Confirm working copy; freeze selected calculated values.**

**Expected output**

**Values instead of selected formulas on copy.**

**Example**

**X  ·  Y / 1  ·  —**

## **Reference Switch**

**Purpose**

**Switch cell references between relative, absolute and mixed forms.**

**Input**

**Simple local A1 formulas within selection**

**How to use**

**Choose absolute, relative, row or column; confirm preview.**

**Expected output**

**Supported references updated on copy; unsupported formulas refused.
More (Shift + click): J10 Formula Token Replace**

**Example**

**X  ·  Y / 1  ·  —**

## **Formula Dependency**

**Purpose**

**Trace supported local formula precedents.**

**Input**

**Selected local formulas**

**How to use**

**Trace supported references; inspect unresolved expressions and cycles.**

**Expected output**

**Local precedent edges and unresolved references; not workbook-wide tracing.**

**Example**

**X  ·  Y / 1  ·  —**

## **Workbook Audit Report**

**Purpose**

**Summarize selected-range audit findings.**

**Input**

**Selected cell block**

**How to use**

**Review formula gaps, constants, errors and external-reference flags.**

**Expected output**

**Audit findings with addresses and evidence.
More (Shift + click): J20 Workbook Statistics**

**Example**

**X  ·  Y / 1  ·  —**

## **Named Range Manager**

**Purpose**

**Named Range Manager**

**Input**

**Workbook + named ranges**

**How to use**

**List scope and references; flag broken names; edit only explicitly selected safe names.**

**Expected output**

**A list of named ranges with scope, reference and broken flag.**

**Example**

**EngTools → Explorer → Named Range Manager**

## **Formula Generator**

**Purpose**

**Formula Generator**

**Input**

**Supported formula template + mapped columns**

**How to use**

**Choose a fixed allowlisted template and preview formulas before writing to copy.**

**Expected output**

**A numbered copy with a formula column added (for example =B2*C2).**

**Example**

**EngTools → Explorer → Formula Generator**

## **Quick Statistics**

**Purpose**

**Get a quick summary of the size, center and spread of a numeric sample.**

**Input**

**Numeric columns**

**How to use**

**Select measurements and run summary.**

**Expected output**

**n, mean, median, sample SD, range and quartiles.**

**Example**

**CTQ / → A  ·  5  ·  3  ·  3  ·  1.5811388300841898  ·  1  ·  5  ·  4  ·  2  ·  4**

## **Data Profiling**

**Purpose**

**Check data types, blanks, errors and unique values before analysis.**

**Input**

**Table with headers**

**How to use**

**Profile each column before analysis.**

**Expected output**

**Counts by type, blanks, errors and distinct valid values.**

**Example**

**A / → A  ·  3  ·  1  ·  1  ·  0  ·  1  ·  2**

## **Descriptive Statistics Report**

**Purpose**

**Summarize distribution and spread per measure.**

**Input**

**Numeric columns**

**How to use**

**Select measures; calculate descriptive statistics and mean CI.**

**Expected output**

**Summary of distribution, spread and 95% mean interval.**

**Example**

**CTQ / → A  ·  5  ·  3  ·  3  ·  1.5811388300841898  ·  1  ·  5  ·  4  ·  2  ·  4**

## **Histogram**

**Purpose**

**Show the distribution of measurements by counting values in intervals.**

**Input**

**One numeric measurement column**

**How to use**

**Run histogram; review intervals and counts.**

**Expected output**

**Frequency table and histogram; counts sum to n.**

**Example**

**CTQ / 1**

## **Boxplot by Group**

**Purpose**

**Compare group medians and IQR.**

**Input**

**Numeric value; optional group column**

**How to use**

**Compare median and IQR by group; review flagged points.**

**Expected output**

**IQR result table; full boxplot not confirmed.**

**Example**

**A / 1**

## **Dot Plot**

**Purpose**

**Display each observation as a dot, stacking repeated values.**

**Input**

**One numeric column**

**How to use**

**Run dot plot; stack identical readings.**

**Expected output**

**Dot plot and stack positions.**

**Example**

**A / → 1  ·  1  ·  2**

## **Scatter Plot**

**Purpose**

**Plot paired X and Y values to see how two variables relate.**

**Input**

**Two numeric columns X and Y**

**How to use**

**Select paired data; review excluded incomplete rows.**

**Expected output**

**Scatter plot and excluded-row list.**

**Example**

**A  ·  B / → 1  ·  3**

## **Correlation Matrix**

**Purpose**

**Measure pairwise linear correlation.**

**Input**

**Two or more numeric columns**

**How to use**

**Compute pairwise Pearson correlations; review complete-pair counts.**

**Expected output**

**Pairwise r and n; not a causality claim.**

**Example**

**A  ·  B / → A  ·  B  ·  5  ·  1**

## **Outlier Detection**

**Purpose**

**Flag unusual observations for investigation without automatically deleting them.**

**Input**

**Numeric value; optional group**

**How to use**

**Review IQR-based flags; investigate before excluding values.**

**Expected output**

**Outlier flags, not automatic deletion.**

**Example**

**A / 1**

## **Normality Test**

**Purpose**

**Check whether a sample is consistent with a normal distribution using a statistical test.**

**Input**

**At least three nonconstant numeric readings**

**How to use**

**Run fitted-normal Anderson–Darling check; interpret p with context.**

**Expected output**

**AD statistic and adjusted p-value.**

**Example**

**CTQ / 1**

## **Probability Plot**

**Purpose**

**Compare ordered observations with theoretical normal quantiles in a probability plot.**

**Input**

**Numeric readings**

**How to use**

**Compare ordered values with normal quantiles.**

**Expected output**

**Normal probability plot.**

**Example**

**CTQ / → -1.2815515655446004  ·  1**

## **Distribution Fitting**

**Purpose**

**Compare normal and lognormal fits.**

**Input**

**At least three nonconstant readings; positive for lognormal**

**How to use**

**Compare normal and lognormal fits; check AD p.**

**Expected output**

**Fitted parameters and fit diagnostics; no Weibull fit.**

**Example**

**CTQ / → Normal  ·  3  ·  1.4142135623730951**

## **Confidence Interval**

**Purpose**

**Estimate uncertainty around a sample mean or proportion.**

**Input**

**Numeric measurements**

**How to use**

**Type mean or proportion, then review the 95% interval.**

**Expected output**

**Mean: 95% t interval. Proportion (0/1 data): 95% Wilson interval.**

**Example**

**CTQ / 1**

## **Run Chart**

**Purpose**

**Plot readings in time order to reveal shifts and trends around the median.**

**Input**

**Numeric readings in time order**

**How to use**

**Confirm row order; plot readings against median.**

**Expected output**

**Run chart, median and tie flags.**

**Example**

**CTQ / → 2  ·  1  ·  3  ·  False**

## **Multi-Vari Chart**

**Purpose**

**Compare variation within parts, between parts and over time.**

**Input**

**Measurement, Part, Time columns**

**How to use**

**Compare means and ranges by part/time combination.**

**Expected output**

**Multi-vari summary and plot; missing combinations shown.**

**Example**

**A  ·  B  ·  C / 1  ·  p  ·  t**

## **Chart Style Manager**

**Purpose**

**Chart Style Manager**

**Input**

**Selected charts + style**

**How to use**

**Apply consistent font, legend and dimensions; preserve series and axes.**

**Expected output**

**Charts on the copy resized and styled consistently.**

**Example**

**EngTools → Explorer → Chart Style Manager**

## **Control Chart Wizard**

**Purpose**

**Choose the appropriate control chart for measurements, defective units or defect counts.**

**Input**

**Ordered measurements or attribute counts; subgroup/exposure as needed**

**How to use**

**Confirm data type, collection order and recommended chart.**

**Expected output**

**Selected control chart, limits and signals.**

**Example**

**Sequence, Measurement / Seed 121**

## **I-MR Chart**

**Purpose**

**Monitor individual readings and their moving ranges in time order.**

**Input**

**Individual measurements in time order**

**How to use**

**Confirm measurement and order columns; run I-MR.**

**Expected output**

**Individuals and moving-range charts with signals.**

**Example**

**Sequence, Measurement / Seed 121**

## **Xbar-R Chart**

**Purpose**

**Monitor the average and range within each subgroup of equal size.**

**Input**

**Equal subgroups of 2–10 measurements**

**How to use**

**Map subgroup and order; review Xbar and R charts.**

**Expected output**

**Subgroup means, ranges and control limits.**

**Example**

**X1  ·  X2  ·  X3  ·  X4  ·  X5**

## **Xbar-S Chart**

**Purpose**

**Monitor changes in subgroup averages and sample standard deviations over time.**

**Input**

**Subgroups with at least two measurements each**

**How to use**

**Map subgroup and order; review Xbar and S charts.**

**Expected output**

**Subgroup means, SD and control limits.**

**Example**

**Sequence  ·  Measurement  ·  Batch / 1  ·  9  ·  1**

## **p/np Chart**

**Purpose**

**Monitor the proportion or count of defective units in inspected samples.**

**Input**

**Defective units, inspected units and order**

**How to use**

**Use p for fraction, np for fixed sample size.**

**Expected output**

**Attribute chart and signals for defective units.**

**Example**

**Sequence  ·  Defectives  ·  Size / 1  ·  0  ·  10**

## **c/u Chart**

**Purpose**

**Monitor defect counts or defect rates while accounting for inspection exposure.**

**Input**

**Defect counts, opportunities/exposure and order**

**How to use**

**Use c for constant exposure; u for defects per unit.**

**Expected output**

**Defect-count or rate chart with control limits.**

**Example**

**Sequence  ·  Defects  ·  Size / 1  ·  1  ·  2**

## **Nelson Rules**

**Purpose**

**Flag control-chart patterns that may indicate a non-random process change.**

**Input**

**Ordered control-chart data and rules 1–8**

**How to use**

**Select Nelson rules; review matched point windows.**

**Expected output**

**Rule-specific signal flags; investigate causes.**

**Example**

**Sequence, Measurement / Seed 121**

## **Phase I / Phase II**

**Purpose**

**Establish control limits from a reviewed baseline, then monitor new data using those limits.**

**Input**

**Baseline observations, exclusions and new data**

**How to use**

**Document exclusions; freeze eligible limits for Phase II.**

**Expected output**

**Baseline limits and monitoring signals.**

**Example**

**Sequence, Measurement / Seed 121**

## **Update Chart**

**Purpose**

**Add new measurements to an existing study and refresh its chart and signals.**

**Input**

**Identified frozen study + eligible new observations**

**How to use**

**Select existing baseline and new data; confirm order.**

**Expected output**

**Updated signals using registered baseline limits.**

**Example**

**EngTools → Explorer → Update Chart**

## **Staged Control Chart**

**Purpose**

**Analyze separately marked process stages with their own control limits.**

**Input**

**Ordered measurements with contiguous stage labels**

**How to use**

**Map stages; check each stage separately.**

**Expected output**

**Stage-specific control limits and signals.**

**Example**

**Sequence  ·  Measurement  ·  Stage / 1  ·  10  ·  A**

## **EWMA**

**Purpose**

**Use a smoothed control chart to detect small persistent process shifts.**

**Input**

**Numeric sequence; mean, SD, lambda and L**

**How to use**

**Enter reference and smoothing/limit parameters.**

**Expected output**

**EWMA values, time-varying limits and signals.**

**Example**

**CTQ / 0|1|1|3 / → 1  ·  1  ·  -3  ·  3**

## **CUSUM**

**Purpose**

**Accumulate deviations from a target to detect persistent process shifts.**

**Input**

**Numeric sequence; mean, SD, k and h**

**How to use**

**Enter standardized reference allowance and threshold.**

**Expected output**

**Positive/negative CUSUM traces and signals.**

**Example**

**CTQ / 0|1|0.5|5 / → 1  ·  0.5  ·  0  ·  5  ·  -5**

## **Process Capability**

**Purpose**

**Assess how measured values fit specification limits, comparing short-term and overall variation.**

**Input**

**Measurements, LSL/USL and subgroup/order fields**

**How to use**

**Enter valid specs; check stability and distribution before interpreting.**

**Expected output**

**Capability indices, histogram and warnings; verdict may be withheld.**

**Example**

**Measurement  ·  LSL  ·  USL  ·  Target / 100.699  ·  96  ·  104  ·  100**

## **Multiple Cpk Analysis**

**Purpose**

**Evaluate several measured characteristics together using each one's own specification limits.**

**Input**

**Multiple numeric CTQ columns; LSL:USL for each**

**How to use**

**Specify each CTQ limit pair in column order.**

**Expected output**

**Separate within/overall estimates per CTQ.**

**Example**

**CTQ / 0:6 / → A  ·  5  ·  3  ·  1.5811388300841898  ·  1  ·  0.8862269254527579**

## **Capability Snapshot**

**Purpose**

**View capability results, the distribution and important warnings in one concise report.**

**Input**

**Measurements with declared specs and study order**

**How to use**

**Run capability and review the snapshot context.**

**Expected output**

**Capability report, histogram, assumptions and warnings.**

**Example**

**Measurement, LSL / USL / Seed 121**

## **One-sided Capability**

**Purpose**

**Evaluate capability when the product has only an upper or lower specification limit.**

**Input**

**Numeric measurements; only LSL or USL**

**How to use**

**Enter one valid specification limit, not an invented second limit.**

**Expected output**

**One-sided indices; no two-sided Cp/Cpk verdict.**

**Example**

**Sequence  ·  Measurement  ·  USL / 1  ·  10  ·  15**

## **Non-normal Capability**

**Purpose**

**Assess performance using a lognormal fit.**

**Input**

**At least 100 positive measurements; valid specs**

**How to use**

**Fit lognormal; stop if the log-scale normality check rejects fit.**

**Expected output**

**Quantile-based ratios and observed PPM; lognormal only.**

**Example**

**A / 3:20 / 4.513009160399771**

## **Observed & Expected PPM**

**Purpose**

**Compare the actual count outside specification with the model's estimated defect rate.**

**Input**

**Numeric measurements and specification limits**

**How to use**

**Run capability; distinguish observed defects from fitted tail estimates.**

**Expected output**

**Observed PPM; expected PPM only when model is valid.**

**Example**

**Measurement, LSL / USL / Seed 121**

## **Multi-group Capability**

**Purpose**

**Calculate capability separately for each lot, machine or selected group.**

**Input**

**Measurements, grouping keys and applicable specs**

**How to use**

**Map groups; verify each group uses applicable limits.**

**Expected output**

**Separate group capability summaries and warnings.**

**Example**

**Sequence  ·  Measurement  ·  LSL  ·  USL  ·  Lot / 1  ·  10  ·  5  ·  15  ·  A**

## **Capability Ranking**

**Purpose**

**Rank comparable capability studies so you can review the weakest ones first.**

**Input**

**Multiple CTQ columns with comparable specification sidedness**

**How to use**

**Enter limits per column; compare like-for-like within indices.**

**Expected output**

**Ascending capability ranking; verify comparability.**

**Example**

**CTQ / 0:6 / → A  ·  5  ·  3  ·  1.5811388300841898  ·  1  ·  0.8862269254527579**

## **Capability Confidence Interval**

**Purpose**

**Show uncertainty around capability estimates rather than relying on a single index.**

**Input**

**Measurements, two-sided specs, confidence level**

**How to use**

**Run capability; check sample size and model assumptions.**

**Expected output**

**Pp/Ppk intervals when supported; small-sample warnings.**

**Example**

**Measurement, LSL / USL / Seed 121**

## **Statistical Validity Check**

**Purpose**

**Check whether a capability conclusion is supported by stable, sufficient and suitable data.**

**Input**

**Measurements, order/subgroup and specification limits**

**How to use**

**Inspect sufficiency, stability, normality and limits.**

**Expected output**

**Validity warnings and withheld verdict when unsuitable.**

**Example**

**Measurement, LSL / USL / Seed 121**

## **Calculation Details**

**Purpose**

**Review reported calculation details.**

**Input**

**Capability study input and settings**

**How to use**

**Run or inspect calculation output; review reported constants and estimates.**

**Expected output**

**Calculation details available in report; verify method notes.**

**Example**

**Measurement, LSL / USL / Seed 121**

## **MSA Study Generator**

**Purpose**

**Create a measurement collection table with every required part, operator and trial.**

**Input**

**Part, operator and trial counts; seed**

**How to use**

**Set study size and seed; generate collection design.**

**Expected output**

**Randomized Part/Operator/Trial/Measurement table.**

**Example**

**Part, Operator, Trial, Measurement / Seed 121**

## **Randomized Measurement Order**

**Purpose**

**Randomize the measurement order to reduce the influence of a fixed sequence.**

**Input**

**Study table and seed**

**How to use**

**Shuffle study rows with a reproducible seed.**

**Expected output**

**Randomized measurement order with source rows.**

**Example**

**CTQ / 42 / 1**

## **Gage R&R ANOVA**

**Purpose**

**Separate repeatability, operator effects and part-to-part variation using a crossed ANOVA study.**

**Input**

**Part, Operator, Trial, Measurement; balanced crossed data**

**How to use**

**Map columns and tolerance if applicable; review ANOVA and GRR.**

**Expected output**

**Variance components, %GRR, ndc and study warnings.**

**Example**

**Part, Operator, Trial, Measurement / Seed 121**

## **Gage R&R Average & Range**

**Purpose**

**Estimate measurement-system variation with the average-and-range method.**

**Input**

**Balanced crossed study; 2–10 operators and repeats**

**How to use**

**Select study table; review range-method constants.**

**Expected output**

**EV, AV and GRR estimates with warnings.**

**Example**

**Part  ·  Operator  ·  Trial  ·  Measurement / → 0.8862269254527579**

## **Attribute Agreement Analysis**

**Purpose**

**Check how consistently inspectors classify samples, including agreement with a reference if available.**

**Input**

**Part, Operator, Trial, Assessed; optional Reference; 1 = good**

**How to use**

**Select repeated binary ratings; add known reference if available.**

**Expected output**

**Agreement counts; reference-based errors when available.**

**Example**

**Part  ·  Operator  ·  Trial  ·  Assessed  ·  Reference / → A  ·  1  ·  1  ·  0  ·  2  ·  2  ·  0  ·  0  ·  1  ·  —**

## **False Accept / False Reject**

**Purpose**

**Separate false acceptance of bad units from false rejection of good units.**

**Input**

**Part, Operator, Trial, Assessed and Reference; 1 = good**

**How to use**

**Select repeated ratings with verified reference.**

**Expected output**

**False-accept/reject counts and rates by operator.**

**Example**

**Part  ·  Operator  ·  Trial  ·  Assessed  ·  Reference / → A  ·  1  ·  1  ·  0  ·  2  ·  2  ·  0  ·  0  ·  1  ·  —**

## **Cohen / Fleiss Kappa**

**Purpose**

**Measure two-rater agreement beyond chance.**

**Input**

**Two rating columns for the same items**

**How to use**

**Select paired ratings; calculate Cohen kappa.**

**Expected output**

**Observed/expected agreement and Cohen kappa; not Fleiss.**

**Example**

**A  ·  B / → 1  ·  0.2  ·  1**

## **Bias Study**

**Purpose**

**Estimate how far repeated measurements differ on average from a known reference.**

**Input**

**Repeated readings of a known reference**

**How to use**

**Enter reference value; compute signed bias.**

**Expected output**

**Bias, sample SD and bias confidence interval.**

**Example**

**CTQ / 3 / → 0  ·  1.5811388300841898  ·  5**

## **Linearity Study**

**Purpose**

**Check whether measurement bias changes across the measuring range.**

**Input**

**Reference and measured values across range**

**How to use**

**Compare measured minus reference versus reference.**

**Expected output**

**Bias-regression slope and intercept.**

**Example**

**A  ·  B / → 1  ·  1**

## **Stability Study**

**Purpose**

**Track a stable reference over time to detect changes in the measurement system.**

**Input**

**Ordered repeated reference measurements**

**How to use**

**Run control chart for reference readings over time.**

**Expected output**

**Stability chart, limits and signals.**

**Example**

**Sequence, Measurement / Seed 121**

## **Type 1 Gage Study**

**Purpose**

**Check a single gage's variation and bias relative to a reference and tolerance.**

**Input**

**Repeated readings, reference and tolerance**

**How to use**

**Enter reference and tolerance; review fixed 20% / 6s convention.**

**Expected output**

**Bias, Cg and Cgk estimates.**

**Example**

**CTQ / 3|10 / → 0  ·  0.21081851067789195**

## **Nested Gage R&R**

**Purpose**

**Analyze a nested measurement study when each operator measures different parts.**

**Input**

**Part, Operator, Trial, Measurement; balanced nested data**

**How to use**

**Check part IDs are unique to each operator; run nested model.**

**Expected output**

**Nested variance and mean-square estimates.**

**Example**

**Part  ·  Operator  ·  Trial  ·  Measurement / → 0.5**

## **Measurement Method Comparison**

**Purpose**

**Compare measurements from two methods on the same uniquely identified parts.**

**Input**

**Unique paired ID, Method A and B measurements**

**How to use**

**Align methods by ID before running; compare paired differences.**

**Expected output**

**Mean bias and agreement limits.**

**Example**

**Part  ·  Lab  ·  Line / → 2  ·  0  ·  2  ·  2**

## **Bland-Altman Plot**

**Purpose**

**Plot the difference between two methods against their average to assess agreement.**

**Input**

**Unique paired ID, Method A and B measurements**

**How to use**

**Run Bland–Altman; review B−A against pair mean.**

**Expected output**

**Bias, agreement limits and plot.**

**Example**

**Part  ·  Lab  ·  Line / → 2  ·  0  ·  2  ·  2**

## **Deming Regression**

**Purpose**

**Fit a line between two measurement methods when both have measurement error.**

**Input**

**Unique paired ID, X/Y measurements; error-variance ratio Y/X**

**How to use**

**Enter positive variance ratio and fit Deming regression.**

**Expected output**

**Slope and intercept for errors-in-variables model.**

**Example**

**Part  ·  Lab  ·  Line / 1 / → 1  ·  2**

## **MSA Diagnosis**

**Purpose**

**Identify which measurement variation is largest and what should be investigated first.**

**Input**

**Balanced crossed MSA study and settings**

**How to use**

**Review GRR components, ndc and study warnings.**

**Expected output**

**MSA variance diagnosis; investigate dominant sources.**

**Example**

**Part, Operator, Trial, Measurement / Seed 121**

## **Statistical Test Wizard**

**Purpose**

**Choose between paired and independent t-tests.**

**Input**

**Two complete numeric columns**

**How to use**

**Choose paired or independent samples; confirm test.**

**Expected output**

**Paired or Welch t-test results.**

**Example**

**Before  ·  After / 1  ·  3**

## **One-Sample t-test**

**Purpose**

**Check whether a sample mean differs from a specified target value.**

**Input**

**One numeric column; hypothesized mean**

**How to use**

**Enter target mean; run two-sided t-test.**

**Expected output**

**Difference, t, df, p and 95% CI.**

**Example**

**CTQ / 3 / → 0  ·  0  ·  4  ·  1**

## **Two-Sample t-test**

**Purpose**

**Compare the means of two independent groups, such as two suppliers.**

**Input**

**Two complete independent numeric columns of equal length**

**How to use**

**Select both groups; run two-sided Welch t-test.**

**Expected output**

**Mean difference, t, df, p and 95% CI.**

**Example**

**A  ·  B / 1  ·  3**

## **Paired t-test**

**Purpose**

**Compare before and after readings from the same matched items.**

**Input**

**Two numeric columns paired by row**

**How to use**

**Align pairs first; run two-sided paired t-test.**

**Expected output**

**B−A difference, t, df, p and 95% CI.**

**Example**

**A  ·  B / → 4  ·  5.656854249492381  ·  4**

## **One-Proportion Test**

**Purpose**

**Compare an observed success or defect proportion with a target proportion.**

**Input**

**Successes and trials; null proportion between 0 and 1**

**How to use**

**Enter reference proportion; run exact binomial test.**

**Expected output**

**Observed proportion, exact p and Wilson 95% CI.**

**Example**

**Success  ·  Trials / 0.5 / → 0  ·  0.0625**

## **Two-Proportion Test**

**Purpose**

**Compare proportions from two independent samples using their actual counts.**

**Input**

**Two rows of successes and total trials**

**How to use**

**Compare independent proportions; check expected counts.**

**Expected output**

**Difference, z, p and Newcombe interval; small-count warning.**

**Example**

**Success  ·  Trials / → 0  ·  0  ·  1**

## **Chi-square**

**Purpose**

**Check whether two categorical variables are associated using a contingency table.**

**Input**

**2×2 contingency table of counts**

**How to use**

**Run Pearson chi-square; review minimum expected count.**

**Expected output**

**Chi-square statistic and p-value.**

**Example**

**A  ·  B / → 0  ·  1**

## **Fisher Exact**

**Purpose**

**Compare two categorical groups using Fisher's exact test, useful for small counts.**

**Input**

**2×2 contingency table of counts**

**How to use**

**Run two-sided probability-ordering Fisher exact test.**

**Expected output**

**Exact p-value and expected-count information.**

**Example**

**A  ·  B / 1  ·  9**

## **Variance Test**

**Purpose**

**Compare two sample variances with an F-test.**

**Input**

**Two independent approximately normal numeric samples**

**How to use**

**Run two-sided F-test; check normality assumptions.**

**Expected output**

**Variance ratio F, df and p; not Levene.**

**Example**

**A  ·  B / → 1  ·  4  ·  4  ·  1**

## **One-way ANOVA**

**Purpose**

**Compare the means of several groups defined by one factor.**

**Input**

**Numeric response and one categorical factor**

**How to use**

**Select columns; check independent groups and assumptions.**

**Expected output**

**ANOVA SS, df, MS, F, p and group sizes.**

**Example**

**A  ·  B / → A  ·  9  ·  1  ·  18**

## **Two-way ANOVA**

**Purpose**

**Assess the effects of two factors and their interaction when the design supports it.**

**Input**

**Numeric response and two crossed factors; balanced repeats**

**How to use**

**Select balanced design; review main effects and interaction.**

**Expected output**

**Two-way ANOVA table with interaction.**

**Example**

**A  ·  B  ·  C / 0  ·  0  ·  0**

## **Non-parametric Tests**

**Purpose**

**Compare samples using ranks.**

**Input**

**Two numeric sample columns**

**How to use**

**Type independent, paired or kruskal to match the study design.**

**Expected output**

**Mann–Whitney (independent), Wilcoxon signed rank (paired) or Kruskal–Wallis; choose in the input box.**

**Example**

**A  ·  B / → 0  ·  0.2452781168067728**

## **Linear Regression**

**Purpose**

**Estimate how a response changes with one numeric predictor.**

**Input**

**Numeric X and Y columns**

**How to use**

**Fit a straight line; inspect residuals and assumptions.**

**Expected output**

**Slope, intercept, r, R² and residual plot.**

**Example**

**A  ·  B / → 2  ·  1  ·  1  ·  5**

## **Multiple Regression**

**Purpose**

**Estimate a response using several numeric predictors while checking model validity.**

**Input**

**Numeric predictors followed by response; sufficient rows**

**How to use**

**Select table; fit QR regression and check rank.**

**Expected output**

**Coefficients and model results; reject rank-deficient input.**

**Example**

**A  ·  B  ·  C / → Intercept  ·  1  ·  3**

## **Sample Size & Power**

**Purpose**

**Estimate how many samples are needed to detect a meaningful difference at a chosen power.**

**Input**

**Effect, SD, alpha, target power and number of groups**

**How to use**

**Enter supported one-mean or equal-group t-study parameters.**

**Expected output**

**Required n per group and achieved power.**

**Example**

**CTQ / 1|2|0.05|0.8|1 / 1**

## **DOE**

**Purpose**

**Generate randomized two-level factorial designs.**

**Input**

**Factor count, replicates and seed**

**How to use**

**Generate randomized two-level full factorial runs.**

**Expected output**

**Design matrix for data collection; response analysis pending.**

**Example**

**CTQ / 3|2|121 / 1**

## **Pareto Chart**

**Purpose**

**Rank defect categories by frequency so you can focus on the largest contributors.**

**Input**

**Defect category and optional count/group fields**

**How to use**

**Select categories; review frequency and cumulative share.**

**Expected output**

**Pareto chart and vital-few categories.**

**Example**

**Category, Count / Seed 121**

## **Drill-down Pareto**

**Purpose**

**Break one defect category into its contributing lots, machines or subcategories.**

**Input**

**Parent category, child category and count; chosen parent**

**How to use**

**Select parent; review child groups including missing labels.**

**Expected output**

**Drill-down frequency ranking.**

**Example**

**A  ·  B  ·  C / a / → B  ·  2**

## **Weighted Pareto**

**Purpose**

**Rank defects by weighted impact rather than count alone.**

**Input**

**Category, count and nonnegative weight**

**How to use**

**Multiply counts by explicit weights; compare impact.**

**Expected output**

**Weighted Pareto and cumulative impact share.**

**Example**

**A  ·  B  ·  C / → a  ·  10  ·  5  ·  —  ·  0.5555555555555556**

## **Fishbone Generator**

**Purpose**

**Organize possible causes into a fishbone diagram and retain their evidence status.**

**Input**

**6M, Cause, Status, Evidence or reason**

**How to use**

**Enter causes and evidence status; review diagram.**

**Expected output**

**Fishbone with suspected/verified/rejected causes; not root-cause proof.**

**Example**

**6M  ·  Cause  ·  Status  ·  Evidence or reason / Machine  ·  Wear  ·  Suspected  ·  Check spindle**

## **Stratification Analysis**

**Purpose**

**Compare defect rates across groups.**

**Input**

**Group, defect count and exposure columns**

**How to use**

**Aggregate counts and exposure by group.**

**Expected output**

**Group rates and denominator information.**

**Example**

**A  ·  B  ·  C / → a  ·  0.1  ·  3  ·  30**

## **Before/After Effectiveness**

**Purpose**

**Compare paired before/after measurements.**

**Input**

**Two numeric columns paired before and after**

**How to use**

**Align pairs; run paired comparison of after minus before.**

**Expected output**

**Mean difference, CI and paired test results.**

**Example**

**A  ·  B / → 4  ·  5.656854249492381**

## **Defect Heatmap**

**Purpose**

**Compare defect rates by defect and group.**

**Input**

**Defect, machine/group, count and exposure columns**

**How to use**

**Aggregate by defect/group; compare rates.**

**Expected output**

**Rate table and bar chart; full matrix display unconfirmed.**

**Example**

**A  ·  B  ·  C  ·  D / a  ·  b  ·  2  ·  0**

## **Trend Analysis**

**Purpose**

**Track quality rates in chronological order.**

**Input**

**ISO period labels, defect count and exposure**

**How to use**

**Aggregate by period; review date order and missing periods.**

**Expected output**

**Chronological rate trend; verify gaps.**

**Example**

**A  ·  B  ·  C / → 2025-01-01  ·  0.2**

## **Quality Dashboard**

**Purpose**

**Summarize quality measurements and chart signals across selected characteristics or groups.**

**Input**

**Measurement table, specs and selected groups**

**How to use**

**Map CTQ and groups; review stability and metrics.**

**Expected output**

**Dashboard with linked metrics and charts on copy.**

**Example**

**Sequence, Measurement / Seed 121**

## **AQL Sampling**

**Purpose**

**Evaluate inspection against an approved sampling plan.**

**Input**

**Approved single-sampling plan and actual inspection counts**

**How to use**

**Enter revision, lot, n, Ac/Re and observed count or use approved lookup; never invent plan.**

**Expected output**

**Sampling outcome or incomplete/required instruction; no shipment authorization.**

**Example**

**PlanRevision  ·  LotSize  ·  SampleSize  ·  Ac  ·  Re  ·  Inspected  ·  Count / → TRAIN v1  ·  Reject**

## **Defect Concentration Analysis**

**Purpose**

**Rank defect frequency by location ID.**

**Input**

**Location ID column; one row per defect occurrence**

**How to use**

**Count occurrences by location ID.**

**Expected output**

**Location frequency ranking; no XY spatial analysis yet.**

**Example**

**A / → X  ·  2**

## **Screening Effectiveness**

**Purpose**

**Compare screening decisions with verified results to identify escapes and false rejects.**

**Input**

**Unique unit ID, screening result and verified result; 1 = good**

**How to use**

**Align verification before running; leave unknown reference blank.**

**Expected output**

**Escapes, false rejects and unverified count.**

**Example**

**A  ·  B  ·  C / → 1  ·  2  ·  1  ·  2  ·  1**

## **Save Preset**

**Purpose**

**Save validated analysis settings so you do not have to configure the same study again.**

**Input**

**Analysis settings and preset name**

**How to use**

**Validate mappings/settings; save locally under a valid name.**

**Expected output**

**Reusable local preset.**

**Example**

**EngTools → Explorer → Save Preset**

## **Run Preset**

**Purpose**

**Apply a saved analysis preset to a new table after checking required columns.**

**Input**

**Saved preset and compatible input table**

**How to use**

**Choose preset; verify required columns before running.**

**Expected output**

**Result of validated preset run.**

**Example**

**EngTools → Explorer → Run Preset**

## **Saved Workflow**

**Purpose**

**Save a supported sequence of analysis steps so it can be repeated later.**

**Input**

**Folder, inspection preset and supported workflow steps**

**How to use**

**Choose allowed sequence and required settings; verify inputs.**

**Expected output**

**Reusable workflow/configuration and run output where supported.**

**Example**

**EngTools → Explorer → Saved Workflow**

## **Batch Processing**

**Purpose**

**Apply a validated workflow to multiple inputs and track each result separately.**

**Input**

**Input folder and validated workflow**

**How to use**

**Confirm input selection and destinations; review each file log.**

**Expected output**

**Batch results with skipped/failed inputs identified.**

**Example**

**EngTools → Explorer → Batch Processing**

## **Favorite Tools**

**Purpose**

**Pin frequently used tools so they are easier to find.**

**Input**

**Tool ID in Explorer**

**How to use**

**Pin or unpin a tool; open Favorites filter.**

**Expected output**

**Saved favorite tool list.**

**Example**

**EngTools → Explorer → Favorite Tools**

## **Recent Tools**

**Purpose**

**Reopen tools from your recent successful actions.**

**Input**

**Recently successful tool actions**

**How to use**

**Open Recent Tools and select a recorded tool.**

**Expected output**

**Recent tool list without raw workbook values.**

**Example**

**EngTools → Explorer → Recent Tools**

## **Search Tool**

**Purpose**

**Find a tool by name, acronym or task, even if you do not remember its full name.**

**Input**

**Tool name, ID, acronym or keyword**

**How to use**

**Type in search; filter and select the desired tool.**

**Expected output**

**Matching tool list; selection alone does not run it.**

**Example**

**EngTools → Explorer → Search Tool**

## **Custom Keyboard Shortcuts**

**Purpose**

**Assign shortcuts inside the launcher and check for duplicate bindings.**

**Input**

**Unused letter and tool ID**

**How to use**

**Bind letter; enter slash plus letter in Explorer search.**

**Expected output**

**Launcher shortcut, not a global keyboard hook.**

**Example**

**EngTools → Explorer → Custom Keyboard Shortcuts**

## **Preview Before Apply**

**Purpose**

**Review selected data before applying a tool.**

**Input**

**Selected table or range**

**How to use**

**Open preview and inspect range, dimensions and copy policy.**

**Expected output**

**Selection summary; no data edits.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Safe Output**

**Purpose**

**Review source and copy policy.**

**Input**

**Selected table or range**

**How to use**

**Review source address and working-copy policy before run.**

**Expected output**

**Safe-output summary; original unchanged.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Undo Last Operation**

**Purpose**

**Safely remove an eligible disposable copy.**

**Input**

**Last eligible disposable B13 copy in unsaved workbook**

**How to use**

**Confirm exact unchanged copy; refuse if edited or dependencies uncertain.**

**Expected output**

**Removal only after safety checks; never general Excel Undo.**

**Example**

**EngTools → Explorer → Undo Last Operation**

## **Live Report**

**Purpose**

**Keep a report linked to its working data so supported metrics respond to edits.**

**Input**

**Supported analysis and working data range**

**How to use**

**Choose linked output; review formula and chart dependencies.**

**Expected output**

**Live report on copy; refresh/re-run if structure changes.**

**Example**

**Sequence, Measurement / Seed 121**

## **Standalone Report**

**Purpose**

**Export a standalone report snapshot.**

**Input**

**Registered EngTools output and destination folder**

**How to use**

**Export calculated values and chart pictures; inspect reopened file.**

**Expected output**

**Independent XLSX snapshot, not editable live report.**

**Example**

**EngTools → Explorer → Standalone Report**

## **Export Report PDF**

**Purpose**

**Export selected report pages to a PDF with a unique filename.**

**Input**

**Report pages or selected range; destination folder**

**How to use**

**Confirm print area and PDF destination; review exported layout.**

**Expected output**

**PDF report; verify file name and pagination.**

**Example**

**ID  ·  Day  ·  Night / A  ·  2  ·  5**

## **Settings Import/Export**

**Purpose**

**Export settings for backup or import a compatible settings file after validation.**

**Input**

**Compatible local settings file or export location**

**How to use**

**Validate import before replacing preferences; export backup.**

**Expected output**

**Imported settings or UTF-8 backup file.**

**Example**

**EngTools → Explorer → Settings Import/Export**

## **Diagnostic Log**

**Purpose**

**Review diagnostic records to understand a failed build or tool run without exposing raw measurements.**

**Input**

**Local diagnostic history**

**How to use**

**Open log and inspect relevant build/run entries.**

**Expected output**

**Diagnostic information; not raw measurement data.**

**Example**

**EngTools → Explorer → Diagnostic Log**

## **Help & Example Data**

**Purpose**

**Read a short guide, inspect an example and load synthetic data to practice.**

**Input**

**Tool selected in Help Center**

**How to use**

**Read guide and preview; load synthetic data only when available.**

**Expected output**

**Help and teaching example; manual steps for unavailable loaders.
More (Shift + click): J28 Multilingual Glossary
Wheel unavailable? Use scrollbars and arrow keys.**

**Example**

**EngTools → Explorer → Help & Example Data**

## **English / Vietnamese / Chinese**

**Purpose**

**Choose interface language preferences.**

**Input**

**Language preference**

**How to use**

**In Help choose VN or ZH; English stays visible. Ribbon uses its own settings.**

**Expected output**

**Localized interface; workbook data unchanged.**

**Example**

**EngTools → Explorer → English / Vietnamese / Chinese**

## **Refresh Analysis**

**Purpose**

**Rerun a registered analysis after confirming its source and settings are still compatible.**

**Input**

**Registered dashboard, capability, gage or Pareto output**

**How to use**

**Select registered data; confirm current configuration and rerun.**

**Expected output**

**Refreshed analysis on working copy.**

**Example**

**EngTools → Explorer → Refresh Analysis**

## **Analysis History**

**Purpose**

**List registered analysis outputs.**

**Input**

**Workbook with registered EngTools outputs**

**How to use**

**Open History and review recorded output names and modes.**

**Expected output**

**Registered output list; missing-output handling requires final validation.**

**Example**

**EngTools → Explorer → Analysis History**

