# Evidence rules

For each finding that affects a decision, attach a source locator or reproducible observation and a status. Cite the exact section, page, URL, commit or test result where possible.

| Status | Meaning |
| --- | --- |
| Verified | Direct evidence supports the claim within the stated scope |
| Unverified | Evidence is missing, inaccessible or insufficient |
| Assumption | An explicit premise used provisionally, with a way to check it |
| Contradicted | Evidence conflicts with the claim. Show the conflict and its impact |

Keep unresolved conflicts visible. A passing local test supports only the conditions it exercised. State recommendations separately.

| Finding | Status | Evidence or gap | Decision impact |
| --- | --- | --- | --- |
| Example — offline operation on Windows | Unverified | Only Linux was tested | Verify on Windows before rollout |
