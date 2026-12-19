# Office add-in security profile

Use for local Office automation, especially VBA/XLAM, RibbonX, COM, JavaScript hosts and their Windows build/test packages. Apply the actual approved product contracts; this profile is a review checklist, not a claim that a control or vulnerability exists.

| Risk surface | Static review | Safe verification / required evidence |
| --- | --- | --- |
| Source integrity | Explicit workbook/sheet/range ownership; copy/transaction policy; no unintended ActiveWorkbook/Selection fallback; formula and chart references | Snapshot source and unrelated open workbooks; repeat workflows; compare semantic data, formulas and relevant metadata before/after |
| Workbook ingestion | All open/import paths; scoped AutomationSecurity, UpdateLinks and read-only behavior; XLM and external connections separately | Open synthetic macro-bearing and external-link fixtures in isolated Excel; verify benign markers are not triggered, no unauthorized refresh; restore prior settings on success/error |
| External files | Save/export, overwrite/delete, paths, traversal, collisions, locked files, temp cleanup | Use a dedicated temp root and sentinel files; confirm no silent overwrite, unrelated changes or out-of-scope writes |
| Execution boundaries | Shell, scripting, COM, WinAPI declarations, DLL search/load, dynamic evaluation, input serialization | Trace controllable inputs to privileged operations; prove text is treated as data where intended; no arbitrary or unnecessary execution |
| Confidentiality | Network requests, links, logs, clipboard, telemetry, shared folders | Offline smoke and scoped process/network/file observation; no unauthorized transmission or credential disclosure |
| Global Excel state | Calculation, EnableEvents, DisplayAlerts, AutomationSecurity, ScreenUpdating, error/cleanup handling | Inject benign failure; verify original settings, open workbooks and unsaved user work remain intact; use isolated process for timeout recovery |
| Dependencies | Exact versions/hashes of JS, Python, DLL, COM and OS components; runtime vs developer-only inventory; bitness and support status | Match actual loaded components to vendor advisories; record unavailable coverage; do not infer binary safety from an npm/Python scan |
| Input/resource safety | Malformed CSV/JSON, formula-like text, invalid/merged/protected ranges, size limits, cancellation, error paths | Synthetic edge cases and agreed workload sizes; safe failure without unintended execution or data loss |
| Installation | Add-in registration, startup/registry/files, privileges, trust settings, rollback and uninstall | Clean install/uninstall/reinstall on target Windows/Excel; no global macro-policy weakening, unnecessary elevation or unexpected persistence |
| Release package | Actual XLAM vs exported VBA; expected components; build inputs and licenses; integrity manifest | Inspect Office package without executing macros; compare normalized exported VBA/modules and package inventory; SHA256 plus Defender or approved scanner; verify final package and tested revision correspond |

## Verification notes

- Do not open unknown macro files on a production workbook or disable security controls to make a test pass. Use authorized synthetic data, isolated Excel and a disposable directory. Programmatic VBA macro disabling does not disable Excel 4.0 macros; assess XLM separately.
- Inspect source and distributed artifact. A package checksum binds bytes but does not prove safety or source equivalence. Distinguish expected Office metadata differences from executable differences.
- Use oletools/olevba for extraction and triage if available; treat suspicious keyword matches as leads, not findings. Use local secret scanning and version-matched vulnerability checks on actual supported manifests. For binary/OS dependencies consult vendor advisories separately.
- Optional Windows evidence: Defender, Process Monitor, TCPView or equivalent approved local instrumentation. Record observation window, process scope and limitations. No scanner result is a blanket assurance.
- Reuse existing functional/guard/repeat and performance tests only where their assertions actually establish a security contract. Add narrowly scoped cases to the existing harness; no separate framework required.
- Never count BLOCKED or unexecuted Windows tests as PASS. On a corrected release candidate, rerun affected contracts plus agreed complete regression. Preserve the last known-good release and its evidence.

## Authoritative starting points

- Microsoft [Application.AutomationSecurity](https://learn.microsoft.com/en-us/office/vba/api/excel.application.automationsecurity) and [Workbooks.Open](https://learn.microsoft.com/en-us/office/vba/api/excel.workbooks.open)
- Microsoft [Office macro security guidance](https://learn.microsoft.com/en-us/deployoffice/security/internet-macros-blocked)
- Microsoft [Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon) and [TCPView](https://learn.microsoft.com/en-us/sysinternals/downloads/tcpview)
- [oletools](https://github.com/decalage2/oletools), [OSV-Scanner](https://github.com/google/osv-scanner), [Gitleaks](https://github.com/gitleaks/gitleaks)
