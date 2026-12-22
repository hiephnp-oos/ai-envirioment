---
name: excel-vba-addin
description: Use when changing, reviewing, or verifying an Excel VBA .xlam add-in such as EngTools, including Ribbon callbacks, UserForms, workbook output, and SPC, MSA, or capability calculations.
---

# Excel VBA Add-in

## Trace the user flow

- Before editing, follow the affected Ribbon control or UserForm event through its VBA entry point and callees to the workbook output. Identify the inputs, target workbook and sheets, and ranges, formulas, or other workbook state written by the flow.
- Keep existing public macro names, callback signatures, and workbook behavior within the task scope. Check Ribbon XML bindings and UserForm event handlers when they are part of the affected path. Prefer readable VBA and the smallest complete diff.
- If VBA changes `Application.Calculation`, `Application.EnableEvents`, or `Application.ScreenUpdating`, capture each affected setting before changing it. Restore its original value on both success and error, preserving the original error reporting or propagation.

## Verify calculation fixes

- For an SPC, MSA, or capability calculation fix, reproduce the original error on the baseline with a fixture before editing. Record the inputs, observed output, expected values, and applicable numerical tolerance.
- Derive expected values with an independent Python reference using the intended statistical method. Check the corrected workbook output against the same fixture and rerun the relevant regressions. Keep Python in the validation workflow and keep the add-in logic in VBA.

## Verify in Excel for Windows

When Windows Excel and the required COM access are available, use the project's existing build and verify the resulting add-in. Report each result separately with the command or user action and observed outcome.

1. Run the existing `.xlam` build.
2. Compile the VBA project in Excel.
3. Load the built `.xlam` in Excel.
4. Smoke test the affected Ribbon or UserForm flow and confirm its workbook output against the expected result.

If Windows Excel or required COM access is unavailable, record **Windows validation pending**, identify the steps that could not run, and report any static or fixture checks separately.
