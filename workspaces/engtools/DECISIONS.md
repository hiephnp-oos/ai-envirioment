# EngTools decision register (final)

Inherited r3 product defaults, with cloud edits for precision and intake safety. Use SPEC.md for acceptance clarifications. Record deviations explicitly.

Rules for Codex:
- Treat each `Decision` as a requirement. Do not change `Decision` or `Status`.
- If a decision proves infeasible or contradictory, add a dated note under `Codex notes`, apply the most conservative behavior that keeps every safety rule, list it as a deviation in `docs/STATUS.md` and the release notes, and continue.
- Every configurable default below appears in the Settings form (M6) and is printed in Run Info of any output that used it.
- Customer-specific requirements entered by the user in a preset override these defaults and are printed.

M0 and M1 need no decisions from this file.

---

## M2 — Data and Files utilities

### D-UTL-01 Combine: header matching and schema drift
- Decision: user chooses per run between (a) normalized header match per rule 1 and (b) an explicit mapping preset. Default (a). Columns missing from some files are left blank and listed per file in the log. Extra columns are kept and listed.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-UTL-02 Compare by key: duplicate keys
- Decision: composite keys allowed (up to 5 columns). If the key is still not unique in either sheet, block and list the duplicates with source rows. No first-occurrence matching.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-UTL-03 Batch PDF and CSV export
- Decision: user-selected sheets, exported to PDF or to CSV. CSV is UTF-8 with a BOM (an intended exception to the BOM-free rule for JSON and logs) so Excel opens Vietnamese and Chinese text correctly, and risky formula-like text is flagged per brief rule 7 before export. File name `<workbook>_<sheet>.pdf` or `.csv` with characters invalid in Windows file names replaced by `_`. On collision add `_1`, `_2`, … and log. Never overwrite.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-UTL-04 Unmerge and fill
- Decision: works on a copy only, fills down within the selected range, logs every filled cell (sheet, address, value source).
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-UTL-05 Merge two tables by key (added by coverage audit)
- Decision: left join of a primary table with a lookup table on up to 5 key columns, written to a new workbook. The key must be unique in the lookup table, otherwise block and list duplicates. Primary rows without a match are kept, flagged and counted; lookup rows never matched are listed. Column name clashes get a suffix and are logged.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-UTL-06 Stack, unstack and split to files (added by coverage audit)
- Decision: Stack converts selected value columns to Variable and Value columns, keeping the chosen ID columns. Unstack requires each ID and Variable pair to be unique, otherwise block and list duplicates. Stack followed by unstack must reproduce the original table. Split by key can write one sheet per key value or one .xlsx file per key value into a user-chosen folder, named `<key value>.xlsx` with invalid characters replaced and collisions suffixed; never overwrite.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## M3 — SPC Wizard

### D-SPC-01 Out-of-control rule set
- Decision: Nelson rules 1–8 available. Default on: rule 1 (a point beyond 3 sigma) and rule 2 (9 consecutive points on one side of the center line). Rule set and parameters are stored in the preset and printed on the chart sheet.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-02 Sigma estimators for control limits
- Decision: I-MR uses MR-bar / d2 with d2 = 2/sqrt(pi) (moving range of 2). Xbar-R uses R-bar / d2(n). Xbar-S uses S-bar / c4(n). Constants come from a table in source with a cited reference and are verified numerically to 4 decimals (see brief, oracles).
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-03 Subgroup size limits
- Decision: Xbar-R for constant n from 2 to 10. Xbar-S for n ≥ 2, recommended above 10; unequal subgroup sizes allowed only on Xbar-S, with per-subgroup limits. Unequal sizes block Xbar-R with an actionable message suggesting Xbar-S.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-04 Phase I minimum data
- Decision: at least 25 subgroups, or 100 individual readings for I-MR, before limits may be frozen. Below that, limits are shown marked "Preliminary" and freezing is refused.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-05 Removing points in Phase I
- Decision: a point may be excluded only when the user enters an assignable cause for it. Excluded points stay plotted and marked; the cause is logged in Run Info; limits are recalculated once per user action, never in an automatic loop.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-06 Time order source
- Decision: user chooses explicitly per run: Timestamp column, production sequence column, or confirmed row order. Timestamp ties block until a tie-breaker column is chosen. Data from several files is never merged into one sequence without an explicit order column.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-07 Attribute charts with varying sample size
- Decision: p and u charts use per-point limits when sample size or area varies. np and c charts require constant sample size or area and block otherwise. Negative lower limits are set to zero and labeled.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-08 Control Chart Wizard decision table (added by coverage audit)
- Decision: the user declares the data type: measurement, count of defective units, or count of defects. Measurement with subgroup size 1 → I-MR; constant size 2–10 → Xbar-R; size above 10 or unequal sizes → Xbar-S. Defective units with constant sample size → np; varying → p. Defects with constant area of opportunity → c; varying → u. The wizard shows the recommendation and the reason, and the user confirms or picks another allowed chart. The wizard never infers the data type.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-SPC-09 Staged control limits (added by coverage audit)
- Decision: the user may choose a stage column. Limits are calculated independently for each stage, each stage must meet D-SPC-04 or is marked Preliminary, and stage boundaries are drawn on the chart. No automatic step-change detection in v1.0.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## M3 — Capability

