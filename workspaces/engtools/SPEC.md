# EngTools v1.0 | Cloud source specification

This edition retains the r3 product scope. AGENTS.md governs execution. Owner acceptance in Excel is separate. All Excel-specific actions below describe code to generate and tests to supply for Windows. They never gate cloud source work. The M0–M6 source deliverable includes a Windows builder, sample fixtures, independent expected values and a manual acceptance workbook. Distinguish a Python reference result from an actual VBA run.

## M0 build and test harness

Generate Build-EngTools.cmd and a Python build tool. Deliver the portable checks now. Test positive and negative package structure with synthetic fixtures, then run the genuine XLAM checks locally once Excel has created the file. Add a manual installation and removal guide. Tests can open the locally built add-in with Workbooks.Open in a separate owned Excel instance. Never persist registration automatically.

### Required portable verification

Implement `tools/check_xlam.py` with Python zipfile and XML parsing. Inspect archives read-only, without executing embedded code. Verify ZIP integrity, reject duplicate paths, resolve package relationships, check the workbook part content type is `application/vnd.ms-excel.addin.macroEnabled.main+xml`, confirm the VBA project relationship and a nonempty binary, and check the custom UI relationship and referenced Ribbon XML. Validate unique control IDs and check callback names and signatures against exported VBA source. Check image relationships for custom images. Fail with the offending part or callback and a nonzero exit code.

Test a known-good Excel-built XLAM and deliberately broken copies: wrong content type, absent VBA payload, broken Ribbon relationship, malformed XML, unknown callback. An XLSM renamed to XLAM must fail. A portable pass does not prove the embedded VBA matches the source or that Excel can run it. Record portable, Excel COM, numerical and desktop UI results separately.

## Test data and independent oracles

Codex generates all test data. Nothing is supplied by the owner. The goal is that a pass means the VBA is right, not that it agrees with itself.

**Generation**

- Every fixture comes from a seeded script in `tests/generators/`. Record seed, generator version and a content hash of every produced file in `tests/fixtures/MANIFEST.json`. Regenerating must reproduce the same content hash.
- Cover: happy paths, every invalid-input rule in this brief, Unicode (composed and decomposed Vietnamese, Chinese, NBSP, tabs), locale traps (1,5 / 1.5 / 1,234), formula-like text, constant data, n = 0, 1, 2, powers of two, 13 groups, 50,000-row performance data, and for M2–M6 the cases listed in each milestone's evidence line.

**Oracles.** Every numerical result is checked against at least one oracle from the list below, chosen in this order of preference. Record which oracle, its version and the tolerance for each check.

1. **Closed-form known answers** derived by hand and written in the test file with the derivation, for small cases (example: 8, 9, 10, 11, 12 gives n = 5, mean = 10, SD = sqrt(2.5), Sturges edges 8–12 and counts 1, 1, 1, 2). Tolerance 1e-9 relative.
2. **Established library results** in the Python test environment: numpy and scipy for descriptive statistics, quantiles and normal distribution functions; statsmodels for two-way ANOVA with interaction (`ols` + `anova_lm`) and Anderson-Darling normality (`statsmodels.stats.diagnostic.normal_ad`). Variance components for Gage R&R are computed from the library's mean squares using the documented expected-mean-square formulas. Tolerance 1e-6 relative unless the library documents less precision.
3. **Independent direct formulas** where no library function exists (control chart constants, run rules, Cp/Cpk family, ndc, OEE, tolerance stack-up, BOM diff). Write the Python oracle from the definition in the cited reference before writing the VBA, keep it short and literal (no shared code, no port of the VBA), and commit it first. Control chart constants: check the d2, d3 and c4 table against values computed numerically with scipy (integration for d2 and d3, gamma functions for c4) to 4 decimals.
4. **Planted-parameter simulation** for estimators and detectors: generate data with a known true mean, sigma, shift, or variance components. Over at least 200 seeds per case, the VBA estimate must fall inside the documented sampling interval at the stated rate, and a planted shift must be flagged by the expected rule within the expected window. Record seeds, rates and pass criteria before running.
5. **Public certified datasets** (optional extra). If network is available, NIST Statistical Reference Datasets for ANOVA and descriptive statistics may be downloaded, with URL, date and hash recorded under `tests/reference/public/`. Their absence never blocks a gate.

