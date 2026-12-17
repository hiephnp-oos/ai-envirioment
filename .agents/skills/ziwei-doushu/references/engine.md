# Upstream engine

- Source: https://github.com/Renhuai123/ziwei-doushu
- Pinned commit: e2d5f5eca7eab97f690326f4892a5836112ff187
- Code license: MIT; retain upstream notices in the cached checkout.
- Entry: lib/ziwei/chart-entry.ts, generateTrueSolarChart; lunarInfo.fourPillars and fourPillarsLunar supply the two BaZi conventions.
- Golden fixture: upstream scripts/regression/sizhu-lichun-boundary.test.ts, 1990-06-15 hour index 6, solar-term pillars 庚午/壬午/辛亥/甲午. This is a regression expectation, not an independent accuracy assessment.
- Standard time: Python zoneinfo resolves IANA history and DST, rejects gaps and ambiguous local times without explicit fold. Longitude is optional; without it the engine keeps the standard clock time. No longitude is inferred from a timezone.
- Late Zi hour: next-day by default. Chart date is reused for BaZi; the upstream solar-term calculation approximates time using branch midpoint. Exact solar-term crossings or different BaZi schools may produce different pillars.
- Scope: 1900–2026, Gregorian input only, minute resolution. Current-age fields may vary with execution date.
- Setup installs the locked upstream dependency tree without lifecycle scripts, not an application deployment; no dataset downloads or API calls.
- Test status at authoring: upstream source and regression fixture inspected; runtime execution pending because the authoring environment cannot resolve github.com. Run setup in a network-enabled Codex Cloud environment to verify.
