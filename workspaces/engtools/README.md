# EngTools v1.0

**RC2 · HOLD** — [Current change report](CHANGE_REPORT.md) and [Windows verification](docs/rc2/Windows.md) supersede historical status and earlier counts below. Source baseline 098e68ca6ce0. All new Excel checks are pending.

**Windows acceptance build • Excel Microsoft 365 x64 • English default**

Use synthetic data or a disposable workbook. This build is awaiting Excel verification. It includes the editable add-in, the pinned Windows build runtime, 146 catalog entries and the review materials. Feature completeness varies. Read [current status](docs/STATUS.md) and [limitations](docs/RELEASE.md) first.

## Build from Google Drive

1. Extract **Engtools-v1.0.zip** completely into a new writable folder under `G:\My Drive\6. Codex\1. Engtools Add-in`. Keep runtime, src and tools together. Ensure files are available offline.
2. Run **Build-EngTools.cmd**. The kit supplies private CPython x64 and pywin32. No system Python, pip, network or PATH change is required. Excel desktop, Windows Chakra and an authorized VBA build environment are required. Never lower security settings for this test.
3. Wait for **BUILD PASSED**. The runner opens **dist/EngTools.xlam** automatically. Do not reuse an older add-in of the same name or an incomplete candidate. The build refuses to overwrite a prior XLAM. If blocked, record the message and retain dist/build-*.log. A separate runtime-only check is available with `Build-EngTools.cmd --check-runtime`.
4. Run **Run-EngTools-Tests.cmd delta**. It includes smoke. Follow [RC2 verification](docs/rc2/Windows.md) for assisted checks and the conditional final full run.
5. Start at [manual acceptance](docs/ACCEPTANCE.md). Save results to your own copy of [Manual-Excel.xlsx](docs/validation/Manual-Excel.xlsx). Keep original evidence with the build it came from.

## Using the add-in

Select data with headers. Use the main EngTools menus or **Explorer** to search by name or alias. **Settings** controls four optional tabs, saved workspaces and the Ribbon language. Explorer and Help use English plus Vietnamese or Simplified Chinese independently. Load Example creates a numbered sheet for supported inputs. Select the tool again to run it.

A data run creates a new numbered sheet. The current safe copy path transfers the selected rectangle and preserves supported local arithmetic formulas. Check the formula warning before continuing. Edit local readings on a linked Dashboard, Capability, Pareto, Gage or live control report. Keep the add-in loaded for ETGrid formulas. Snapshot tables require another run. Never use an unverified result to authorize production or shipment.

[English Help](docs/validation/Help-en.md) • [Tiếng Việt](docs/validation/Help-vi.md) • [简体中文](docs/validation/Help-zh-Hans.md) • [Traceability](docs/validation/Coverage.csv) • [Changes](docs/CHANGELOG.md)

The numbered v1.0 scope in src/features.csv supersedes legacy specifications, previews, examples and older checklists. Historical code and fixtures for retired commands are retained for regression only. No template library or engineering menu is installed.

## Development

Use a development Python environment with tests/requirements.txt and Node 24 for the portable suite. Those dependencies are separate from building the XLAM. Run `python tests/portable.py --regenerate`, then `python tests/feature_zip.py PATH_TO_NEW_EVIDENCE`. Use `python tools/repack_rc.py` to reproduce this verified offline kit into an empty dist folder. BUILD.json identifies the source revision. SHA256SUMS.txt covers the payload.
