"""Rebuild the owner workbook and traceability CSV after the portable suite."""
import csv,re
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from templates import save,heading,data
rows=[]
def add(case,feature,entry,fixture,expected,cloud):
    rows.append([case,feature,entry,fixture,expected,cloud,'tests/evidence.txt','PENDING','',''])
audit=[line.split('|')[1].strip() for line in Path('docs/FEATURE-COVERAGE.md').read_text().splitlines() if line.startswith('| ') and ('v1.0' in line.split('|')[2] or 'Added' in line.split('|')[2]) and 'Backlog' not in line.split('|')[2]]
tests='''SPC Wizard;stable.xlsx;Use Sequence and Batch. Verify Xbar-R, override S, remove Batch for I-MR
SPC Wizard;attributes.xlsx;Count and Size give p or u. Fixed Size gives np or c
SPC Wizard;stable.xlsx;Declare type, confirm explained recommendation and reject incompatible override
SPC Wizard;shift.xlsx;Inspect rule labels at the positive shift
Update Chart;shift.xlsx;Freeze first 100 then append 12. Center stays fixed and history grows
SPC Wizard;stable.xlsx;Stage resets history. Second stage preliminary. Block freeze
Dashboard;stable.xlsx;One KPI row per group. Stable, signals or insufficient shown with color
Capability;stable.xlsx;Limits 8 and 20. Compare answers.json stable, normal curve and lines
Pareto;pareto.xlsx;Nine named bars and Other = 6. Verify 80 percent crossing
Redraw Fishbone;T18.xlsx;Fill a cause and evidence. Redraw selected Causes after edits
MSA ANOVA;gage.xlsx and cross.xlsx;Compare full MS, pooled decision and components to answers.json
MSA ANOVA;gage.xlsx;ndc 110, text and color. Zero variation must not divide
Templates;T11 and T12;Edit Common Data and verify linked headings in print preview
Stack and Unstack;wide.xlsx;ID remains text and reconstructed values match
Templates;T01 to T20;Check unlocked teal inputs and locked formulas
CAPA;T20;Register creates ID. Overdue text and dashboard update
Templates;T03;Age, disposition, cost and one-page NCR form
Templates;T05;Set last date and interval. Next due and warning update
8D;T19;D0 through D8, separate occurrence and detection. Register flags
5 Why;T17;Three legs of five questions. Check evidence warnings
Fishbone;T18;Six categories and action log. Unverified cause cannot be drawn as verified
Capability;stable.xlsx;Observed OOS equals count outside limits divided by n. Run chart has specs
Templates;T04;Opened plus target hours gives deadline. Missing response becomes overdue
Templates;T01;Verify all three dispositions and checklist
Templates;T06;Enter 100,80,50. Score 84 and B. Check approved list
Templates;T08;Schedule, original questions and closure evidence
Templates;T12;Check rating limits and manual AP. No automatic AP
Templates;T14;Insert two images and record acknowledgment
Templates;T09;Log two revisions. First remains intact
SPC Wizard;stable.xlsx;Switch from individuals to constant subgroups, compare limits
Templates;T02;Nominal 10 plus/minus 1. 11 passes, 12 fails
Templates;T15;Check step images, gauges and revision log
Templates;T16;Prefill from T13. Enter one failing reading out of ten
Combine Folder;weekly0.csv and weekly1.csv;240 rows with reordered headers. Log missing and extra columns
Compare;bomA.xlsx and bomB.xlsx;Use Child. B changed, A deleted, C added
Split;wide.xlsx;One sheet per ID. Preserve 001 and 002
Split;wide.xlsx;files=yes. Repeat and check suffixed names and intact originals
Merge by Key;bomA.xlsx and bomB.xlsx;Use Child. A unmatched, C unused. Duplicate B blocks
Stack and Unstack;wide.xlsx;Duplicate ID and Variable pair blocks unstack
Unmerge and Fill;wide.xlsx;Merge two cells vertically on test copy. Verify source row in fill log
Clean Data;typed.xlsx;Use Part ID. Both duplicate rows appear and stay included
Clean Data;traps.xlsx;Check decimal and trim rules. Keep text identifiers
Unit Conversion;n5.xlsx;25.4 mm converts to 1 inch. Reject kg to inch
Export PDF and CSV;traps.xlsx;CSV BOM, escaped quotes, risk prompt and no overwrite. Verify PDF
Saved Workflows;weekly0.csv and weekly1.csv;Check intake log and PDF. Repeat with earlier output present
Capability;stable.xlsx;Compare within and overall indices with independent values
Capability;stable.xlsx;Target 16. Confirm Cpm uses overall variance plus squared offset
Capability;stable.xlsx;Verify both Pp and all three Ppk bounds in answers.json
SPC Wizard;n5.xlsx;Preliminary limits. No freeze or capability verdict
Capability;nist.xlsx;Compare overall Pp and Ppk. Within=2 case is separate engine test
SPC Wizard;shift.xlsx;Enable 12345678. Review signal numbers against planted run'''.splitlines()
assert len(audit)==len(tests)
for i,(feature,line) in enumerate(zip(audit,tests),1):
    entry,fixture,expected=line.split(';')
    cloud='PASS structure' if fixture.startswith('T') and fixture[1].isdigit() else 'PASS related engine cases'
    if i==44:cloud='PASS CSV logic only'
    if i in [4,7,8,9,10,12,36,45]:cloud='PASS data logic only'
    add(f'F{i:02}',feature,entry,fixture,expected,cloud)
