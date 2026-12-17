# Session recovery — EngTools v1.0

Source implementation spans M0–M6. The owner’s next action is to run Build-EngTools.cmd on a supported Windows test PC. This workspace is an extracted source tree without a writable Git repository. No vendor macros, installers, Windows COM or Excel UI were executed in the cloud. Retain docs/RELEASE.md with the release.

| Stage | Source | Portable evidence | Excel owner evidence |
|---|---|---|---|
| M0 | tools/build.py, check_xlam.py, CMD and source packaging | Synthetic OPC positive and 10 rejection cases, vendor hashes and callback checks | PENDING genuine build, negative copies and smoke |
| M1 | Runtime, Commands, Storage, InputData, Reports, RunForm, core.js | Seeded row counts, Unicode collisions, inspection, locale and histogram checks | PENDING capture, rendering, restart and timing |
| M2 | files.js, intake.js, VBA exports | Read-only ZIP, CSV, stack, joins, fill, split and combine cases | PENDING actual files, locks, collisions and PDF |
| M3 | math.js and spc.js | Independent estimates, confidence intervals, constants, seven chart types, Nelson rules, staged and repeated updates | PENDING numerical run and chart review |
| M4 | quality.js and T17–T20 | Two statsmodels ANOVAs, Pareto grouping, cause and design checks | PENDING native diagrams, colors and controls |
| M5 | Engineering calculations, docs/templates-spec.md, tools/templates.py, T01–T16 | BOM, OEE, tolerance, conversion and workbook structure | PENDING formula recalc, print and reopening in Excel |
| M6 | app.js, workflows, dashboard, settings, package.py | Schema migration, invalid steps and weekly two-file logic | PENDING owner workflow, cancellation and lifecycle |

Evidence is in tests/evidence.txt, tests/reference and docs/MATRIX.csv. The source build is not a validated binary. Raw COM, Desktop UI, Excel numerical evidence, locale restoration, portability without the add-in, timing and installation remain PENDING. See docs/EXCEL.md and tests/Excel-validation.xlsx. Follow up on Windows failures in the relevant source module and add regression cases before packaging the tested XLAM.

The initial Pareto oracle included ten categories plus Other. D-PS-03 caps the total at ten bars, so the corrected independent fixture uses the first nine and the sum 3+2+1 for Other. The production calculation was unchanged. No tolerance was loosened. The NIST index fixture assumes within sigma 2. For the seeded tests use tests/engine.js and the independently generated tests/reference/answers.json. The simulation uses seeds 1–200, a 0.3 absolute margin for mean and sigma in at least 185 studies and detection at observation 109 in every planted run. The simulation exercises the production JavaScript only.

## GitHub build handoff

The public branch uses workspaces/engtools as an isolated project. The Actions job verifies the portable suite and builds the source ZIP. Excel COM, XLAM creation and desktop acceptance stay pending until the owner runs Build-EngTools.cmd on the authorized Windows PC. Keep test logs and real data outside this public repository.

## Windows build kit for PCs without Python

Build-EngTools.cmd now prefers the private x64 runtime of the separate offline kit. tools/offline.py verifies pinned Python and pywin32 downloads and includes the license files. GitHub Windows checks only the extracted runtime, its local module paths and builder assets without a system Python on PATH. The owner's Excel build, compilation and add-in acceptance remain PENDING.

Windows runner 49989256657 successfully tested the extracted CMD without Python on PATH. The separate Linux regeneration check found platform-dependent last digits in numerical reference JSON. Reproduced by changing CPU and BLAS paths, e.g. 0.8480396861176275 vs 0.848039686117628. Reference JSON is now serialized to 12 significant digits after full-precision calculation. Sampling, tolerances, engine and workbook hashes remain unchanged.

## Windows x64 fix 1 — VBA string bridge

An owner build reached the XLAM smoke stage and stopped in Runtime.Query at String$(size, vbNullChar). VBA x64 rejects the implicit LongPtr to Long conversion there. Retain the native size_t output, reject invalid sizes before CLng, and copy exactly LenB of the allocated UTF-16 string. The portable check covers the source pattern only. Rebuild in a fresh directory, confirm EngineSmoke and InspectionSmoke under both decimal separators, and verify the final dist/EngTools.xlam. Excel retest PENDING.

## Windows x64 fix 2 — diagnose sample report interruptions

Owner evidence for Fix 1 confirms engine smoke passed for the point separator. The process was interrupted (^C) after announcing sample creation, with no exception identifying the blocked step. No report or final add-in result can be inferred. Fix 2 shows the owned Excel smoke window, prints step codes as the inspection runs and reminds users to check for modal prompts. It retains all original acceptance checks. Excel report validation and the comma separator remain pending.
