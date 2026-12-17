# Session recovery — EngTools v1.0

## Capability incident follow-up
- Baseline 5fae4c6. Owner XLAM and successful build log matched. Prior 30-point smoke passed. Owner reports an Excel restart in interactive Capability. Cause remains open.
- M3. Reproduced per-stage chart budget overrun. Added independent fit budget, single XY group, table-only Ctrl path and seeded bridge tests. See CAPABILITY-AUDIT-VI.md.
- M0/M1/M6. JSRT context lifetime and release, per-click tracing, expanded Windows smoke and synthetic tests/Capability-125.xlsx. Portable checks passed. New Windows build, Ribbon interaction and crash resolution PENDING.

## Previous checkpoints
Source implementation spans M0–M6. Windows Fix 2 built successfully. The owner screenshot confirms seven menu icons. Current Settings build needs desktop verification. See docs/AUDIT-VI.md. Earlier handoff notes below are historical.

| Stage | Source | Portable evidence | Excel owner evidence |
|---|---|---|---|
| M0 | tools/build.py, check_xlam.py, CMD and source packaging | Synthetic OPC positive and 10 rejection cases, vendor hashes and callback checks | Fix 2 build and smoke passed. Icons pending |
| M1 | Runtime, Commands, Storage, InputData, Reports, RunForm, core.js | Seeded row counts, Unicode collisions, inspection, locale and histogram checks | Fix 2 n=5 smoke passed. Full UI and timing pending |
| M2 | files.js, intake.js, VBA exports | Read-only ZIP, CSV, stack, joins, fill, split and combine cases | PENDING actual files, locks, collisions and PDF |
| M3 | math.js and spc.js | Independent estimates, confidence intervals, constants, seven chart types, Nelson rules, staged and repeated updates | PENDING numerical run and chart review |
| M4 | quality.js and T17–T20 | Two statsmodels ANOVAs, Pareto grouping, cause and design checks | PENDING native diagrams, colors and controls |
| M5 | Engineering calculations, docs/templates-spec.md, tools/templates.py, T01–T16 | BOM, OEE, tolerance, conversion and workbook structure | PENDING formula recalc, print and reopening in Excel |
| M6 | app.js, workflows, dashboard, settings, package.py | Schema migration, invalid steps and weekly two-file logic | PENDING owner workflow, cancellation and lifecycle |

Evidence is in tests/evidence.txt, tests/reference and docs/MATRIX.csv. The source build is not a validated binary. Raw COM, Desktop UI, Excel numerical evidence, locale restoration, portability without the add-in, timing and installation remain PENDING. See docs/EXCEL.md and tests/Excel-validation.xlsx. Follow up on Windows failures in the relevant source module and add regression cases before packaging the tested XLAM.

The initial Pareto oracle included ten categories plus Other. D-PS-03 caps the total at ten bars, so the corrected independent fixture uses the first nine and the sum 3+2+1 for Other. The production calculation was unchanged. No tolerance was loosened. The NIST index fixture assumes within sigma 2. For the seeded tests use tests/engine.js and the independently generated tests/reference/answers.json. The simulation uses seeds 1–200, a 0.3 absolute margin for mean and sigma in at least 185 studies and detection at observation 109 in every planted run. The simulation exercises the production JavaScript only.

## GitHub build handoff

The public branch uses workspaces/engtools as an isolated project. The Actions job verifies the portable suite and builds the source ZIP. Excel COM, XLAM creation and desktop acceptance stay pending until the owner runs Build-EngTools.cmd on the authorized Windows PC. Keep test logs and real data outside this public repository.

## Windows build kit for PCs without Python

Build-EngTools.cmd now prefers the private x64 runtime of the separate offline kit. tools/offline.py verifies pinned Python and pywin32 downloads and includes the license files. GitHub Windows checks only the extracted runtime, its local module paths and builder assets without a system Python on PATH. The owner's Excel build, compilation and add-in acceptance remain PENDING.

Windows runner 49989256657 successfully tested the extracted CMD without Python on PATH. The separate Linux regeneration check found platform-dependent last digits in numerical reference JSON. Reproduced by changing CPU and BLAS paths, e.g. 0.8480396861176275 vs 0.848039686117628. Reference JSON is now serialized to 12 significant digits after full-precision calculation. Sampling, tolerances, engine and workbook hashes remain unchanged.

## Windows x64 fix 1 — VBA string bridge

An owner build reached the XLAM smoke stage and stopped in Runtime.Query at String$(size, vbNullChar). VBA x64 rejects the implicit LongPtr to Long conversion there. Retain the native size_t output, reject invalid sizes before CLng, and copy exactly LenB of the allocated UTF-16 string. The portable check covers the source pattern only. Rebuild in a fresh directory, confirm EngineSmoke and InspectionSmoke under both decimal separators, and verify the final dist/EngTools.xlam. Excel retest PENDING.

