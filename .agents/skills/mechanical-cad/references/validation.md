# Acceptance

Predeclare unique required IDs with gate prefixes, units, nominal values, tolerances, method and evidence paths in the approved task source. List exclusions separately as NOT APPLICABLE with reasons. Include visual inspection as a required manual check when applicable. Retain the contract independently of generated evidence.

```python
from checks import Evidence, valid, roundtrip, verify
import json

def qualify(part, folder, expected_mm, tol_mm, budget_mm3):
    required = {"G2.valid": None, "G7.step": None, "G7.length": (expected_mm, tol_mm)}
    ev = Evidence(required)
    ev.record("G2.valid", valid(part))
    copy, ok = roundtrip(part, folder/"part.step", budget_mm3)
    ev.record("G7.step", ok)
    ev.within("G7.length", copy.bounding_box().size.Z, expected_mm, tol_mm)
    report = ev.report([folder/"part.step"])
    (folder/"validation.json").write_text(json.dumps(report, allow_nan=False))
    return verify(folder, required, ["part.step"])
```

Extend this fragment to every required gate and artifact. Use unique flat filenames. within stores actual, nominal and absolute tolerance. record accepts True for PASS, False for FAIL and None for NOT CHECKED. Missing rows block acceptance. A missing report, exception, invalid boolean, changed artifact or failed verification blocks delivery as passed. Archive report hash separately. Hashes detect change against trusted evidence and provide no signature.

Use feature-specific tolerances from the contract. Establish numerical floors with known controls, keep them below the defect size and escalate if precision is insufficient. Verify names, hierarchy, transforms, units, colors where relevant and per-solid geometry. Repeat acceptance after export. Confirm target SolidWorks version, import diagnostics and units on a real workstation before claiming interoperability.

The synthetic suite covers geometry only. State rows contain angle in degrees, opening mm², common mm³, distance mm and absolute area error mm². Its views check only confirms image creation. No physical or production release follows from a benchmark PASS.

## Review images

For a Z-axis mechanism supply the original parts in assembly order once. Use one consistent frame for all views. Choose cut stations through the critical features. Omit a cut by passing None. Front looks from −Y, top from +Z and right side from +X. Longitudinal sections show material at Y = station and transverse sections at Z = station. Dimensions are in mm. Check that cut planes intersect the intended material. Rendered views are independently fitted and unsuitable for scaling measurements.

```python
from views import review_views, packet
panels = review_views(parts, cameras=("front","top","side","isometric"),
                      longitudinal=0, transverse=3, explode=6)
packet([("Valve",panels)], folder/"review.png")
```

Select only relevant cameras for the review. Keep component colors distinct and inspect sections for hidden steps, occlusion or tessellation artifacts. Confirm concerns with B-Rep measurements. Run targeted helper regressions with PYTHONPATH set to scripts and python -m unittest discover -s tests from the skill directory.
