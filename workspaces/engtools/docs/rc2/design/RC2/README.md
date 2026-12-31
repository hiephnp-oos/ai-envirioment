# EngTools v1.0 — RC2 correction and verification batch

**Owner decision:** approved functional corrections, change-based testing and targeted Output UX refinement on 2026-12-19. **Release state: HOLD.** This package contains ChatGPT-authored triage, test-selection and presentation specifications; not executable production changes or new Windows results.

## 1. Exact inputs and scope

Private Drive project: `6. Codex/1. Engtools Add-in`.

- Current source revision: `098e68ca6ce0c10ccafedcdea3b78e415498b6ddf0b41d6d7a32963134270f6e`.
- Actual tested XLAM SHA256: `f73bfb131e00bc94cd2a5f6923efc67294787e79b3e6672d1997f337210b87cc`. Both QA and Full archives identify this binary; archive CRC checks passed.
- Current candidate source/package: use `Engtools-v1.0.zip` from From Codex, and reconcile the source and actual tested XLAM with the manifest before editing. Preserve a recoverable copy of this revision and the earlier rollback. Do not modify the tested binary or archived evidence in place.
- Full evidence: private-link-removed
- QA evidence: private-link-removed
- Earlier combined security action register: private-link-removed
- Approved Help V3 assets: private-link-removed
- Use the existing `security-audit` skill in `.agents/skills/security-audit` in AI Environment, with Office profile and delta review against the established baseline. Do not publish EngTools source/data/evidence to that public repository.

Full: 424 PASS, 2 FAIL, 12 BLOCKED, 0 NOT RUN / 438; 16/16 benchmarks PASS. QA: 108 PASS, 3 FAIL, 12 BLOCKED, 315 NOT RUN / 438; 16/16 benchmarks PASS. Both show C01 and C07 failures; I13-repeat fails in QA but passes in Full. 15 distinct unresolved cases (13 tools) are the starting list, not the complete impact set. `CaseTriage.csv` contains all 15 and the independent checks required. Do not edit the old result files or retroactively relabel any case PASS.

Preserve the 146 approved tools, current Ribbon structure and Help V3, English primary + VN/ZH secondary, existing numerical methods and data contracts, one owned working copy per workflow, A_01/A_02 naming, native Excel charts, no overwrite and rollback protections. No new architecture, dependency, features, mass rewrite or speculative refactor. Escalate a genuine contract conflict rather than reducing requirements.

## 2. Execution order

1. **P0 functional/data-safety:** resolve C01 test locator independently of the product, C07 classification, I13 intermittent focus failure, E15 verdict, I11 positive undo and I13 standalone reopen. Inspect actual source call paths before patching. Keep existing negative guards and independent numeric oracles.
2. **P0 security:** reassess earlier SEC-01..07 controls against current source/diff; produce targeted dynamic evidence and close all material security blockers. See section 5.
3. **P1 acceptance:** implement independent assertions and evidence collection for other BLOCKED contracts in `CaseTriage.csv`. Automate all feasible Windows tests in the existing runner. Bundle remaining real visual/interactive observations in one assisted run; avoid asking the owner to test all 146 tools manually.
4. **P1 Output UX:** apply the five authored patterns and exact tool-ID mapping in `OutputUX.json` and the localized copy in `OutputStrings.json`, using the existing renderer/form/string-table architecture. Do not redesign Help/Ribbon or rework numerical engine. Make only required changes. If a summary value is not supported by existing data/contracts, do not invent it or expand scope.
5. **P1 test selection:** add `smoke` and `delta` modes as described below; preserve `full`, `qa`, `failed`, `resume`, `group` compatibility. Run portable checks, package checks and impacted regression before delivering one candidate. Return the new build and execution instructions. Windows execution remains external to Codex unless it actually has the target Excel runtime.

## 3. Change-based Windows regression — implement in existing runner

### Modes and plan selection

| Mode | Purpose |
|---|---|
| `smoke` | Lightweight startup/artifact/route checks and representative tool functional tests (all nine groups), plus applicable critical guards. No unconditional benchmark sweep. |
| `delta` | Union of unresolved prior failures/blocks (including intermittent cases), impacted tools and relevant guard/repeat cases, and smoke coverage. Run once per intermediate candidate. |
| `failed` | Preserve targeted retry, using actual case history; include known intermittent cases until resolved. |
| `group` | Preserve one-group diagnosis. |
| `full` | Fresh complete 438 + 16 benchmark suite for final release candidate, or when broad impact cannot safely be bounded. |
| `qa` | Preserve backward compatibility; explain its packaged baseline behavior. Do not require qa then full for every candidate. |
| `resume` | Resume only the same interrupted plan and exact source + XLAM hash. Do not reuse progress across builds. |