for line in '''M0;Build and reopen;Build-EngTools.cmd;source tree;XLAM and log, owned Excel exits, no overwritten build;PASS synthetic OPC
M1;Inspection;New Run;n5.xlsx;Mean 10, sample SD sqrt 2.5, bins 1 1 1 2;PASS engine
M1a;Restart;Run Preset;reordered.xlsx;Same answers and IDs after restart;PASS data logic
M1b;Performance;Inspection;n50000.csv;One warm-up, three fresh runs, median at most 30 seconds;PASS engine counts only
M1c;Data integrity;Inspection;typed.xlsx;Exclude errors, Boolean and dates. Include zero. Check hidden rows;PASS parser only
M2;Files;Combine Folder;collision.csv;Reject ambiguous normalized headers, unreadable input and macro sheets;PASS engine
M3;Stability;SPC Wizard;shift.xlsx;Repeat Phase II twice against frozen training history;PASS engine
M4;Study;MSA Design;seed 12345;90 rows, reproducible randomization. Remove one row, reject ANOVA;PASS engine
M5;BOM;BOM Compare;bomA and bomB;Separate Added, Deleted and Changed sheets;PASS engine
M5a;Linear stack;Tolerance Stack;stack.xlsx;Nominal 7, worst case 0.3, RSS sqrt 0.05;PASS engine
M5b;Manufacturing;Yield and OEE;oee.xlsx;75 percent then performance error above 100 percent;PASS engine
M5c;Trial;Spec Check;n5.xlsx;LSL 9. Reject 8 only;PASS engine
M6;Weekly;Saved Workflows;weekly0 and weekly1;Four isolated groups. Reordered file, invalid preset, cancel and rerun;PASS engine only
M6a;Lifecycle;Excel Add-ins;built file;Install, restart, upgrade, roll back, remove. Preserve presets;PENDING Windows
M6b;Locale;Build smoke;Excel;Exercise both decimal marks, restore settings on error;PASS parser only'''.splitlines():add(*line.split(';'))
headers=['ID','Requirement','Entry','Fixture','Expected','Cloud actual','Cloud evidence','Excel status','Excel actual','Excel evidence']
with open('docs/MATRIX.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows([headers]+rows)
w=Workbook();s=w.active;s.title='Validation';s.freeze_panes='C2';s.append(headers)
for r in rows:s.append(r)
for c in s[1]:heading(c)
for row in list(s.rows)[1:]:
    s.row_dimensions[row[0].row].height=70
    for c in row:
        c.alignment=Alignment(wrap_text=True,vertical='top')
        if c.column>=8:data(c)
for key,n in zip('ABCDEFGHIJ',[10,40,22,25,52,24,24,18,38,35]):s.column_dimensions[key].width=n
s.auto_filter.ref=s.dimensions;dv=DataValidation(type='list',formula1='"PENDING,PASS,FAIL,BLOCKED"');s.add_data_validation(dv);dv.add('H2:H'+str(s.max_row))
info=w.create_sheet('Host')
for name in ['Owner','Date','Excel version and build','Windows','CPU','RAM','XLAM SHA256','Warmup seconds','Run 1 seconds','Run 2 seconds','Run 3 seconds','Median seconds','Peak memory','Locale settings','Failure notes']:info.append([name])
info['B12']='=IF(COUNT(B9:B11)=3,MEDIAN(B9:B11),"")';info.column_dimensions['A'].width=35;info.column_dimensions['B'].width=85
save(w,'tests/Excel-validation.xlsx')
