# EngTools engineering inputs | 2026-12-16

Selected files inspected through GitHub. No upstream project was run or certified. Only VBA-JSON source and license are bundled. Other links are reading references. Use the paths below within each repository. Freeze a reviewed revision and preserve notices before importing any further code. Do not fetch binaries. No Python package is required for end-user analysis.

| Priority | Source and files | Apply to EngTools | Boundary and regression check |
|---|---|---|---|
| 1 | [XL Edge](https://github.com/wfphillips128/xl-edge-excel-addin) · tools/build.py and src/ribbon/customUI14.xml | M0 Windows build, module import, compile, Ribbon relationships and callback inventory | MIT. Keep product-specific commands out. Its cp1252 staging is unsuitable for arbitrary Vietnamese/Chinese. Use the strings table and verify reopen |
| 1 | [VBA-JSON](https://github.com/VBA-tools/VBA-JSON) · JsonConverter.bas v2.3.1 | M1/M6 import once, resolve Dictionary via Microsoft Scripting Runtime. Validate preset schema separately | MIT plus embedded BSD terms. Bundle both notices including in binary distributions. Test numeric IDs as strings, Unicode, missing keys, invalid JSON and round-trip |
| 1 | [pyControlCharts](https://github.com/suanto/pycontrolcharts) · src/pycontrolcharts/charts/xmr.py and xbar_s.py | M3 model output with point, subgroup size, phase, center, limits and signal IDs. Compare multiple phases and published baseline behavior | MIT. Cross-check phase resets, unbalanced sizes, variable attribute denominators and enabled Nelson rules. Compare only aligned estimators |
| 1 | [pyPETB](https://github.com/jgherruzo/pyPETB) · src/pypetb/Capability.py and RnR.py | M3/M4 capability and crossed ANOVA report structure | MIT. Source uses sqrt(2) for its ndc ratio and hard-coded 0.05 branches. EngTools uses floor(1.41 × PV / GRR) and configurable alpha. Test ratio 4.95 giving 6 vs 7 if sqrt(2) is floored. Do not inherit upstream verdicts |
| 1 | [Manufacturing Process Excellence Toolkit](https://github.com/Fitsumtf/manufacturing-process-excellence-toolkit) · scripts/generate_demo_data.py and manufacturing_toolkit/oee.py | M4/M5 generate our own 10 × 3 × 3 crossed study and OEE loss examples | MIT. No silent clipping in EngTools. Test above 100 percent and invalid counts. Known example with 480 planned minutes, 60 down, 30 seconds ideal, 756 total and 720 good gives OEE 75 percent |
| 2 | [VBA-CSV](https://github.com/PGS62/VBA-CSV) · vba/VBA-CSV.xlsm/VBA/modCSVReadWrite.bas | M2 inspect CSVRead with ConvertTypes=False and CSVWrite. Preserve IDs and embedded line breaks | MIT. Its module requires three references. Prefer a small original parser unless these are justified. Test quoted comma, double quote, CRLF, UTF-8 BOM and leading zero |
| 2 | [wbdiff](https://github.com/robertvigil/wbdiff) · wbdiff.bas | M2/M5 diff report layout and navigation | MIT. Avoid two-open-workbook assumption and positional comparison. Use explicit sources, unique composite keys and reorder-invariant results |
| 2 | [Quality Engineering Skills](https://github.com/RBraga01/Quality-Engineering-Skills) · skills/supplier-quality/supplier-scar/SKILL.md | M4/M5 use SCAR evidence and effectiveness questions to design fields. Other listed agent skills are discovery leads only | MIT. No installation. Customer requirements and licensed documents take precedence. No automatic standards claims |
| 3 | [PFMEA Doc Gen](https://github.com/Fitsumtf/pfmea-doc-gen) · pfmea_doc_gen/pfmea.py | M5 inspect row structure and report organization | MIT. Word and RPN oriented. Keep own Excel template and manual AP entry. Never derive AP from RPN color bands |

## Packaging trade-offs

- [ovba-writer](https://github.com/kay-ws/ovba-writer) documents module editing but no UserForm authoring. Hold for this design.
- [Excel-Addin-Generator](https://github.com/Beakerboy/Excel-Addin-Generator) repackages an existing vbaProject.bin or XLAM. It cannot supply the missing compiled project by itself. No copying.
- [VBA-Build](https://github.com/DecimalTurn/VBA-Build) documents Office runner setup and VBA project access. Do not add a hosted runner or automate policy changes.
- [VBA-CSV-interface](https://github.com/ws-garcia/VBA-CSV-interface) declares GPL. No code from it is included.

## Bundled Git blob IDs

- JsonConverter.bas — 876b86501bb113dc35d18d0b6441fbded2bf9fc8
- LICENSE — 9f4e8752496a84729862547d31c3587d4bd59d0c

Keep original vendor bytes. Handle line-ending conversion only in temporary staging copies.
