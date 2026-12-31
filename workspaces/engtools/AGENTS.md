# EngTools v1.0 | Codex Cloud

Implement the full source for EngTools in the current repository. The owner runs the Windows build and tests Excel manually. This supersedes the desktop-only r3 execution instructions. Start now. Read SPEC.md, DECISIONS.md, docs/FEATURE-COVERAGE.md, docs/REPOSITORIES.md and docs/STATUS.md. Preserve unrelated work and record progress after each module.

## Cloud assignment

- M0 creates the source tree, portable verification, fixtures and Windows build scripts. No Office, COM, Windows account, desktop session, UI automation or AccessVBOM preflight on cloud. Guard Windows imports and dependencies. Never stop at M0 solely because Windows is unavailable. Continue through M1–M6 without waiting for owner approval.
- Write complete editable VBA modules and form definitions, Ribbon XML, strings, workbook generators, Python reference tests and packaging scripts. Implement every required row, maintain a requirements-to-test matrix with independent columns for cloud evidence and owner Excel evidence. Do not ship placeholders.
- Run portable tests, static callback and dependency checks, XML checks, Python oracles, reproducibility checks and negative cases. Use synthetic data only. A Python oracle validates expected values, not the VBA result. Leave Excel checks PENDING until the owner supplies evidence. Never invent .frx, vbaProject.bin, screenshots or test passes.
- Give the owner a single Build-EngTools.cmd entry point in the generated source package. Test its cross-platform parts independently. On Windows it should find an installed 64-bit Python, prepare an isolated environment with pinned pywin32, call tools/build.py, report errors clearly and produce dist/EngTools.xlam and a build log. Document offline dependency setup too. Users must never paste VBA or construct forms. Do not change system security settings.
- Build on the user's Windows machine through Excel COM in a new owned DispatchEx process. Validate process ownership and scratch paths. Probe project access, create references, modules, forms and the strings sheet, save as XLAM, close Excel, embed Ribbon XML, verify package and reopen the candidate for a smoke check. Preserve unrelated sessions and prior builds. Revert changed application settings and release owned COM objects in finally. Never persistently register a test add-in. Never disable security controls. If project access is unavailable, give the precise build prerequisite and exit safely.
- Produce dist/EngTools-v1.0-source.zip with all source, Windows build entry point, instructions, notices, sample inputs, expected results, test evidence and owner checklist. Provide a reproducible command to recreate it from the repository. No claim of a validated add-in until actual Excel testing. Retain a separate release command for the tested binary and verify SHA-256 after packaging. Report remaining gaps honestly. No automatic publishing.
- Use the reference map as design input. Do not execute upstream installers or macros. Prefer independent implementation. Network availability is optional. The only bundled external dependency is VBA-JSON. Keep its license, embedded notices and recorded hashes.

## Windows builder safeguards

Use only isolated test inputs. Never attach to a running Excel session, close user workbooks, change registry, Trust Center or macro policies. Use unique scratch files and restore all application state. Check read-only targets, refuse overwrites, verify saved content and close only owned processes.

## VBA implementation

- Option Explicit, explicit types, Long row counters, named constants, small procedures, clear input guards. Validate workbook, sheet, range shape, headers, keys, row counts and units before changing state.
- Capture the source once. Qualify every Range, Cells, Rows and Columns reference. Prefer an explicit rectangular selection or `ListObject.DataBodyRange`. Handle empty tables, totals, filters, gaps and single-cell values. Never infer the dataset from one populated column, UsedRange or CurrentRegion alone. If using Find, set every search option and handle Nothing.
- Prefer array transforms and block writes. Preserve immutable original row IDs. Rebuild cached indices after structural edits or sorts. Delete bottom-up only on authorized working copies. Test adjacent removals, gaps and exception references.
- One cleanup path after state acquisition. Preserve the original error number, source and description before cleanup. Limit On Error Resume Next to a narrow expected probe or cleanup and restore the handler immediately. Never mask a failed save.
- Follow the brief for Unicode NFC, locale-independent parsing, unit aliases, data types, grouping and bins. UTF-8 via late-bound ADODB.Stream for JSON and logs. User-facing non-ASCII text comes from the string table defined in the brief, not from VBA literals. Use ChrW only for single symbols such as the micro sign. Never turn input into formulas or executable commands.
- Build forms from source in Excel with `VBComponents.Add(vbext_ct_MSForm)`, `Designer.Controls.Add` and CodeModule. Never synthesize .frx bytes. Keep exported .frm/.frx pairs together. No VBProject access at runtime.
- Treat presets and workflows as untrusted data. Validate allowed keys, types, schema versions and paths. Keep macros, arbitrary expressions and shell commands out of them.

## Local Windows Excel automation for baseline and expansion

On the owner's Windows machine these instructions take precedence over the cloud-only manual workflow.
1. Use existing Python, pywin32 and Excel COM by default.
2. Reuse the existing build and automated test harness before interacting manually.
3. Use Windows UI Automation for native UserForm controls where supported.
4. Batch operations in local scripts to reduce model interaction.
5. Return compact JSON or CSV summaries. Inspect detailed logs for FAIL or BLOCKED cases only.
6. Capture screenshots only for required visual acceptance or failure diagnosis.
7. Use Computer Use only when COM and UI Automation cannot verify the behavior.
8. Reuse compatible owned Excel test sessions. Isolate security-sensitive cases and preserve user workbooks.
9. Install no additional AI add-ins, MCP servers or automation frameworks without a demonstrated limitation of the existing stack.
10. Maintain these rules in AGENTS.md for future sessions. Preserve all assertions, independent oracles, test coverage, security controls, owner confirmations and release criteria for both 146 and 163 tools.
