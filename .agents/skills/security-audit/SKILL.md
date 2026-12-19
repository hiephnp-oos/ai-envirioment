---
name: security-audit
description: Perform evidence-based source security audits, threat modeling, dependency and release integrity reviews, and security regression reviews of code changes. Use for security audit, vulnerability review, release security gate, or a combined functional QA and security review of an exact build. Load the Office profile for Excel VBA/XLAM or similar desktop Office automation. Not for routine debugging or unsolicited code changes.
---

# Security Audit

Version 1.0.0. Keep the audited target read-only until a specific fix batch is approved. A passing test, clean scanner, or reviewed diff is not proof that an entire release is secure.

## Workflow

- [ ] **1. Bind evidence (required).** Identify authorized target, deployment, trust assumptions, source revision, package hash and test run identity. Separate runtime, build, installer and test tooling. Verify package and source correspondence; do not combine evidence across revisions without proving applicability. If artifacts are missing or stale, report the gap; do not invent a baseline.
- [ ] **2. Choose mode.** Full: establish an initial security baseline covering all relevant entrypoints and privileged operations. Delta: compare against an actual audited baseline, inspect changed code plus reachable callers, dependencies and affected controls. Without a valid baseline, use Full or explicitly label partial coverage. Combined: triage the matching functional test evidence and perform Full or Delta security review in the same pass.
- [ ] **3. Map risk.** Trace untrusted inputs and trust boundaries to sensitive operations; identify assets, plausible threat conditions, existing controls, and impact. Prioritize data loss, unauthorized execution, exposure, privilege/persistence and dependency integrity according to the target's actual usage. Anchor each material claim to source or reproducible evidence.
- [ ] **4. Inspect.** Read affected call paths, validation, failure/cleanup paths, build and installation code. Use inspectable, authorized local scanners only where supported. Record versions, invocation, scope, exclusions and false positives. Check actual resolved dependency versions, provenance, relevant advisories and license obligations; distinguish missing data from clean results. Do not execute downloaded code, enable unsafe settings, upload private source, or access external services without authorization. Never disclose secrets.
- [ ] **5. Triage and validate.** For functional FAIL/BLOCKED, inspect the independent expected result, actual result and evidence; classify product defect, test-oracle defect, missing coverage or environment issue. For security candidates, establish controllable input, reachable operation, missing or ineffective control and concrete impact; use safe synthetic tests where feasible. Label confirmed, suspected, disproved or unassessable. Assign severity with likelihood, impact and confidence; never inflate missing tests into confirmed vulnerabilities.
- [ ] **6. Deliver one bounded batch.** Keep functional and security findings distinct, deduplicate shared root causes, list exact code locations, required behavior and independent acceptance tests. Include all unresolved items and coverage limits. Propose minimal fixes; do not change production code or test expectations without authorization. A separate implementation owner may apply the approved batch; the independent reviewer verifies the evidence.
- [ ] **7. Revalidate.** For a changed build, review the exact diff against the baseline, retest affected controls and functional contracts, and run required final regression on the final package in the target runtime. Record new revision/hash, results and rollback. Do not claim runtime validation from portable tests. No release approval with unresolved critical/high security findings, material data-safety defects, or unmet mandatory gates.

## Load only when relevant

- For Excel/VBA/XLAM, Office COM or a Windows desktop add-in, read [Office add-in profile](references/office-addins.md) at steps 3-5.
- For other targets, select language/runtime-specific references and authoritative vendor documentation from the observed stack. No mandatory third-party scanner, subagent or hosted scanning service.

## Output contract

Return a Markdown report and, in combined mode, a single fix-batch manifest:

1. Identity: target, revision, SHA256, evidence run, mode, scope, assumptions.
2. Threat boundaries and security invariants with source anchors.
3. Functional triage: case ID, expected/actual, classification, evidence, disposition.
4. Security findings: stable SEC-ID, severity, confidence/status, source path:line or symbol, precondition and impact, control gap, minimal remediation, safe verification test.
5. Dependency/installation/release evidence: component/version, provenance, advisory/license status and coverage gaps.
6. Fix batch: unique issue IDs, dependencies, acceptance tests, unchanged constraints, required retests; distinguish approved from proposed work.
7. Decision: GO/HOLD, blockers, residual risks, reviewed/unreviewed scope, next action and owner. GO requires the agreed functional and security gates on the same final revision; final approval belongs to the authorized owner.

Write artifacts only to the authorized private workspace. Never put proprietary source, paths, logs, credentials or test data in a public repository.

## Method references

Independent adaptation of concepts from [OpenAI security-threat-model](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/security-threat-model) (Apache-2.0) and [Trail of Bits differential-review](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/differential-review) (CC BY-SA 4.0). For dependency methodology, consult [supply-chain-risk-auditor](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/supply-chain-risk-auditor); its collectors do not cover arbitrary Windows binaries. No upstream scripts, managed scan service or Claude-specific agents are bundled.
