---
name: mechanical-cad
description: Model, inspect, modify and verify mechanical parts and STEP assemblies with build123d and Open CASCADE. Use for faucet and sanitary hardware, cartridges, valves, aerators, mechanisms, fixtures, sealing interfaces and SolidWorks STEP handoff.
---

# Mechanical CAD v1.0

Execute an approved design. ChatGPT owns concept selection, requirements, architecture and independent review. Preserve approved interfaces. Stop on contradictions, identify the affected dimension and propose the smallest change. Keep private inputs and all product work outside this repository. Never send geometry to external services.

## Setup

Reuse the existing qualified environment. Activate it and export PYTHONPATH from this skill directory. Run the installation below only for a new environment or a changed lock. Run full qualification only on first setup or after runtime, dependency or validator changes. Retain the passing report with Python, platform, package versions and lock and validator hashes outside the repository. During normal edits run only affected tests and product acceptance checks.

For first setup use an isolated Linux x86-64 CPython 3.12 environment. The lock targets the Cloud wheels. Review [sources](references/sources.md) before changing it.

```sh
export PIP_DISABLE_PIP_VERSION_CHECK=1 MPLBACKEND=Agg PYTHONDONTWRITEBYTECODE=1
python3.12 -m venv "$HOME/.venvs/mechanical-cad"
. "$HOME/.venvs/mechanical-cad/bin/activate"
python -m pip install --only-binary=:all: --require-hashes -r requirements.txt
python -m pip check
export PYTHONPATH="$PWD/scripts${PYTHONPATH:+:$PYTHONPATH}"
python tests/bench.py "$(mktemp -d)"
```

Use a trusted wheelhouse with --no-index --find-links for disconnected installation. Run locally after setup. No telemetry, updater, API or viewer is required. Never execute scripts embedded in supplied assets.

## Work in order

- G0 — Hash and preserve inputs. Run `python scripts/checks.py input.step` for compact normalized mm facts. Confirm native units from source metadata and an independent dimension. Map instance paths, datums, interfaces and frozen regions. Never paste STEP text.
- G1 — Read [handoff](references/chat-codex-handoff.md). Freeze scope, functional states, tolerances, approved exceptions and required evidence before modeling. Challenge redundant parts without changing architecture.
- G2 — Follow [modeling](references/modeling.md). Write reproducible named Python parameters. Check every solid, topology, feature locations and dimensions against independent targets.
- G3/G4 — For interfaces, edits or motion load [assembly](references/assembly-and-mechanisms.md). Evaluate exact clashes, fits, clearance, retention, passages and immutable geometry as applicable.
- G5 — Apply [DFM/DFA](references/dfm-dfa.md) to the specified process. Record unresolved manufacturing and physical risks.
- G6 — Use views.review_views then views.packet for one compact packet. See [camera settings](references/validation.md). Inspect it, including relevant sections and exploded assemblies. Convert concerns to checks. Image generation alone cannot satisfy visual review.
- G7 — Use [validation](references/validation.md). Export named STEP, read back and compare. Verify artifacts and return the handoff package. Native SolidWorks acceptance remains separate.

Cache imports by input hash, units and runtime. Reuse evidence only when source, geometry, contract, dependencies and validator hashes match. Rebuild changed parts and dependent assemblies, rerun failed checks first, then affected product acceptance checks. Return only affected results on revisions.
