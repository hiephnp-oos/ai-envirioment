# Development history

## Cleanup and evidence recovery after a426d5609082

B13 retains supported formulas, local names and print areas. I11 excludes named copies. The runner validates archives locally before publishing and can recover completed checkpoints without Excel. QA retest now targets 41 tools. See [QA-A4](QA-A4.md) for the assisted checklist and limitations.

- After 7c4b36e7003b, Help uses the widest row for each preview grid. A09 and A12 protect formulas, A11 covers selection only, and recoverable tool errors no longer count as Excel startup failures. Windows retest pending.

- [After 90b15aad5794](QA-90.md) updated A10, B02 and D07 checks, added QA Delta Retest, expanded statistical and workbook checks, restored localized footers and integrated the supplied bilingual examples in ToolFinder. Windows verification remains pending.

- [QA delta from 106ff5742f75](QA-DELTA.md) corrects Excel fixture setup, independent MSA and file assertions, ID conversion, incomplete pairs, missing child categories and historical updates. Adds Modular Ribbon V2 and a targeted Windows retest. Current Windows validation pending.

- Added the four-mode Excel runner, SHA-bound checkpoints, failure evidence, benchmark timings, portable runner tests and five Help topics. Expanded Load Example to 122 tools. Filter by List now rejects an empty lookup list. Ribbon XML and icons remain unchanged.

- 3943efc was the baseline. Its Windows log reached the second linked control chart and failed with VBA error 13.
- b4d1633 guards automatic axes against an undefined first moving range. Added a controlled mean-delta test and safe checkpoints.
- 0b29435 introduced family numbering, local inputs, report offsets and copy smoke checks.
- 3e0401d added the 146-ID registry, native search and preferences, analysis routes, local example data, audit helpers and independent benchmarks. Retired template and engineering commands left the active Ribbon.
- The subsequent changes preserve theoretical limits, check user-supplied AQL plans, package the checklist, and stage the single offline distribution. See BUILD.json for the exact source revision.

- After d1f78ee, removed ambiguous C10 preview indexing, added a static regression guard and recorded the build revision and more precise VBE failure diagnostics. Windows confirmation pending.

- After cf3502b, broke the translation and audit recursion during Ribbon startup. Added cold translation smoke coverage, timed Open and IsAddin diagnostics and a simulated blocking read. Windows recheck pending.

- After 4fb5420, handle unassigned worksheet CodeName when starting a family, test sample identity, and distinguish counter, run tag and engine guard errors. Windows verification pending.

- After 116adb3, expose A–I and nine direct audit, exploration and statistics actions. Add bilingual Help, separate example lines, keyboard navigation and a stable window caption. Keep the existing Cpk and Xbar-R routes.
