# EngTools 1.0 source
[Histogram · Thử bản cột tô màu và thước dung sai](docs/HISTOGRAM-VI.md)


[Capability · Kiểm tra sự cố Excel, chế độ Ctrl và mẫu 125 điểm](docs/CAPABILITY-AUDIT-VI.md)

[Hướng dẫn SPC trực tiếp, Cpk và Sample Data](docs/QUICK-VI.md)

[Hướng dẫn cài đặt và kiểm toán Settings](docs/AUDIT-VI.md) · [53 commands](docs/COMMAND-AUDIT.csv)

EngTools builds an offline Excel add-in. Start with synthetic data. Windows Fix 2 passed a limited smoke test. Full Excel acceptance and the new icons are pending. Read [status](docs/STATUS.md) and [release notes](docs/RELEASE.md) before using the results for decisions.

## Windows PC without Python

Download **EngTools-Windows-x64-Offline.zip** and extract the whole archive to a fresh writable folder such as C:\EngTools. Double-click **Build-EngTools.cmd**. Keep runtime next to tools. The kit includes a private CPython 3.13.17 x64 runtime and pywin32 311. No system Python, pip, internet connection or administrator installation is required. The kit leaves the Windows PATH unchanged. It still requires desktop Excel, Chakra and the authorized VBA access described below. A successful build writes dist/EngTools.xlam. If a build fails, check dist/build-*.log. The optional command Build-EngTools.cmd --check-runtime tests only the bundled interpreter and module paths.

The standalone source ZIP excludes runtime files. To reproduce the separate offline kit on a connected build machine run `python tools/offline.py`. The packager verifies the upstream SHA-256 values before copying the runtime and licenses.

## Build from the source-only ZIP on Windows

1. Extract the entire ZIP to a new, short local folder you can write to. Keep the source tree together. Use 64-bit desktop Excel with VBA, 64-bit Windows, Command Prompt, and 64-bit CPython 3.10–3.14 including the Python launcher, pip and venv. The PC needs the Windows Chakra JSRT library (`chakra.dll`), ADODB.Stream, MSXML 6, Microsoft Forms and Scripting Runtime. The builder creates a separate Excel instance. Use a build account with no startup workbooks or add-ins.
2. Use an authorized development machine where **Trust access to the VBA project object model** is permitted for building and local test macros may run. If Office blocks downloaded content, verify provenance and follow your organization's approved review or signing procedure. The scripts leave registry, macro policy, Protected View and Trust Center settings alone. Do not bypass a policy block.
3. Double-click **Build-EngTools.cmd** from the extracted root. It selects an interpreter, installs pywin32 311 into an isolated temporary environment and starts tools/build.py. No module imports, Ribbon edits or form design by hand. The build may need a few minutes. If the log ends with a failure, keep the specific exception, Excel version and build log. Redact usernames and paths before sharing.
4. On success find **dist/EngTools.xlam**, a SHA-256 value and a uniquely named build log in dist. An existing add-in blocks replacement. Move the old build to an archive folder before rebuilding. The builder checks source callbacks, ZIP relationships, both locale settings, a small inspection report, its chart, formula-safe text and the reopened report. It does not install the candidate.
5. For offline setup on a connected Windows machine with matching Python version and architecture run `py -3.12-64 -m pip download --only-binary=:all: --dest wheels pywin32==311` using the applicable launcher version. Transfer the wheels folder next to the CMD file. When wheels is present pip uses only that directory. No other Python packages are required for building. Temporary EngBuild folders under %TEMP% can be removed after the command exits.

## Install, upgrade, roll back and remove

Use a separate test account. Store the verified XLAM in a stable per-user location approved for Excel add-ins. In Excel choose File → Options → Add-ins → Manage Excel Add-ins → Go → Browse, select the XLAM and enable EngTools. Restart Excel. The installed XLAM contains the scripts, strings and template workbooks. End users need neither Python nor access to the VBA project. If Chakra or an Office dependency is unavailable the smoke test must pass on a supported PC before deployment.

Before upgrading, close Excel, back up the installed XLAM and %LOCALAPPDATA%\EngTools\Presets. Install the tested replacement at the same path after archiving the prior version. Restart and run the reordered example. Roll back with Excel closed by restoring the previous XLAM and its matching presets. To remove, clear EngTools in the add-in dialog, quit Excel and remove the installed copy. Retain presets and logs unless you intend to delete them. Never replace a source workbook with a generated report.

## First run

Open tests/fixtures/n5.xlsx. Select A1:H6 including the header. Choose EngTools → Run → New Run → Yes. Select columns in the picker. Open More options for additional fields. Use the exact header for a mapping, leave an optional mapping empty to omit it, and separate column lists with a vertical bar. Review unit, characteristic, lot, machine and supplier. Continue to Preview. The expected mean is 10 and the sample standard deviation is 1.58113883008419. Continue to make an unsaved report. Save it as .xlsx. Save Preset stores the last validated configuration even after cancelling at Preview. Name it Weekly. Restart Excel and use Run Preset with reordered.xlsx. If headers changed, edit the displayed mappings before continuing. Check Exceptions and Run Info each time.

See [command guide](docs/GUIDE.md), [Excel checklist](docs/EXCEL.md), [validation workbook](tests/Excel-validation.xlsx) and [matrix](docs/MATRIX.csv). The templates directory also contains standalone macro-free workbooks.

## Reproduce in the source directory

Portable tests require Python 3.11 or later, openpyxl 3.1.5 and Node 18 or later. No npm packages. From the root run `python tests/portable.py`. This runs production engine code in Node and inspects generated files without Office. For regeneration use Python 3.11–3.13 with the versions in tests/requirements.txt and run `python tests/portable.py --regenerate`. The committed hashes target the recorded environment. Tiny floating point or ZIP library changes can affect byte hashes on other platforms.

- `python tools/templates.py` regenerates standalone workbooks using docs/templates-spec.md and src/i18n/strings.json.
- `python tools/acceptance.py` recreates the blank Excel checklist and matrix. Store completed owner evidence separately.
- `python tools/package.py` recreates the source ZIP using only the named source trees.
- `python tools/check_xlam.py dist/EngTools.xlam` inspects the genuine package. `python tests/portable.py --xlam dist/EngTools.xlam` also tests broken copies in memory.
- After owner testing, `python tools/package.py --release SHA256` with the 64-character digest of the tested binary verifies and packages that binary plus notices and guides. This does not publish anything.

### Windows diagnostic build (Fix 2)

Extract the complete kit to a fresh writable local folder. Keep the CMD window open. The dedicated Excel window appears during smoke tests. Leave it for the builder and use Alt+Tab to check for pending dialogs if progress pauses. The log shows each sample report stage. If an error appears, capture the message and highlighted line before dismissing it. Only a BUILD PASSED line and the final dist/EngTools.xlam indicate a successful build. An interrupted run ending with ^C provides no final result.

## Native Ribbon icons
See [plan review in Vietnamese](docs/PLAN-REVIEW.md). PNGs are checked in, so Windows builds need no image tools. For design work only, redraw with Node 24 and sharp 0.35.5 using `node tools/icons.cjs`. For an unsigned Fix 2 copy with identical commands use `python tools/refresh_ribbon.py original.xlam new/EngTools.xlam ORIGINAL_SHA256` in a fresh existing directory. Generate a standalone interface simulation with `python tools/preview.py new/EngTools.xlam Ribbon.html`. This does not execute VBA.