**Forbidden**: computing expected values by running the VBA under test, adjusting an oracle or tolerance after seeing VBA output, and reusing VBA logic in an oracle. If an oracle and the VBA disagree, investigate both, document the root cause, and fix whichever is wrong with a regression case.

## Product goal

Install one `EngTools.xlam` per user. From any ordinary workbook, run repeatable engineering, reporting and quality tasks offline. A recipient with Excel must open the result as an ordinary .xlsx without the add-in. English Ribbon labels by default. Preserve Unicode content including Chinese and Vietnamese.

## M1 — Reusable inspection workflow

1. Build a custom Ribbon with New Run, Save Preset, Run Preset and Help. Capture the source workbook and selection explicitly before creating output. Accept a rectangular range with headers or an Excel Table. Reject ambiguous headers and multi-area selections with actionable messages.
2. Map headers to Part ID, Lot and Measurement. Accept optional Timestamp, Machine, Supplier and Unit. Preview the mapping, count invalid rows and show proposed changes. Preserve original values and row references. Trim selected whitespace only. Keep identifiers as text. Warn when leading zeros may already be lost. Flag blanks, ambiguous numeric formats and duplicates by user-selected key. Never silently drop, impute or deduplicate measurements.
3. Require a single characteristic and consistent units per analysis. Use the grouping rule below. Show count, mean, sample standard deviation, min, max and histogram for valid measurements. Explain exclusions. Allow a Clean Data run for tables without inspection fields.
4. Save a named, versioned preset under the user's local application data folder. Store header mapping, transformation options, grouping and output settings. Exclude source rows, credentials, executable commands and workbook paths. Match by normalized header name independent of column order. Prompt for remapping when fields are missing or ambiguous.
5. Produce a new unsaved workbook with Results, Exceptions and Run Info. Include source sheet and range, timestamp, preset version, counts and applied options. Keep text as text even when it begins with a formula prefix. Native charts and values only, no external links or add-in functions. Let the user choose where to save. Leave source sheets, formulas, filters and files intact. Restore Excel settings after cancellation and errors.

### M1 acceptance tests

- Run on two synthetic workbooks with different sheet names and column order using one saved preset. Restart Excel between runs. Identical results for identical data, no manual VBA editing.
- Measurements 8, 9, 10, 11, 12: n = 5, mean = 10, sample SD = sqrt(2.5) within 1e-9. Histogram counts sum to 5. For n below 2 show SD unavailable.
- Text ID 00123, Chinese and Vietnamese headers, duplicates, blank fields, mixed units, missing headers, a read-only source and cancel during preview. No changes to source, no stale references, no silent exclusions.
- Open the exported .xlsx with the add-in not loaded. Verify results, charts and exception details.
- Installation, upgrade preserving presets and removal, in a separate Windows test account for installation tests.
- Tests for constant data, no valid rows, duplicate headers after normalization, decimal separators, corrupt presets, formula-like text, filtered rows, multiple open workbooks and failure during report generation.
- Performance target in rule 10.

### Interface

Native Excel Ribbon and a compact VBA UserForm. A floating dialog is sufficient. Report readable in a normal Excel window. English interface and report labels in v1.0, with every user-facing string routed through the string table (rule 11) so v1.1 can add Vietnamese and Simplified Chinese without code changes. Data content in any language is preserved exactly. Native Office icons where possible, navy heading, teal charts on white, explicit text alongside warning colors.

| Command | Behavior |
|---|---|
| New Run | Choose Inspection Summary or Clean Data, confirm source, map fields, preview, then generate |
| Save Preset | Save the current validated configuration after mapping. Confirm before replacing a name |
| Run Preset | Pick a preset, rebind to the selected source, show changed or missing fields, then preview |
| Help | Version, sample workflow, data rules, preset folder, log folder and how to report a problem |