`DeltaSeeds.json` records current exact 15 unresolved case IDs and their 13 tool IDs, 12 representative minimum smoke tool IDs (all A–I groups), and the 24 manual-input IDs. Treat it as a current baseline seed, not a hardcoded future failure list. Select all three kinds for each affected tool unless the unchanged dependency/contract analysis justifies narrower selection. Future selection is driven by the latest independently reviewed evidence and source/manifest diff. Preserve all 438 case definitions and independent expected values. Deduplicate the union before execution, and print the planned count, case IDs, selection reason, benchmark scope, baseline identity and candidate identity.

Compare actual file hashes from verified source manifests, test fixtures/expected contracts, route ownership and transitive shared dependencies. Maintain a small explicit dependency map; record exclusions and reasons, fail closed on unknown files or missing manifests. Shared changes to Commands/Working/Runtime, common report or parser paths, global state, localization, help/ribbon routing, and safety/installer paths require expansion to all impacted tools/guards; if safe impact analysis is impossible, use group/full. UX changes shared by many tools may require broad retest for this candidate. No target reduction promised until source diff is available.

Select affected benchmark families only on intermediate performance-relevant changes; retain all 16 at final gate. Non-performance changes still require applicable data safety and startup checks. Do not silently skip required manual checks, package verification, security checks or UI checks. No pass inference from history across binaries: unexecuted cases are `NOT RUN`, not PASS; preserve a separate historical evidence field. Report plan vs actual, case duration, counts, exact hashes, environment, and scope. An interrupted run must not become full or release-approved. Add portable unit tests for deterministic selection/deduplication, missing history/unknown dependency fallback, shared-module widening, intermittent failures, unchanged build resume, hash mismatch rejection, and no inherited PASS. Reuse existing checkpoint and output mechanisms, not a new framework.

Update the Windows runner's default evidence destination to existing sibling `From Codex` under the authorized project folder when it is available; preserve explicit `ENGTOOLS_RESULTS_DIR` override and safe local fallback. No overwriting prior reports. Preserve both QA and Full archives (I13 intermittent evidence).

### Owner workflow

- Intermediate candidate: run `Run-EngTools-Tests.cmd delta` **after implementation supports it**. `delta` includes smoke; don't require separate duplicate runs. Fix/retest only actual scope.
- Candidate with unresolved P0, missing security verification, or failed delta: HOLD, not final full.
- Final unchanged candidate: run `Run-EngTools-Tests.cmd full` once; collect assisted checks and security evidence for that hash. If a production patch changes the XLAM, final evidence must bind the new binary.

## 4. Output UX — authored design, not a new architecture

The supplied mapping contains all 146 unique IDs: 16 direct, 27 data, 18 audit, 79 analysis, 6 file. These are **primary presentation types**, not a reclassification of implemented scope. Composite workflows follow actual downstream output. Preserve existing per-tool requirements, including direct navigation with no new data sheet for B09 and explicit example loading for I17. Do not add extra sheets merely to announce results.

Use existing report components and palette (`OutputUX.json` tokens). Keep the original/working data area, existing owned report lane, existing live formula bindings, chart anchors and numerical precision. Avoid broad layout changes that invalidate print ranges, references or fixtures. Do not insert columns/rows into source; preserve original data and user-owned shapes/names. Reuse native chart/shape objects, existing `Tr` system, existing dialogs and status bar; no new UI library. Validate report position via actual owned report metadata/headers and selected bounds, not fixed guesses. Never change test expected numbers to match a redesigned visual.

- **Direct (A01/A11/B09/B14/etc.):** actual selection/navigation/launcher; optional short completion feedback, no new sheet just for confirmation. Do not lose requested selection to a general result navigation action.
- **Data (A05/B06/etc.):** owned A_01 table; compact summary of actual changed/rejected/excluded counts only if supported; change log/details as already required. Keep source and target clearly distinguished. For workflows, one copy for the entire sequence.
- **Audit (C01/C07/C12/etc.):** visible summary, then findings with address, classification and evidence; affected cells and finding count distinct where relevant. Internal jump links only where supported/required. No misleading positive verdict from a partial scan; identify unknown scope.
- **Analysis (SPC/MSA/Capability/Pareto/etc.):** title and study/source, key metrics when applicable, method/assumptions/validity and verdict, then charts and detail tables. Retain chart-first layouts and report lane conventions. Show withheld reason in the visible/printable result before detail tables; do not color invalid studies as green/acceptable. No invented metrics or universal pass thresholds. Distinguish live reports that require EngTools from snapshots; standalone output must retain existing contract.
- **File (B10/B11/B15/I13/I14/etc.):** truthful exported/failed/skipped counts and destination; no success dialog for routine completion unless location/result otherwise inaccessible. Errors explain recovery; no raw readings or full private path in diagnostics. Do not show success for partial/failed commit. Export/print checks remain mandatory.

