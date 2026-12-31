# EngTools v1.0 — consolidated RC2 execution batch

**Single entrypoint.** Owner-approved functional corrections, security closure, change-based testing, output UX and native Help Center refinement. This is a design/QA handoff, not a built or Windows-validated add-in. Release remains HOLD.

## Inputs and precedence
- Work in the private Drive project `6. Codex/1. Engtools Add-in` and use the newest verified `From Codex/Engtools-v1.0.zip`. Baseline reviewed: source `098e68ca6ce0c10ccafedcdea3b78e415498b6ddf0b41d6d7a32963134270f6e`, tested XLAM SHA256 `f73bfb131e00bc94cd2a5f6923efc67294787e79b3e6672d1997f337210b87cc`. If the package has changed, reconcile manifests and evidence before applying any correction. Preserve rollback and test archives.
- Read `RC2/README.md`, `CaseTriage.csv`, `DeltaSeeds.json`, `OutputUX.json`, and `OutputStrings.json` in `RC2/`. They are byte-identical copies of the previously approved RC2 batch. Do not weaken their numerical, functional, security or data-safety acceptance contracts.
- Read `NativeUI.md`, `NativeLayout.json`, `NativeUIAcceptance.csv`, and `references/office-vba-ui.md` for the Help-specific correction. These supersede only the earlier Help UI presentation/interaction details and the earlier RC2 instruction not to touch Help. Existing Help V3 content, 146 tool IDs, 343 Ribbon mappings, English plus VN/ZH, native architecture, and other approved features remain unchanged. Reuse the prior Help V3 authored data already integrated; do not regenerate translations.
- Earlier source evidence: Full archive private-link-removed ; QA archive private-link-removed ; prior security register private-link-removed .
- Use the existing security-audit skill in AI Environment. The Office profile is an instruction-only reference; no dependency installation or build-tool migration. No private EngTools data in the public AI Environment repository.

## Order of execution
1. Verify exact source/package/evidence identity and triage the 15 unresolved cases from QA+Full (13 tools). Address C01 harness locator, C07 visibility classification, I13 intermittent focus, safety and missing evidence. Check genuine contract conflicts instead of hiding them.
2. Close SEC-01..07 evidence gaps and review any proposed Windows mouse-wheel implementation before adding it. Do not weaken system or Excel security. If safe actual wheel delivery cannot be established, keep fallback navigation and mark the wheel requirement BLOCKED; no release claim.
3. Apply authored Output UX mapping and localized text, then the native Help correction. Reuse existing renderers, layout builder, control IDs, catalog, route, input and cancellation behavior. No unrelated engine, Ribbon or architecture redesign.
4. Implement change-based `delta` (includes smoke) and applicable native UI tests in existing runner. Preserve all 438 cases, independent expected values, 16 benchmarks and final full gate. Update outdated *visual* assertions in FormSmoke explicitly, not functional/numerical expectations. Use dependency-aware scope, not a fixed test count. Record unrun cases as NOT RUN, not inherited PASS.
5. Run portable source/package/tests available in Codex. Deliver one new candidate and exact revision/hash, change register, selection plan, evidence, and concise Windows commands. Mark every unexecuted Windows/UI/security check honestly. Do not start a separate build for Help. Place deliverables in `From Codex` with rollback preserved.

## Owner run and release gate
- Intermediate candidate: `Run-EngTools-Tests.cmd delta` only after the mode is implemented; no redundant qa+full sequence. Include focused assisted UI checks only where automation cannot prove real interaction. Widen to group/full if impact cannot safely be bounded.
- After delta, UI and security blockers are closed and no further production changes are needed: one fresh `Run-EngTools-Tests.cmd full` on the exact final candidate. Require 438/438 PASS, 16/16 benchmark PASS, native UI/hover evidence, closed material security/data-safety blockers, final source/XLAM identity and owner approval. Any new production edit invalidates exact-final-build evidence as applicable.
- Output filename: `Engtools-v1.0.zip`. Preserve previous candidate and all evidence. ChatGPT independently reviews results; do not self-approve release.