Disable actions whose prerequisites are absent and explain how to proceed. No live AI service. The wizard guides decisions with explicit rules.

### Example a user can repeat

Select an inductance table. Map Part ID, Lot and Measurement. Map Timestamp if available. Choose Machine and Unit if present. Set the characteristic to Inductance and confirm µH. Preview and save Weekly Inspection. Generate the report. Next week select a new table with reordered columns and run Weekly Inspection. Confirm the new mapping and review exceptions before generating a fresh report.

- **Results** per-group statistics, histograms subject to the chart limit, readable data preview. Clean Data returns the complete transformed table instead. Keep a source row identifier.
- **Exceptions** source row, field, original value, reason, disposition. Count affected rows separately from issue count. A warning alone never removes a row.
- **Run Info** input, included and excluded row counts, grouping, filters, units, preset and EngTools versions. Row counts reconcile. Default to all table body rows, disclose hidden or filtered rows, offer visible-only when feasible.

### Processing contract

Read ranges into arrays, transform in memory, write results in blocks. Keep source capture, validation, statistics, report writing and preset storage separate. Explicit workbook references throughout. Never process the add-in itself as input. Option Explicit. No hard-coded paths, English-only sheet assumptions or ActiveWorkbook references after source capture.

Require one declared unit if no Unit column exists. A mixed-unit group blocks analysis until separated or corrected. Preserve numeric zero. A row with an Excel error or invalid measurement cannot enter statistics. Flag duplicates and retain them unless explicitly excluded. Count every valid value once in the histogram and handle constant data. For zero valid values return diagnostics without a chart.

Presets: UTF-8 JSON under `%LOCALAPPDATA%\EngTools\Presets`. Validate schema version and allowed fields. Store preset name, field names, cleaning rules, group keys and options. Names are labels, never paths. Reject unsupported versions and malformed files without overwriting them. Write to a temporary file and replace safely. A preset describes one run.

## Deterministic processing rules

