# Cleanup and evidence recovery

[Windows baseline a426d5609082](private-link-removed) recorded 396 PASS, one FAIL (B13-functional), 41 BLOCKED and 16/16 benchmark passes. These are historical results. No Windows pass carries over to this candidate.

## Windows retest

Extract to a fresh writable folder. Use Microsoft 365 x64 with VBA build access. Run these commands from that folder in Command Prompt. Review each result before continuing.

1. `Build-EngTools.cmd` builds and smoke-tests the XLAM.
2. `Run-EngTools-Tests.cmd qa` runs 123 cases on the 41 affected tools plus 16 benchmarks. Check B13-functional, all I11 records and the Failures folder first.
3. `Run-EngTools-Tests.cmd full` runs 438 cases plus 16 benchmarks. Keep both ZIPs. Match the XLAM SHA-256 in BUILD.json when reviewing evidence.

B13 must preserve the original data, number format and conditional formatting. On A_01 verify General formatting, no conditional formatting, B2 formula =A2*2, local QAAmount at B2 and print area $A$1:$B$3. I11 must refuse deletion. Change A2 on A_01 to 6 and verify QAAmount becomes 12 while A stays at 10.

B13 supports the existing local formula subset within a single selection up to 100,000 cells. Sheet-local names and the print area must be absolute single rectangles entirely inside that selection. Unsupported formulas, references outside the selection, merged cells, spill ranges, dynamic names and print titles must stop cleanup. A failed preflight must leave only the original sheet. Never accept a values-only fallback. For positive I11 confirmation use only a disposable unsaved workbook and the I11-repeat steps below.

## Assisted review

Use a separate copy of [Assisted-A4.csv](validation/Assisted-A4.csv) per build. It preserves all 39 Functional and two Repeat blocks. The 16 Gap cases identify suspected missing behavior from code review. The 15 Evidence cases need more assertions or boundary fixtures. The 10 Observe cases require direct observation. For each row follow steps, compare with contract, and record observed behavior, evidence path, XLAM SHA-256, reviewer and manual status. Leave untested rows NOT RUN and inconclusive checks BLOCKED. Keep prior results and automated statuses intact.

## Recover a completed run

If the existing ZIP is readable and complete, keep it. To recover a missing ZIP from the new kit, use the original run directory containing checkpoint.json and its Failures folder.

```bat
Run-EngTools-Tests.cmd --package-only --from-run "H:\path\to\dist\Validation\timestamp"
```

This skips Excel and retains the original build identity and outcomes. An interrupted run requires resume with its matching build. An evidence ZIP alone is insufficient for recovery. The runner checks CRC and metadata locally before publication. It prints the local path and SHA-256. If publication fails or the destination already exists, use the validated local ZIP. Check Drive synchronization separately.
