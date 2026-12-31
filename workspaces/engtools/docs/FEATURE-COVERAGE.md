# Feature coverage audit against design references

Date: 2026-12-15. Purpose: make sure EngTools v1.0 does not silently miss a feature that the design references offer and that matters for the owner's work (automotive and electronic-component quality engineering). Each reference feature is classified once:

- **v1.0** — in scope; the brief section that requires it is named.
- **Added** — was missing from earlier revisions and is now required in v1.0 by this audit.
- **Backlog** — deliberately deferred; listed in the brief "Outside v1.0".
- **N/A** — general Excel productivity or unrelated to EngTools' purpose; deliberately not built.

Codex: treat every **v1.0** and **Added** row as a requirement with a row in the requirement-to-test matrix. Do not build Backlog or N/A rows. Use the references for feature concepts only; write original code, forms and text.

Sources reviewed: qimacros.com (home, SPC software, key tools, Lean Six Sigma tools, Gage R&R template pages), extendoffice.com Kutools for Excel full feature list (v37), nominalqc.com/templates (20 free templates, 8 Access databases), NIST e-Handbook 6.1.6 (process capability) and 6.3.2.1 (Shewhart charts).

## 1. QI Macros

| Reference feature | Status | Where in brief / note |
|---|---|---|
| Variable control charts: Individuals (I-MR), Xbar-R, Xbar-S | v1.0 | M3 |
| Attribute charts p, np, c, u | v1.0 | M3 |
| Control Chart Wizard: recommends the right chart from the data | **Added** | M3, D-SPC-08 (rule-based, user confirms; data type is declared, never guessed) |
| Unstable points and trends highlighted on the chart | **Added** | M3: signal points marked and labeled with the rule number |
| Add data, recalculate, update existing chart | **Added** | M3: "Update chart" appends new data and evaluates against frozen limits (Phase II) |
| Split (staged) control limits, step-change recognition | **Added** | M3, D-SPC-09 (stages from a user-chosen stage column) |
| Specialized charts: Levey-Jennings, CUSUM, EWMA, g, t, short-run, moving average | Backlog | Not needed for v1.0 manufacturing SPC |
| Control chart dashboards | **Added** | M6 dashboard defined (D-DASH-01) |
| Histogram with Cp, Cpk, Pp, Ppk, spec limits drawn, fitted bell curve | **Added** (spec lines and normal curve) | M3 capability output |
| Weibull histogram, non-normal capability | Backlog | D-CAP-04 withholds estimates for non-normal data |
| Pareto: cumulative % line, no gaps, "Other" bar after N bars, highlight vital few, from raw or summarized data, several Paretos at once | **Added** (details) | M4, D-PS-03 |
| Automated fishbone drawn from a cause table | **Added** (detail) | M4: fishbone drawn with shapes from a 6M table |
| Gage R&R ANOVA method | v1.0 | M4 |
| Gage R&R Average and Range method, other study types (up to 9 in QI Macros) | Backlog | D-MSA-02 ANOVA only |
| Attribute agreement, bias, linearity, stability, Type 1 study | Backlog | already listed |
| Gage R&R result interpretation (green / yellow / red) | v1.0 | D-MSA-05 thresholds, color plus explicit text |
| Statistical Wizard, hypothesis tests (t, F, ANOVA, regression, normality) | Backlog (normality test is v1.0 inside Capability) | |
| Scatter plot and correlation | Backlog | |
| DOE, QFD, VOC, SIPOC, Value Stream Map, Gantt (stand-alone) | Backlog | Gantt is included only as the APQP timing sheet (M5) |
| FMEA and PPAP forms with a common data tab | v1.0 + **Added** convention | M5 template conventions (common data sheet) |
| Improvement Project Wizard, PivotTable wizard, word count | Backlog | |
| Stack / unstack data columns | **Added** | M2 Stack/Unstack (wide ↔ long) |
| Templates: input cells shaded, calculation cells protected, instructions tab | **Added** convention | M5 template conventions |

## 2. NominalQC templates