1. **Headers.** Preserve originals. Apply Windows `NormalizeString(NormalizationC)`, convert Unicode whitespace runs including tabs and NBSP to one ASCII space, trim, apply invariant lowercase via `LCMapStringEx`, then NFC again. Compare keys in binary mode. Keep accents and punctuation. Test composed and decomposed Vietnamese, Chinese, extra spaces and reordered columns. Stop on empty keys, normalization failures and collisions. No silent fuzzy matching. Never apply this to identifiers or SI units.
2. **Numbers.** Accept finite numeric Value2 in mapped numeric fields. Reject Boolean, errors, blanks and date-formatted measurements. Preserve zero. For text require an explicit decimal mark saved per preset. Default to no grouping separators. If enabled, require a distinct grouping mark and groups of three after an initial one to three digits. Validate the whole signed decimal string with optional exponent before conversion. Use a locale-independent digit parser with overflow and underflow checks. Never apply Val or CDbl to raw text. Import CSV as text before type mapping. Test 1,5 with comma declared, 1.5 with point declared, 1e-3, ambiguous 1,234 without declaration, malformed grouping and trailing junk. Results must not depend on host separators.
3. **Units.** Trim outer whitespace. For inductance map U+00B5 H, U+03BC H and ASCII uH to internal key uH. Render as `ChrW(&HB5) & "H"`. Keep mH, MH and H distinct. Never infer scale factors or case-fold SI symbols. Unknown or blank row units need review. Conversion requires explicit source and target units and a recorded factor.
4. **Order.** Timestamp is optional for summary statistics. When provided, validate Excel dates against the workbook's 1900/1904 system or strict ISO timestamps. Flag invalid values without removing otherwise valid measurements. SPC order rules are defined by D-SPC decisions in M3. Never sort silently.
5. **Groups.** Partition by characteristic, supplier if mapped, and canonical unit. Within a partition use Lot × Machine when Machine is mapped, else Lot. Part ID is a specimen identifier. Partition by product code separately if present. Reject mixed units before pooling. Flag missing mapped grouping keys. Pool lots or machines only after explicit selection recorded in Run Info. Report group summaries in first-seen order. Render at most 12 histograms by default, list omitted groups and allow explicit selection in another run. Test 13 groups: 13 summaries, 12 charts.
6. **Histogram.** k = 1 + smallest integer j with 2^j ≥ n (Sturges). Equal width from min to max. Edges min + (max − min) × i / k with exact endpoints. Bins [left, right), last bin includes max. Check increasing edges and count reconciliation. Handle precision collapse explicitly. Constant values: one labeled bar with count n. n = 0: no chart. Plot precomputed frequencies with xlColumnClustered and GapWidth = 0, never xlHistogram. Fixture 8–12: edges 8, 9, 10, 11, 12, counts 1, 1, 1, 2. Also verify n = 1, powers of two and values on interior edges.
7. **Output types.** Set NumberFormat = "@" on text columns or regions only before writing. Write text through Value2. After reopen check string equality and HasFormula = False for 00123 and strings starting with =, +, - or @. Preserve true numeric and date types. Flag risky text before CSV export and offer XLSX.
8. **Persistence.** Late-bound ADODB.Stream, explicit UTF-8, BOM-free writer, tolerate BOM on read. No ANSI text I/O. Pinned VBA-JSON with license and resolved Dictionary dependency. Round-trip accents, Chinese, unit symbols, quotes and line breaks. Refuse corrupted presets without overwriting.
9. **Diagnostics.** UTF-8 JSON Lines at `%LOCALAPPDATA%\EngTools\Logs\EngTools-YYYYMMDD.jsonl`: timestamp, run ID, version, module, step, sanitized error code, counts. Exclude source rows, values, names, credentials and full paths. Help exposes the folder and copyable sanitized diagnostics. Warn if logging fails without hiding the underlying error.
10. **Performance target.** On the recorded host: 50,000 rows × 8 columns, 10 groups, one characteristic, 10 charts. Time from confirmed Preview to completed report and charts, excluding Excel startup, user wait and save. One warm-up and three fresh runs. Record times, median, hardware, Excel build and memory. Budget: median ≤ 30 s. This is a target, not a measured result. All 50,000 rows reconcile. Optimize without dropping work or relaxing the threshold.
11. **String table.** All user-facing text (Ribbon labels, form captions, messages, report headings) comes from a string table keyed by ID. Source of truth: `src/i18n/strings.json`, UTF-8, one object per key with `en`, `vi`, `zh-Hans`. The Python build writes it through COM into a very hidden worksheet `_Strings` inside the XLAM, so no non-ASCII text passes through code-page-dependent VBA import. Runtime looks up by key with English fallback and logs missing keys. Ribbon labels use `getLabel` callbacks. v1.0 ships `en` only; the `vi` and `zh-Hans` fields stay empty and the language selector is not shown. Tests fail on any user-facing literal outside the table, except single symbols built with ChrW.

## M2 — Data and Files utilities

**Decisions** D-UTL-01 to D-UTL-06.
**Scope** Combine Excel/CSV by header; split by key into sheets or into separate files; compare sheets by key; merge two tables by key (lookup join); stack and unstack (wide ↔ long, cross table ↔ list); unmerge and fill on copies; batch export to PDF and to UTF-8 CSV. Every row of `docs/FEATURE-COVERAGE.md` marked v1.0 or Added for M2 is required.
**Evidence** Schema drift, duplicate keys, unmatched keys on both sides of a merge, output name collisions, formula-like CSV fields, round trip stack → unstack returning the original table, and locked files. Preview changes and log each file result. Never modify source files.

## M3 — SPC Wizard and Capability

