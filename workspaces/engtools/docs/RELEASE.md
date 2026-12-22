> Historical baseline before the Settings audit. See [current findings](AUDIT-VI.md) for updated behavior.

# EngTools 1.0 source release notes

This package is for Windows build and acceptance. It contains editable VBA, form and Ribbon definitions, embedded-runtime JavaScript sources, 20 standalone template workbooks, generated tests, notices and build and release tools. No compiled XLAM, fabricated VBA payload or fabricated Excel evidence is included.

The source follows the supplied repository review. The only imported upstream code is the pinned VBA-JSON module. Template layouts and checklist prompts are original. No standards certification, sampling plan or proprietary AP rating table is included. The owner reviews template content after v1.0 and changes go to v1.1.

## Implementation choices and limitations

- VBA owns the Office UI, input capture, file storage and charts. Windows Chakra executes the embedded calculation engine through JSRT. Availability and Office policy vary by Windows image. The Windows smoke check is required. There is no browser, web service or end-user Python installation.
- The shared wizard is a key/value editor with a review screen. Missing fields raise an error and require reopening the mapping. Command availability is checked on invocation except for Save Preset. English labels use the catalog. Configuration tokens, template formulas, some chart annotations and technical errors remain English. The automated scan covers catalog calls and direct dialog literals, not every possible display path.
- Folder intake uses a bounded ZIP/XML reader for typical Excel and openpyxl files with a literal first worksheet. It skips formulas, unsupported layouts and unreadable archives. It never activates Excel or runs code from imported files. This is not a general-purpose OOXML validator. Use trusted synthetic files during testing. The bounds are under 16 MB compressed, 24 MB per expanded part, 64 MB aggregate, 200,000 rows, 512 columns and 2 million cells. Source ranges have a separate 3 million cell guard. Batch PDF and CSV operate on selected tabs. Sheet formatting and formulas are not copied by array transforms.
- Frozen limits are reproduced from stored original rows and options. Update builds a new report with appended history. Keep the original training sheets intact. Histograms use boundary arrows for specifications outside the observed range. Very large or dense plots, long cause tables and multi-page printouts need visual checks. Dashboard figures require valid numeric data and supplied specifications.
- Workflow analysis stages share a calculation. Cancellation occurs at dialogs or via Excel interruption during rendering. Earlier completed file exports remain. The workflow references a named, schema-versioned preset. Replacing its contents under the same name changes future runs. Do not treat presets as immutable audit records.
- The reference and production tests are independent for the checked numerical cases. The portable suite does not exhaust all inputs or substitute for COM, Windows or UI testing. See docs/STATUS.md for evidence and pending gates.
