> Historical revision 90b15aad5794. Use [current retest instructions](QA-90.md) for the new build.

# EngTools 1.0 · QA correction and Modular Ribbon V2

This is a Windows retest candidate based on **106ff5742f75**. BUILD.json identifies the source revision. SHA256SUMS.txt covers the packaged files. The XLAM digest is recorded separately in dist/BUILD.json after a successful local build.

## Windows run order

1. Extract the entire ZIP to a fresh writable folder on the synchronized drive. Keep the previous kit and results separate. Run **Build-EngTools.cmd** and wait for **BUILD PASSED**. The runtime is included. Do not open the new XLAM yourself for automated runs.
2. Open Command Prompt in the extracted folder. Run **Run-EngTools-Tests.cmd failed --qa-delta**. This schedules 215 cases and 16 benchmark runs using the original 30 failures, 82 blocked cases, and 103 related cases. It needs no previous checkpoint. All cases start at NOT RUN.
3. Check **Results** at the end. Save the ZIP and retain dist/Validation. A nonzero exit is expected for unresolved cases. Use **Run-EngTools-Tests.cmd resume** for an interrupted pass on the same digest. Address failures before treating the build as a release candidate.
4. Run **Run-EngTools-Tests.cmd full** for 438 fresh cases plus 16 benchmarks on the final build. Record manual checks separately. Any changed source requires a fresh build and another full regression. Follow [the runner guide](RUNNER.md) for evidence paths and recovery.
5. For visual checks only, load the resulting dist/EngTools.xlam in a separate Excel session with synthetic data. Verify 1366×768 and 1920×1080 at 100%, 125% and 150%, each with English, Vietnamese and Simplified Chinese Ribbon labels. Record screenshots and version information with the matching SHA-256.

### Native UI checklist

- With fresh preferences only EngTools appears. Verify nine menus plus shortcuts. Check that the Settings menu can show each optional tab independently. The four workspaces are Main only, Productivity, Quality and Show all. Switch back to the main tab before hiding an active workspace. Restart Excel to verify persistence. Inspect the blank group footers, native collapse, icons and clipping.
- Compare Explorer and Help in both English/Vietnamese and English/Chinese independently of the Ribbon language. Search localized names, Cpk and GRR. Confirm no internal IDs or tool counts are exposed. Exercise Favorites, Recent and shortcut assignment. Review all five Help topics, available examples and input instructions.
- Select a range on A, run a calculation, edit the data on A_01, select the updated input there and repeat. Verify A_02 uses those edits and leaves A and A_01 intact. Check chart series, hidden helpers and formulas on the current working copy. Switch decimal separators and reopen the file with the add-in loaded.

## Ticket ledger

| Ticket | Change | Evidence still needed |
|---|---|---|
| T01 | Combine selected source sheets in workbook tab order. Check the full row multiset and source coordinates separately from order. | Excel 100 and 50,000 rows, including repeat with a prior result selected |
| T02 | Enumerate worksheet properties by position. Require one exact alias and reject collisions. | Excel metadata and repeat |
| T03 | Use General before formula assignment. Check actual formulas and evaluated values. Guard empty reference conversions. | Excel formula suite, validation, closed external source and retained formatting |
| T04 | Select the baseline explicitly, capture the reply, use stable history property keys and accept legacy names. Ignore identical updates and reject changed readings for matching order keys. | Excel freeze and two updates including a changed reading |
| T05 | Compare seven pre-edit and post-edit components against supplied 10-part and 1,000-part constants. Check formulas, series and repeatability guidance. | Excel MSA cases and all four MSA timings |
| T06 | Limit conversion to selected numeric fields. Keep textual IDs. | Excel locale checks |
| T07 | Pair by source row, list incomplete pair counts and row numbers, require two complete pairs. | Excel scatter and exclusions |
| T08 | Keep missing children separate from a literal missing label and check parent totals. | Excel chart and parent filtering |
| T09 | Partial. Added independent probes, negative inputs, rendering checks, previous-copy runs, format and property checks. | See open contracts below |
| T10 | Implemented the supplied layout, localized labels and PNGs with native controls, four independent tab preferences and saved presets. | Native rendering, callbacks, persistence, DPI and language checklist |

## Evidence and limits

The [original Windows ZIP](private-link-removed) remains unchanged. It recorded 326 PASS, 30 FAIL and 82 BLOCKED plus 8/16 successful benchmark runs. Metadata and historical case statuses are in tests/qa. No historical PASS is credited to this build.

[DeltaRetest.csv](validation/DeltaRetest.csv) preserves prior results, selection and original expectations for all 438 seeds. It includes each of the 82 extra contracts. Filter the review column for outstanding work. [RunnerCoverage.csv](validation/RunnerCoverage.csv) lists the 99 functional contracts eligible for automated checks and 47 requiring more work. There are also five repeat paths still blocked for binding, undo, settings transfer, examples and localization. For incomplete cases inspect the named contract, capture inputs, actual output and diagnostics and retain BLOCKED until the full requirement is met. Do not edit the baseline to change a result.

The runner checks predicates on the production XLAM, including selected synthetic probes through the internal engine. It does not simulate every physical interaction. Protected-workbook and cancellation tests remain generic for some tools. Full PDF inspection, restart persistence, some statistical methods, advanced file operations and live refresh still require implementation or verification. No current Windows build, performance or visual result is claimed.