**Decisions** D-SPC-01 to D-SPC-09, D-CAP-01 to D-CAP-07.
**Scope** I-MR and Xbar-R first, then Xbar-S, p, np, c and u. Control Chart Wizard that recommends a chart from declared data type and subgroup structure (D-SPC-08), user confirms. Signal points marked on the chart with the rule number. Staged limits by a stage column (D-SPC-09). "Update chart" appends new data and evaluates it against frozen Phase I limits. Capability output: histogram with LSL, USL and target lines and a fitted normal curve, normal probability plot, run chart with spec lines, Cp, Cpk, Cpu, Cpl, Pp, Ppk, Cpm when a target is given (D-CAP-07), confidence limits (D-CAP-06), observed %OOS and PPM, estimated PPM.
**Evidence** Verify on independent datasets with published or hand-derived answers. Confirm time order, rational subgroups, denominators and sigma estimators as decided. Freeze Phase I limits for Phase II. Record the rule set and keep control limits separate from specification limits. Withhold capability verdicts when stability or model assumptions are unresolved. Test stable and shifted data, frozen limits, invalid subgroup sizes, varying denominators, every branch of the wizard decision table and staged limits. Include the NIST e-Handbook 6.1.6 worked example (USL 20, LSL 8, mean 16, s 2 gives Cp 1.0, Cpk 0.6667, Cpu 0.6667, Cpl 1.3333) as a closed-form fixture.

## M4 — MSA and problem solving

**Decisions** D-MSA-01 to D-MSA-06, D-PS-01 to D-PS-03.
**Scope** Randomized crossed Gage R&R study design, ANOVA, variance components, %GRR, ndc and a result verdict with color plus text. Pareto per D-PS-03 from raw or summarized data, one chart per group when requested. 5 Why including the 3-legged form (occurrence, non-detection, systemic) with an evidence column. Fishbone: 6M cause table that draws the diagram with Excel shapes. 8D report D0–D8 with an 8D register (auto IDs, due and overdue flags). CAPA register with status dashboard.
**Evidence** Compare variance components with an independent balanced crossed ANOVA fixture. Verify interaction handling and study-design checks as decided. Pareto counts, cumulative percentages and "Other" grouping against an oracle. Fishbone redraw after editing the table. Distinguish suspected and verified causes.

## M5 — Engineering, Manufacturing and Template Library

**Decisions** D-ENG-01 to D-ENG-03, D-TPL-01 to D-TPL-04.
**Scope** BOM and revision comparison, tolerance analysis, unit conversion, specification checks, trial run, yield, scrap, capacity and OEE. Template Library of 16 templates with the contents and conventions in D-TPL-04: receiving inspection, FAI, NCR, customer complaint, gauge calibration, supplier scorecard with approved supplier list, SCAR, internal audit, document revision register, APQP with timing plan, PPAP package, PFMEA, Control Plan, Quality Alert, Work Instruction, Inspection Check Sheet.
**Evidence** Show Added, Deleted and Changed separately. Check units, revision keys, zero denominators and calculation assumptions against known answers. Before building templates, write `docs/templates-spec.md` with the field list and layout of every template as defined by D-TPL-01 to D-TPL-04, then generate each one as a versioned standalone workbook following that spec and reopen it without the add-in. Layouts and wording are original: do not reproduce copyrighted AIAG, VDA or customer forms verbatim. Preserve existing records. No implied certification or customer approval. No placeholder or empty templates.

## M6 — Saved Workflows, Settings, hardening and release preparation

**Decisions** D-WF-01 to D-WF-02, D-I18N-01 to D-I18N-03, D-DASH-01.
**Scope** Dashboard as defined in D-DASH-01. Saved Workflows (folder intake, validation, grouping, analysis, dashboard and PDF in a reusable sequence) using an allowlist of commands with preview, per-step logs, cancellation and safe reruns. Never infer how to pool suppliers or lots. A workflow references versioned presets and validates each step before running. Settings form for defaults defined in the decisions (thresholds, rule set, chart limit, decimal mark defaults). Preset migration across schema versions with a migration test from every earlier schema version. Installation, upgrade, rollback and removal documentation.

**Integration acceptance**