## Windows x64 fix 2 — diagnose sample report interruptions

Owner evidence for Fix 1 confirms engine smoke passed for the point separator. The process was interrupted (^C) after announcing sample creation, with no exception identifying the blocked step. No report or final add-in result can be inferred. Fix 2 shows the owned Excel smoke window, prints step codes as the inspection runs and reminds users to check for modal prompts. It retains all original acceptance checks. Excel report validation and the comma separator remain pending.

## Owner build evidence for Fix 2

Excel 16.0 build 20625, owner build log, reports BUILD PASSED. The n=5 inspection, chart, formula-safe text and reopen checks passed for dot and comma. SHA-256 of the uploaded XLAM matched the final log entry. The genuine package passed positive and ten negative checks. Ribbon XML, embedded engine, 20 template payloads and 626 English strings match source. The screenshot shows the Ribbon. Another screenshot shows a Protected View rejection. Installation after restart, full feature acceptance and Excel timing remain pending. No owner binary or raw log published.

## Ribbon icon edition
Added 7 menu images and 52 command images. Verified 14 negative package cases on both a synthetic archive and the refreshed owner package. All xl/ bytes match Fix 2. HTML preview checked in 28 menu, theme and width combinations. No desktop confirmation yet for this edition. See PLAN-REVIEW.md for open dashboard, category, intake and interaction findings.

## Analysis form fix
Owner screenshot confirms the seven large icons and a pre-chart Missing preset fields failure. VBA-JSON decodes escaped LF as CRLF, so the former CRLF JSON content produced CR CR LF. Emit LF, tolerate incoming newline variants, infer Sequence and Pareto Count and merge short live edits for SPC, Capability, Dashboard and Pareto. Saved v2 schemas remain strict. tests/engine.js checks form round trips and chart definitions with 30 readings including an excursion at sample 30. Portable checks passed. Desktop form behavior and actual chart rendering remain PENDING.

## Settings and tool audit
- M0 and M6. SettingsForm, 15 inputs, reserved settings path and read-back verification. Windows builder now runs FormSmoke and AnalysisSmoke inside its owned Excel session. Pending owner evidence.
- M1 and M2. Explicit editor initialization, guarded form parsing, CSV newline transport and visible worksheet resolution. Portable regressions passed.
- M3 and M4. Separate rule hits from flagged points. Validate fishbone categories. Regression checks passed.
- M5. Reran engineering cases and template structure tests. No changes to Excel formulas.
- See docs/COMMAND-AUDIT.csv and tests/evidence.txt for boundaries. New source requires rebuilding with the bundled runtime. No earlier binary contains the new SettingsForm.

## Chart-first UI revision
- M1 and M6. PickerForm exposes at most seven primary controls. Additional pages retain the complete option dictionary, including values inherited from settings and saved presets. Native configuration transport stays internal.
- M3 and M4. Charts appear on a dedicated first sheet. Control limits and flagged readings have distinct line styles and markers. Pareto shows weighted counts and cumulative labels. Capability leads with the distribution and a short index summary.
- Portable checks in tests/audit.cjs and tests/portable.py cover mappings and chart page specifications. The owned Windows smoke additionally creates the SPC picker, reads the order selection and checks chart counts. Windows Excel execution and appearance remain PENDING for this revision.
- Interaction and labeling references reviewed at https://www.qimacros.com/control-chart/control-chart-template-wizard/ and https://www.qimacros.com/control-chart/ and https://www.qimacros.com/pareto-chart-excel/ and https://www.qimacros.com/histogram-excel/ . Original code and graphics, no upstream add-in or assets distributed.

## Direct analysis, live SPC and synthetic demonstrations
- M3. The owner screenshots confirm rendering of the previous control and probability plots. The new SPC popup adds a linked, editable I-MR or Xbar-R worksheet after the source. Copied measurements, fixed layout, R1/R2 and configurable limits. Advanced SPC preserves the eight-rule engine. Added Windows smoke checks for D3, N5, linked charts and unchanged source.
- M3 and M4. Direct mapping when sufficient, limits-only prompt for missing specs, separate capability and diagnostic views. No assumed mm or limits. Added a 50/150 case to the Windows smoke.
- M4 to M6. Analysis → Sample Data generates six seeded studies. Tests exercise replay, variation and downstream methods. The example workbook is synthetic and built independently from production formula templates. All new Excel validation remains PENDING. See QUICK-VI.md.

## M3 histogram revision
- Owner image demonstrates the previous 30-point chart and Cpk 10.828. The previous restart is not established as resolved across machines.
- Revised the Fit series to use filled primary columns with secondary XY coordinates aligned by full bin widths. Added an overview scale for distant limits and numeric KPI cells. Kept the table-only option.
- Added regression checks for counts, bin centers, numeric KPI and both specification ranges. Windows smoke now checks column type, A3 and overview. Desktop results PENDING. See HISTOGRAM-VI.md.
