# EngTools | Synthetic benchmarks

Import each CSV individually in Excel using UTF-8, comma delimiter and decimal point. Verify row count and numeric types before analysis. Run in scratch workbooks. These are independent expectations, not product validation results.

1. **Multiple CTQ**. Compare the three columns in row order, each as individuals with moving range 2. Specs are in 01-Expected.csv. Use 2/sqrt(pi) for d2 and n-1 for overall SD. An empty LSL means upper only. DCR must report Cpu/Ppu or equivalent upper-side indices. Compare estimators before rounding. Do not treat a capability value as a process release. Use single-column runs as the baseline if batch mode is missing.
2. **Binary attribute MSA**. 50 parts, 3 operators, 3 trials. Good = 1. A agrees on all 150 decisions. B accepts bad P26 on all three trials, so B has 100% within-operator repeatability but only 49/50 parts consistently correct. C rejects good P01 once. Across individual ratings, false accepts = 3/225 true NG, false rejects = 1/225 true OK. Do not mix per-part and per-trial denominators. Repeat without Reference. No ground-truth error rates should be claimed.
3. **Paired methods**. Match by Part. Line minus Lab is +2 for every pair despite Pearson r = 1. The SD of differences is zero. Expect a constant bias warning or degenerate interval. Avoid inferential claims from this manufactured case.
4. **p chart**. Select p explicitly instead of np. Center 0.9, theoretical 3-sigma UCL 1.1846049894 and LCL 0.6153950106. Record whether the tool caps the display at 1, omits the upper line or displays the mathematical limit. Never present the raw upper limit as an attainable percentage. This is an edge case, not process validation.

For each run capture add-in and Excel versions, chosen settings, actual values, warning text, screenshot and any formula differences. No vendor source code or commercial binaries needed.
