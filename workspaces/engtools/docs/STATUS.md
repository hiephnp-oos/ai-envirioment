# EngTools v1.0 • Windows acceptance candidate

**RC2 · HOLD** — [Current change report](../CHANGE_REPORT.md) and [Windows verification](../docs/rc2/Windows.md) supersede historical status and earlier counts below. Source baseline 098e68ca6ce0. All new Excel checks are pending.

## Historical notes for the previous candidate based on a426d5609082

See [QA-A4](QA-A4.md) for retest and recovery commands. The B13 patch, I11 refusal checks, local result verification and assisted checklist are implemented. Targeted runner, wave and simulated checkpoint replay checks passed. Replay used the 309-entry evidence archive and reconstructed state because the original checkpoint was absent. See validation/portable.txt for portable results. Windows Excel, real Drive sync and positive I11 confirmation remain pending. Resume on Windows with build, qa, full and validation/Assisted-A4.csv. Skills used for this patch include Google Drive and systematic-debugging.

## Historical notes

## Current candidate after 7c4b36e7003b

Read [QA-90](QA-90.md) for exact resume instructions. Run python tests/portable.py --regenerate, then python tests/feature_zip.py with an output ZIP path. The source changes cover the three failed tools, the five-mode runner, 19 footer labels and the native scrollable Help form. See docs/validation/portable.txt and docs/validation/Acceptance90.csv. Windows validation is pending. Keep 40 functional and two repeat cases blocked until the missing evidence is available. Review docs/HELP-REVIEW.md with the content owner. On Windows build, run qa, then full. The sections below are historical.

## Prior QA delta

Based on 106ff5742f75. See [QA-DELTA.md](QA-DELTA.md) for the ticket ledger. T01–T08 have source changes. T10 is integrated in native RibbonX. T09 remains partial. 99/146 functional contracts have automated checks. The original Windows statuses remain separate. No release approval or Windows PASS carries forward.

Portable verification includes 33 independent probes, 126 boundary checks including supplied probes, 70 fixture replays, 111 regression cases and Ribbon packaging. Reproduce with python tests/portable.py --regenerate and python tests/feature_zip.py. To resume implementation inspect docs/validation/DeltaRetest.csv and tests/qa/BlockedContracts.csv. Extend the corresponding fixtures, assertions and product path, then run python tools/runner_coverage.py. Review Excel evidence before promoting any partial contract.

On Windows use a new extraction, Build-EngTools.cmd, Run-EngTools-Tests.cmd failed --qa-delta, and finally Run-EngTools-Tests.cmd full. Keep the same XLAM digest for the full pass. Native UI, visual scaling and performance remain pending. Older sections below describe previous work.

| Wave | Implemented in source | Remaining evidence or work |
|---|---|---|
| W0 | b4d1633 linked control automatic axes bypass the unused MIN/MAX pass. Dashboard fixture 121, numeric guards, series and delta tests | Excel error 13 and prior interactive Capability restart both require Windows confirmation |
| W1 | Numbered family metadata, hidden high-water name, copy-local references, chart offsets, guarded cleanup, Find, Help, translations | Broader copy fidelity and verified Undo dependency coverage |
| W2 | Preparation and file routes including text cleanup, key checks, sampling, explicit CSV conversion | Partial variants, batch rollback, additional layouts |
| W3 | Selection audit, C10 restricted local formula conversion, C11 precedent edges and cycle guard, heatmap and findings | Full formula tokenization, dependency graph and workbook audit |
| W4 | Exploratory statistics and chart tables, linked reports, snapshot export, refresh | Editable standalone charts, full grouping and refresh identity |
| W5 | Existing control engine, clipped attribute display, EWMA/CUSUM, capability methods, CTQ and Dashboard tests | Full ranking eligibility, additional models, Excel phase-update checks |
| W6 | Crossed, range and nested methods, binary agreement, Type 1 and method comparison | Fleiss, paired joins across separate tables, diagnosis depth |
| W7 | Two-sided tests, ANOVA, QR, power and randomized factorial runs | More test options, effect plots and DOE response analysis |
| W8 | Pareto, Fishbone, rates, screening and manual / exact AQL lookup | Spatial charts, missing periods, richer table-backed plan UI |
| W9 | Saved commands, local pins and recent tools, launcher keys, settings transfer, history | Complete localization, custom mappings and batch behavior |
| W10 | Single staged offline kit, editable source, evidence, coverage and owner checklist | Windows gates, clean standalone reopen and acceptance of all partial rows |

## Ribbon and Help update

Windows build 27778-15927 for 116adb3 reached BUILD PASSED in 31 seconds. Owner feedback on Cpk and Xbar-R was positive. This does not verify all tools or the current UI. The new source exposes all nine categories directly, with 50 buttons and five menus. The Help Center uses paired English and localized labels with a fixed ASCII window caption. The 146 instructions in src/i18n/steps.csv feed the embedded catalog and offline guides. Applied frontend-design for hierarchy and layout, vn-rewrite and humanizer for Vietnamese instructions and bilingual terminology.

Portable coverage includes menu and shortcut routing, form geometry, Help content and icon packaging. Windows validation pending. Build in a fresh folder, preserve the last working XLAM, then test the checklist in GUIDE.md at normal and enlarged scaling. Inspect the Settings and RunForm stage if the finder smoke fails. User testing of other methods remains ongoing.

## P0 evidence

Windows log 26690-8420 for 4fb5420 confirms compile, Open and IsAddin within one second of starting Open, engine, forms, SPC and wide Capability on dot decimal. The prior hang did not recur. AnalysisSmoke stopped at capability sample with EngTools +701 Invalid settings, Erl 0. The exact failing guard is unknown. When CodeName is empty the old family scan matches the untagged original and rejects its missing Run. The new key falls back to an encoded tab title and reuses its registered counter. A rename before a CodeName is available can start a new family. Existing copies retain their IDs. Portable checks and 111 replay cases passed. New Excel checks are pending.