- Every module is reachable through working Ribbon commands or grouped menus: New Run, Save Preset, Run Preset, Clean Data, Combine, Split, Compare, Merge by Key, Stack/Unstack, Unmerge and Fill, Export (PDF, CSV), SPC Wizard, Update Chart, Capability, MSA, Pareto, 5 Why, Fishbone, 8D, CAPA, BOM Compare, Tolerance Stack, Unit Conversion, Spec Check, Yield and OEE, Templates, Dashboard, Saved Workflows, Settings, Help. No placeholder buttons.
- Every row marked v1.0 or Added in `docs/FEATURE-COVERAGE.md` maps to at least one row of the requirement-to-test matrix with a passing result.
- Requirement-to-test matrix complete: entry point, fixture, expected result, actual result, status and evidence path for every feature, covering happy paths, invalid input and repeat runs.
- Weekly inspection end to end with multiple files, reordered headers, two suppliers and separate lots. Verify cleaning, exception counts, group isolation, chart selection, capability warnings, dashboard and PDF. Restart Excel, rerun with new files, confirm earlier outputs and presets remain intact. Test missing columns, output collisions and cancellation.
- No user-facing literal outside the string table (automated scan). Vietnamese and Chinese data content round-trips through every module.
- Locale independence tested by running the numeric and CSV suites in the owned instance with `Application.UseSystemSeparators = False` and decimal and thousands separators set to comma/point and point/comma, restoring the original values on every exit. Upgrades, rollback and removal tested on the recorded configuration. No Windows region settings are changed.

## Outside v1.0

**Planned v1.1** Vietnamese and Simplified Chinese interface and report labels through the existing string table, after human review of the translations.

**Deferred backlog** Favorites, recent tools, navigation, PivotTable and statistical wizards, improvement project wizard, cost and investment analysis, Gage R&R Average and Range method, attribute agreement, bias, linearity, stability, Type 1 study, AQL, hypothesis tests, scatter and correlation, DOE, regression, reliability, CUSUM, EWMA, g, t and short-run charts, Levey-Jennings, non-normal capability (Box-Cox, Weibull, nonparametric Cnpk), QFD, SIPOC, value stream map, stand-alone Gantt, SOP and turtle diagram (Word), ISO gap analysis, risk register, skills matrix, change log. Kutools-style general productivity features are not planned (see `docs/FEATURE-COVERAGE.md`). Add only for confirmed use cases. Require licensed tables for sampling standards. No central database, no paid dependencies.

## Design references

Use feature concepts only. Write original code, forms and text.

- [QI Macros](https://www.qimacros.com/) for wizard interaction and analysis selection
- [NominalQC templates](https://www.nominalqc.com/templates)
- [Kutools for Excel feature catalog](https://www.extendoffice.com/download/kutools-for-excel.html)
- [NIST process capability](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm)
- [NIST Shewhart control charts](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc321.htm)
- [Codex Windows sandbox](https://learn.chatgpt.com/docs/windows/windows-sandbox)
- [Microsoft guidance on downloaded Excel add-ins](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked)
- [VBA project access on development computers](https://learn.microsoft.com/en-us/visualstudio/vsto/enable-access-to-vba-to-create-or-open-a-visual-studio-tools-for-office-system-project)
- [Excel AddIn.Installed](https://learn.microsoft.com/en-us/office/vba/api/excel.addin.installed)
- [Windows UI Automation](https://learn.microsoft.com/en-us/windows/win32/winauto/uiauto-uiautomationoverview)
- [VBA-JSON](https://github.com/VBA-tools/VBA-JSON)

## Acceptance clarifications

- Use full precision 2/sqrt(pi) for d2(2), rounded to 1.1284 in four-decimal checks. For unequal Xbar-S sizes, use pooled within SD with c4 correction for total within degrees of freedom, a weighted grand mean, and size-specific limits. Document the chosen estimator. Reject n below 2.
- Confidence limits apply to overall Pp/Ppk under D-CAP-06. The worked Cp/Cpk fixture assumes within sigma equals 2. For zero GRR show the degenerate condition and no numeric ndc instead of dividing by zero. Document the selected acceptance basis. Defaults are configurable.
- Block automated intake of Excel 4.0 macro sheets or unreadable packages before opening them. Never rely solely on AutomationSecurity for XLM. Do not run imported code or refresh external links.
- Provide a cross-platform test command and a separate Windows build command. Negative fixtures may use dummy package parts explicitly labeled structural tests. No fabricated binary may ship. Report UI, compilation, performance, Excel numerical results, and proof of portability as pending until observed.