### D-CAP-01 Sigma definitions
- Decision: Cp and Cpk use within-subgroup sigma from the D-SPC-02 estimator of the selected chart. Pp and Ppk use the overall sample standard deviation (n − 1). Both are shown and labeled.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-CAP-02 Preconditions before a capability verdict
- Decision: a verdict ("Meets threshold" / "Below threshold") is shown only when (1) no active rule violation under D-SPC-01, (2) D-SPC-04 minimums are met, and (3) Anderson-Darling normality is not rejected at alpha 0.05. Otherwise the indices are shown with "Verdict withheld" and the unmet condition.
- Implementation: adjusted A*² statistic and the piecewise p-value approximation of D'Agostino and Stephens (1986), as used by `statsmodels.stats.diagnostic.normal_ad`; must match that oracle within 1e-6 on all fixtures.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-CAP-03 Acceptance thresholds
- Decision: configurable per preset. Defaults: Cpk ≥ 1.33 for ongoing production, Ppk ≥ 1.67 for preliminary studies. The study type is chosen per run.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-CAP-04 Estimated PPM
- Decision: estimated PPM from the normal model with within sigma (alongside Cpk) and overall sigma (alongside Ppk), per side and total. Observed PPM from counts. If normality is rejected, show observed PPM only and withhold the estimate. No non-normal transformations in v1.0.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-CAP-05 One-sided specifications and target
- Decision: with one spec limit, report only the matching one-sided indices (Cpu or Cpl, Ppu or Ppl) and leave Cp and Pp blank with the reason. Target is optional and display-only.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-CAP-06 Confidence limits for capability indices (added by coverage audit)
- Decision: show two-sided 95 % confidence limits for Pp and Ppk and the one-sided 95 % lower bound for Ppk, using the NIST e-Handbook 6.1.6 formulas (chi-square limits for Pp; normal approximation for Ppk) with overall s and n. Shown only when n ≥ 25, otherwise "Not shown (n < 25)". Confidence level configurable. Confidence limits for Cp and Cpk (within sigma) are not shown in v1.0. Oracle: the same NIST formulas evaluated with scipy chi2 and norm.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-CAP-07 Cpm (added by coverage audit)
- Decision: when a target T and both spec limits are given, show Cpm = (USL − LSL) / (6 × sqrt(s² + (mean − T)²)) using overall s, per NIST e-Handbook 6.1.6. Not shown for one-sided specifications.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## M4 — MSA

### D-MSA-01 Study design
- Decision: crossed study, default 10 parts × 3 appraisers × 3 trials, with a randomized run order generated by the tool (seed stored with the study). Minimum allowed 5 parts × 2 appraisers × 2 trials; below the default a warning is shown and printed.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-MSA-02 Analysis method
- Decision: ANOVA method only in v1.0.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-MSA-03 Part × appraiser interaction
- Decision: remove the interaction term when its p-value exceeds alpha. Default alpha = 0.05 (current Minitab default); the user may set 0.25 or another value per study. The alpha used and whether the term was removed are printed.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-MSA-04 Basis for %GRR
- Decision: % of study variation always; % of tolerance additionally when a tolerance is entered. Study variation multiplier 6 sigma.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-MSA-05 Acceptance criteria
- Decision: %GRR under 10 % acceptable, 10 % to 30 % conditionally acceptable, over 30 % unacceptable. ndc = floor(1.41 × PV / GRR); ndc ≥ 5 required for acceptable. Configurable per preset.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-MSA-06 Negative variance components
- Decision: set to zero and state which component was set and why.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## M4 — Problem solving

### D-PS-01 8D format
- Decision: generic D0–D8 with containment, root cause for occurrence and for non-detection, permanent corrective action, verification of effectiveness and prevention of recurrence. Original wording; no customer-specific form.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-PS-02 Cause status vocabulary
- Decision: Suspected, Verified (evidence reference required), Rejected (reason required). Shared by Fishbone, 5 Why and 8D.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-PS-03 Pareto chart rules (added by coverage audit)
- Decision: input either raw category records (counted by the tool) or category and count pairs. Sort by count descending, ties in first-seen order. Show at most 10 bars by default (configurable), remaining categories summed into a last "Other" bar that is never re-sorted. Cumulative percentage line on a secondary axis from 0 to 100 %, 80 % reference line, bars up to and including the one that crosses 80 % labeled "Vital few" in text and color. Gap width 0. Optional one Pareto per group value.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## M5 — Engineering and Manufacturing