### Interaction and accessibility

Use existing palette, readable 10 pt body and 14 pt title with restrained KPI emphasis. Avoid clipping, overlap or off-screen verdicts; wrap long multilingual labels; verify actual 100% and 125% DPI and compact windows where feasible. Status text plus color; never color alone. Keep keyboard focus valid (visible, enabled controls only). For regular successful owned report creation, navigate safely to its result anchor on that working copy after restoring Excel global state; keep an easy way back to the input area using existing navigation or internal link. Do not change direct-selection output or active workbook on failure/cancel. No unexpected selection of hidden/VeryHidden sheet or unrelated workbook. Use exact authored action names for B07 Stack/Unstack, G01 Paired/Independent, all/visible-row choice, and explicit Cancel. Use modal confirmation for destructive operations/unsafe choices only; default safe/cancel. Preserve explicit preview and existing safety confirmation. StatusBar progress must be restored on success, error, cancel, and nested operations; preserve prior state. Add error recovery text via existing string table without leaking private inputs. All UI strings and placeholders in `OutputStrings.json` are supplied authored content; preserve EN/VI/ZH placeholder parity. Do not write new unrelated Help entries. If verified behavior changed, provide exact minimal Help text delta for ChatGPT review instead of regenerating catalog.

### UI acceptance

Record output evidence for representative direct (A01), data (A05/B07), audit (C01/C07), analysis (E13/E15, F03, H04), file (B10/I13/I14) and composite workflow. Verify source unchanged, correct owned copy count, report anchor visible, appropriate feedback, real metrics, preserved charts/print areas/live behavior, readable warnings, keyboard focus and cancellation. Reuse existing evidence harness with actual synthetic inputs. Native Excel screenshots and interactive observations remain distinct from portable validation. For I17, test all Help entries, 122 loader examples and actual 24 manual-input workflows in both languages; retain 48 ID-language records. A teaching preview is not proof of executable workflow. If a requirement cannot be satisfied in agreed scope, request explicit owner disposition, not silent PASS.

## 5. Security / release blocker closure

No blanket claim of vulnerability-free product or security clearance. The earlier SEC-01..07 register remains the acceptance basis. The current Full and QA reports show `chakra.status=UNVERIFIED` with `PermissionError` in all 12 Full and 6 QA Excel sessions. This is **unverified DLL identity**, not proof of malicious DLL or product calculation failure. Current `tools/rc_verify.py::chakra_identity` queries the owned PID through Windows PowerShell and collapses exceptions to a class name. Diagnose whether executable launch, module access, process rights or another step was denied; capture sanitized stage and error. Use authorized least-privilege local verification to prove the actual loaded module, exact path, version, hash, valid publisher signature and OS patch state. Do not disable Trust Center, Defender, UAC, or weaken system policy to force a PASS. Do not substitute expected System32 DLL identity for observed module identity. If normal verification remains blocked, provide a legitimate authorized assisted check or leave UNVERIFIED/HOLD.

Recheck previous resource/intake limits, file commit/no-clobber, actual bundled Python/pywin32/Windows dependency versions, scoped macro security on reopen, package/source/binary correspondence, local security scan, safe installation/rollback and positive+negative undo. Distinguish verified implementation from runtime/installer evidence. Provide current delta security finding register with severity, exact file/line, observed evidence, closure test and residual risk. Critical/high security findings and material data-safety gaps are release blockers. The build/source hash match and all 146 guard cases passing are useful evidence, not sufficient security proof. Reuse already verified results only where logically applicable; final Windows security/assisted checks must identify final candidate.

## 6. Deliverable and exit criteria

Publish one candidate `Engtools-v1.0.zip` (with prior version recoverable), revision/SHA256 manifests, concise change report covering each case, security action and output UI impact, test selection report, updated runner/instructions, and portable results. Put package and evidence in `From Codex`. Do not claim Windows execution, implementation acceptance or release if not actually verified. Keep ChatGPT as independent acceptance reviewer and owner as final approval authority. No additional scope expansion. Final gate: 438/438 fresh verified independent cases, 16/16 benchmarks, no unresolved material security/data-integrity blocker, actual native Help/output/tooltip verification and all required assisted evidence for exact final XLAM, plus owner approval.

`Validation.json` only confirms package/evidence checks, complete mapping and localized placeholder parity performed by ChatGPT. `OutputUX.json` and `OutputStrings.json` are design/data handoff assets, not tested VBA integration. `CaseTriage.csv` contains source-grounded diagnoses and evidence requirements; C01 harness mismatch is strongly evidenced but must be reverified, C07 needs root-cause patch, I13 cause remains unknown. PDF screenshots/readability, Windows security actions and final interactive observations have not been independently validated here.
