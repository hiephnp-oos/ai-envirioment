---
name: ziwei-doushu
description: Generate Zi Wei Dou Shu (Tử Vi, 紫微斗数) and BaZi (Tứ Trụ, Bát Tự, 八字) JSON charts from a Gregorian birth date, local birth time, gender and IANA birth timezone, using the pinned Renhuai123 engine. Use for requests to calculate or inspect these traditional charts, including optional true solar time correction.
---

# Zi Wei Dou Shu

Run the CLI from the repository root. Collect Gregorian birth date, local clock time, gender (male/female, as required by the engine), IANA timezone, and optional birth longitude (east positive). Never infer missing birth data or longitude.

## Codex Cloud setup

In the environment's Setup Script, run:

```bash
bash .agents/skills/ziwei-doushu/scripts/setup.sh
```

Use Node.js 22 or newer, npm, Git, Python 3.9+ with IANA timezone data. Setup needs network access to GitHub and the npm registry; execution afterward is local. The setup script checks out upstream commit `e2d5f5eca7eab97f690326f4892a5836112ff187`, installs its lockfile with npm ci and runs the synthetic smoke tests. No API key, database or web server is required.

## Run

```bash
python3 .agents/skills/ziwei-doushu/scripts/chart.py --date 1990-06-15 --time 12:00 --gender male --timezone Asia/Ho_Chi_Minh
```

Add `--longitude 108.2` for true solar time; otherwise use local standard clock time without longitude correction. IANA timezone data resolves the historical UTC offset and removes DST before calling the engine. Ambiguous/nonexistent local times fail explicitly; select `--fold 0` or `--fold 1` only for an ambiguous birth time. Default late Zi hour uses the next-day rule; `--late-zishi current-day` selects the alternative.

Read `ziwei` (full upstream chart) and `bazi` (solar-term and lunar-calendar four pillars, in year/month/day/hour order). Preserve original Chinese labels and translate separately when requested. Do not invent chart values or substitute a different engine when execution fails.

The upstream four pillars use the chart's two-hour branch midpoint, not exact birth minutes for solar-term boundaries. They are the engine's chart convention, not an independently validated exact-time BaZi calculator. Timezone alone is not longitude. Interpret results as traditional astrology, not scientifically validated prediction; do not use them as a basis for consequential decisions. Do not save real birth inputs or outputs to the repository without explicit permission.

## Verify

```bash
python3 .agents/skills/ziwei-doushu/tests/test_chart.py
```

Report actual execution results only. See [engine notes](references/engine.md) for provenance and limitations.