### D-ENG-01 Tolerance analysis methods
- Decision: worst case and RSS for linear one-dimensional stacks. Monte Carlo deferred.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-ENG-02 OEE definition
- Decision: OEE = Availability × Performance × Quality. Planned downtime excluded from planned production time. Performance uses an ideal cycle time supplied per product. Each factor shown separately; a factor above 100 % is flagged as an input error, not capped silently.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-ENG-03 BOM comparison key
- Decision: key = parent part number + child part number + find or position number when present. Quantity, unit or revision differences are Changed. A key present on one side only is Added or Deleted. Duplicate keys block with a list.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## M5 — Template Library

### D-TPL-01 PFMEA and Control Plan structure
- Decision: PFMEA follows the structure of the AIAG-VDA FMEA approach (structure, function and failure analysis; S, O, D ratings; Action Priority column; optimization actions) with original layout and wording. The tool does not embed the handbook's rating or Action Priority tables; S, O, D and AP are entered by the user. Control Plan columns aligned to the PFMEA.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-TPL-02 Field lists and layouts for all templates
- Decision: Codex writes `docs/templates-spec.md` with the field list and layout of each of the 16 templates in D-TPL-04, based on common automotive practice, then builds the templates without waiting for review. The owner reviews templates after the v1.0 release; changes go into v1.1. Release notes state this.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-TPL-03 Template branding and language
- Decision: neutral, no company name or logo, English labels from the string table.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-TPL-04 Template list, contents and conventions (added by coverage audit)
- Decision: 16 templates: (1) Receiving Inspection log with per-lot checklist; (2) First Article Inspection with characteristic accountability and PASS/FAIL per characteristic; (3) NCR register, one-page NCR form and dashboard (disposition, aging, cost); (4) Customer Complaint log with response-time target, overdue flags and CAPA/8D reference; (5) Gauge Calibration register with next-due date, history and OVERDUE / DUE SOON flags; (6) Supplier Scorecard with weighted quality, delivery and responsiveness score, A/B/C rating and approved supplier list; (7) SCAR register and request form; (8) Internal Audit schedule, checklist and findings tracker with closure verification (checklist questions written originally); (9) Document Revision Register; (10) APQP phase checklist with a timing plan drawn with conditional formatting; (11) PPAP package: submission summary in an original layout, 18-element checklist, dimensional results, material and performance test results; (12) PFMEA per D-TPL-01; (13) Control Plan; (14) Quality Alert with defect and OK photo boxes and an acknowledgment matrix; (15) Work Instruction with steps, key points, photo boxes, tools and gauges, quality checkpoints and revision history; (16) Inspection Check Sheet with nominal, tolerances, readings for up to 10 samples and PASS/FAIL formulas, optionally prefilled from the characteristic rows of a Control Plan sheet the user selects.
  Conventions for all templates: macro-free .xlsx; a Common Data sheet (part number, part name, revision, customer, supplier, prepared by, date) referenced by formulas on the other sheets; an Instructions sheet; input cells shaded and unlocked, calculated cells locked with sheet protection without a password; data validation lists for status and rating fields; register-type templates (3, 4, 5, 7, 8, 9) have auto IDs, due and overdue flags shown as text plus color, and a dashboard sheet with native charts; print setup one page wide. Native formulas only, no add-in functions or external links.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## M6 — Saved Workflows

### D-WF-01 Allowed workflow steps
- Decision: allowlist = folder intake, Clean Data, Run Preset, Combine, SPC, Capability, dashboard, Export PDF. No macros, formulas or shell commands. New steps need a code change and tests.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-WF-02 Folder intake rules
- Decision: .xlsx, .xlsm and .csv only. Reject XLM or uninspectable packages before opening. .xlsm opened with macros disabled (`Application.AutomationSecurity` set to force-disable for the open and restored afterwards). No recursion unless selected. Locked or unreadable files skipped and logged. Source files never modified.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-DASH-01 Dashboard content (added by coverage audit)
- Decision: one dashboard sheet per run in a new workbook. For each characteristic and group, in first-seen order: a small control chart (I-MR or Xbar chart as used), and a KPI row with n, mean, s, Ppk (and Cpk when available), number of rule signals and a status in text plus color (Stable / Signals / Insufficient data). At most 12 charts; further groups appear in the KPI table only and are listed. Static values and native charts only.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

---

## Languages

### D-I18N-01 Interface language for v1.0
- Decision: v1.0 interface and report labels are English only. The string table infrastructure (brief rule 11) is complete so v1.1 can add Vietnamese and Simplified Chinese without code changes. Data content in any language is preserved exactly.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-I18N-02 Translations
- Decision: no translated interface strings ship in v1.0. Vietnamese and Chinese translations are produced and human-reviewed for v1.1.
- Status: CONFIRMED · 2026-12-15
- Codex notes:

### D-I18N-03 Fonts
- Decision: Segoe UI for forms. Verify that Vietnamese (composed and decomposed) and Chinese data values display correctly in every form that previews data; use Microsoft YaHei UI for preview controls if Chinese glyphs fail.
- Status: CONFIRMED · 2026-12-15
- Codex notes:
