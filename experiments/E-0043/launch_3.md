All four prior launch issues are resolved in the code and stored results. The smoke passed using the existing dry5 rows. The scorer and fixtures used the locked preregistration, and every fixture kept its expected verdict. The success-margin claim names released TurboVLA only, and the reference table now identifies TVX’s overlay and PI0’s model file separately.

The changes leave the full-run arms, units, delays, and decision rule intact. `finalize.sh` keeps the registered container interpreter as its default and now allows a `PY` override. Two generated report entries still misstate the scorer result or break the trace to the claim implementation.

```launch
ok_to_launch: false
code_sha256: 2c6b91306bf09a23ae37d0bb7c52df89a1d50a11e320ec0755bb759d1a8fe8f5
issues:
- {where: "code/smoke_report.py:124", registered: "The smoke report reflects the stored scorer result under the current lock.", computed: "The report says the real-folder score is invalid because the lock is missing. The cited score.out records promote, an empty problems list, and lock_ok true for the current preregistration hash.", flip: "The smoke report gives conflicting verdicts for the same locked dry run.", fix: "Generate the real-folder verdict and lock status from the current score.out, then regenerate the report from dry5."}
- {where: "code/smoke_report.py:146", registered: "The manifest points to the implementation of the registered claim scope and TVX condition.", computed: "The locator searches for the removed expression xr = C[ and emits code/NOT FOUND. The claim is assembled in analyze.py at lines 144–145.", flip: "The manifest breaks the trace from the decision table to the code that controls claim wording. The computed verdict is unaffected.", fix: "Point the manifest at the current claim assignment and regenerate it from dry5."}
```