Windows build 21524-11033 (cf3502b) passed VBE compile. The next instance returned from Workbooks.Open and rejected the IsAddin read. The interval from the opening message to the rejection was 21m24s, with no split timings. RPC loss occurred during cleanup. EngineSmoke was never reached. The log does not identify a VBA stack.

The first Ribbon label called Tr, UiLanguage, Preference and Home. VBA eagerly evaluated the translated Require message before any label existed. The missing-key path called Audit then Home again. The previous 3943efc English-only loop did not access preferences. The fix uses lookup-only CachedLabel for diagnostics and publishes translations only after loading. The cold label check runs in EngineSmoke. Separate timers report stuck calls without touching Excel, killing processes or replaying Open. These are warnings, not hard timeouts. Root cause confirmation requires Windows.


Build 19836-24667 on d1f78ee stopped at VBE compile before smoke tests. SheetAudit was active. No selected line or compiler message was recorded. The new static guard rejected the old archive at SheetAudit.bas line 153. ReferencePreview(1)(3) can invoke a function expecting a Range with a number. The preview now reads a checked collection through local variables. This is a probable cause pending Windows confirmation. Simulated COM tests exercise selection retrieval and preserve failed compile outcomes. The portable suite, 111 regression cases and review.cjs passed after the change.

The path-redacted owner log for 3943efc reached grid-ready twice, then the second style-control before error 13. The first moving range is undefined by design. ETGrid emits CVErr(xlErrNA), so the unused MIN/MAX assignment into Double can raise type mismatch. Source changes skip that assignment for linked automatic axes. This diagnosis fits the trace. The old log lacks a precise Erl. Keep the historical component checks and the separate copy workflow checks. Do not remove assertions.

Portable seed 121 returned 100 valid readings, Dashboard index 1, 12 columns, mean 100.35683 and D2 delta 0.5 after B2 +50. The two-group negative control gives 1. Capability tests cover 60 seeded Cpk/Ppk pairs, normal curve alignment, one-sided specs, constant input and staged budgets. No Windows crash dump was supplied. Previous context lifetime and budget corrections need cold and warm interactive verification.

## Validation ledger

- Implemented means editable source exists. Partial means the full planned method, UI or copy behavior still has gaps. See validation/Coverage.csv.
- Portable passed. tests/portable.py --regenerate, 47 fixture hashes, 200 seeded simulations, 70 new calculation routes, four supplied benchmark families, 146 searchable entries, synthetic OPC and icon negatives, COM simulations. 111/111 separate regression cases including 29 linked cases. Case sets overlap. Evidence lives in validation/portable.txt and validation/cases.json.
- Windows Excel validation pending. Current build, VBE compile, add-in load, smoke, UI, both decimal marks, live edits, crash recovery and performance.
- Windows Excel validation passed. No current revision evidence.
- Blocked in this environment. Excel desktop and Office COM are unavailable. No licensed AQL tables or proprietary reference applications were used.

## Resume

In the project root run `git status -sb`, `git log -5 --oneline`, `node tests/dashboard.cjs`, `python tests/portable.py --regenerate`. Check the newest Windows log against BUILD.json. Extract the new kit into an empty folder and run Build-EngTools.cmd. Check EngTools source, VBE compile completed, Completed Workbooks.Open, Completed candidate IsAddin, both decimal marks and BUILD PASSED in order. Watch for sample-empty-code and family-title-key, then capability-tables and capability-six-series. Check the 125-row Cpk and Ppk assertions and the working-family sequence. On failure retain the log and exact dialog text. After compile verify H09 linked Dashboard, E13 interactive Capability and C10 preview with both Cancel and OK. Follow ACCEPTANCE.md exactly. If no Windows evidence yet, work on I10 range and function support, I11 full fingerprint coverage and C11 jump navigation. Use validation/Manual-Excel.xlsx and keep completed owner sheets separate from the generated blank checklist. Run `python tests/feature_zip.py /tmp/new-cases.zip` using a new path, inspect every result and refresh evidence. Run `python tools/offline.py` and verify SHA256SUMS.txt before updating the single authorized Drive file. Do not publish.

## Applied skills

| Skill and source | Application |
|---|---|
| google-drive:google-drive • c6/google-drive | Locate plan by file ID, check folder and hash |
| cloud-environment:cloud-environment-runtime • c9/cloud-environment-runtime | Workspace and execution boundaries |
| systematic-debugging • c11/6b0e801d51f08191a1c76318ee1aa4dc/systematic-debugging | Reproduce inputs and isolate the first missing MR before changing code |
| quality-workbench • c11/6b0d444c221881919717cfe9e502cd0e/quality-workbench | Separate denominators, fit conditions and independent references |
| frontend-design • c11/6b0ee11d2aec8191b4e3c39863e0eeb4/frontend-design | Launcher layout, native Ribbon grouping, original icon review |
| excel-vba-addin • d746e69 .agents/skills/excel-vba-addin/SKILL.md | Trace callbacks through VBA, arrays and sheet output. Keep Windows evidence separate |
| ponytail • d746e69 .agents/skills/ponytail/SKILL.md | Reuse the existing bridge, chart renderer and packaging pipeline |
| verification-before-completion • d746e69 .agents/skills/verification-before-completion/SKILL.md | Re-run tests and verify distribution artifacts |

No separate dedicated code-review skill was discovered. Review included callback, payload, dependency, formula, negative input and scope checks. The skill-review package concerns skill content.
