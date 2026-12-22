# Provenance and runtime

Original implementation. The following GitHub projects were inspected at these revisions. All five root licenses were MIT. No source was vendored.

| Project and commit | Adaptation |
|---|---|
| earthtojake/text-to-cad 505e299a1bfe506a31c20a655f677c1bed951533 | skills/cad, motion reference and interference checks. Use direct build123d shapes, explicit fit budgets and sampled states. Omit server, telemetry, viewer and updates. |
| BaratiLab/mechanical-engineering-skills 119b1a946e2ea43784f5d045057b59757a1a7dd1 | cadsmith-text-to-cad, dfm-review, tolerance-stackup, parametric-part-cad, design-review-package and mechanical-teardown. Adopt datum-first modeling, process review, worst-case bounds and traceability. Replace cylinder counts and coarse voxel matching with located B-Rep gauges and differences. |
| kbedrich/solidworks-agent 3cd587d533ee0f333d453da818e1219dbba9e8c5 | sw_evidence and tests/test_evidence.py inform required IDs, tamper controls and independent review. No COM or Windows packages. |
| earthtojake/cad-skill fb945aa2d71063a42a8c4ecbfe1f64f3091b6af0 | Reference only. Local frames, targeted comparisons and minimal repair. |
| gugu-2/Prompt-CAD fef38a29522374e0027a94ae7892b50976eb0609 | Reference only. STEP-first inspection. |

Reviewed the resolver report, package origins and available license metadata. requirements.txt locks 44 PyPI wheels including build123d 0.10.0 (Apache-2.0), cadquery-ocp 7.8.1.1.post1 ([OCP](https://github.com/CadQuery/OCP/blob/master/LICENSE) Apache-2.0, underlying OCCT LGPL-2.1 with Open CASCADE exception), VTK 9.3.1 (BSD), Matplotlib 3.11.2 (Matplotlib license) and NumPy 2.5.5 (BSD plus bundled notices). Pin ocp_gordon 0.1.17 to avoid an extra nanocct dependency. No wheel redistribution. Metadata inspection is not a vulnerability scan or complete license clearance. Recheck bundled library notices before redistribution.

For reproduction download with pip download --only-binary=:all: --require-hashes -r requirements.txt -d wheels, then install from that directory with --no-index --find-links wheels and the same lock. tests/bench.py blocks Python socket connection, DNS lookup and sendto events. This tests restricted operation without claiming OS network isolation.