| Reference template | Status | Where / note |
|---|---|---|
| CAPA log and dashboard | v1.0 | M4 CAPA register with dashboard (template conventions) |
| NCR log, disposition, aging, cost, dashboard, one-page NCR form | v1.0 | M5 NCR template: register + form + dashboard |
| Gauge calibration log, next-due, OVERDUE / DUE SOON | v1.0 | M5 calibration template |
| 8D report D0–D8 plus 8D register | v1.0 + **Added** register | M4 |
| 5-Why with evidence column, 3-legged 5-Why (occurrence, non-detection, systemic) | **Added** (3-legged) | M4 |
| 6M fishbone worksheet and action log | v1.0 | M4 |
| Cp/Cpk calculator with %OOS, spec-aware histogram, run chart with spec lines | v1.0 + **Added** (%OOS observed, spec lines) | M3 |
| Customer complaint log, response-time promise, overdue flags, CAPA/8D cross-reference | v1.0 + **Added** detail | M5 complaint template |
| Receiving inspection log with accept/reject/conditional and per-lot checklist | v1.0 | M5 |
| Supplier scorecard with weighted A/B/C rating and approved supplier list | v1.0 + **Added** ASL sheet | M5 |
| Internal audit: schedule, clause checklist, findings tracker | v1.0 | M5 audit template (checklist questions written originally; no licensed question catalogs) |
| PFMEA worksheet | v1.0 | M5, D-TPL-01 (AP entered by user) |
| Quality alert with acknowledgment matrix and defect / OK photo boxes | **Added** | M5 template 14 |
| Document register and revision log | v1.0 | M5 revision register |
| SPC control chart pack | v1.0 | M3 |
| First article inspection (characteristic accountability, PASS/FAIL per characteristic) | v1.0 | M5 FAI |
| Work instruction (steps, key points, photo, tools, quality checkpoints) | **Added** (Excel version) | M5 template 15 |
| Inspection log with PASS/FAIL against limits | **Added** | M5 template 16: Inspection Check Sheet |
| SOP (Word), turtle diagram (Word) | Backlog | Word output is outside an Excel add-in |
| ISO 9001 gap analysis, risk and opportunity register, skills matrix, change log | Backlog | |
| Access databases | N/A | EngTools writes standalone .xlsx |

## 3. Kutools for Excel (300+ features)

Kutools is a general Excel productivity suite. Only data-handling features that serve engineering and quality data preparation are relevant.

| Reference feature | Status | Where / note |
|---|---|---|
| Combine worksheets / workbooks | v1.0 | M2 Combine |
| Compare worksheets, compare cells, select same / different | v1.0 | M2 Compare by key |
| Split data (by key into sheets) | v1.0 | M2 Split by key |
| Split workbook into separate files | **Added** | M2 Split: output as sheets or as separate files |
| Table Merge (lookup-merge two tables by key) | **Added** | M2 Merge by key |
| Transpose table dimensions (cross table ↔ list) | **Added** | M2 Stack/Unstack |
| Unmerge cells and fill value; fill blank cells | v1.0 | M2 Unmerge and fill |
| Find duplicates | v1.0 (inside Clean Data and Compare) | M1, M2 |
| Remove spaces, remove leading zeros, convert text ↔ number, convert to date | v1.0 (Clean Data rules, opposite intent for leading zeros: preserve and warn) | M1 rules 1, 2, 7 |
| Unit conversion | v1.0 | M5 |
| Format converter (batch to PDF / CSV / XLSX) | v1.0 PDF + **Added** CSV | M2 batch export (CSV UTF-8 with formula-text safety, rule 7) |
| Export range to file, filename list of a folder | v1.0 (inside Saved Workflows folder intake) | M6 |
| Find and break broken links | N/A | EngTools outputs never contain external links (M1 item 5) |
| Navigation pane, view tools, design view, date picker, drop-down tools, chart gallery, text and format tools, formula helpers, lookup helpers, comments, printing tools, security and encryption, mailings, AI features, filters, pivot special grouping | N/A | General productivity; outside EngTools' purpose |

## 4. NIST e-Handbook

| Reference content | Status | Where / note |
|---|---|---|
| Cp, Cpk, Cpu, Cpl definitions and estimators | v1.0 | M3, D-CAP-01, D-CAP-05 |
| Cpm (with target) | **Added** | M3, D-CAP-07 |
| Confidence limits for Pp (chi-square) and Ppk (normal approximation, n ≥ 25) | **Added** | M3, D-CAP-06 |
| Sample size guidance (about 50 values minimum, 100 preferred) | v1.0 (stricter) | D-SPC-04 requires 100 individual readings / 25 subgroups |
| Worked example USL 20, LSL 8, mean 16, s 2 → Cp 1.0, Cpk 0.6667, Cpu 0.6667, Cpl 1.3333 | **Added** as a closed-form fixture | brief oracles, M3 evidence |
| Non-normal remedies: Box-Cox, nonparametric Cnp / Cnpk / Cnpm | Backlog | |
| Shewhart chart limits and run rules | v1.0 | M3, D-SPC-01, D-SPC-02 |
