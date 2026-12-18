Both discrepancies are resolved. The smoke report matches the locked dry5 scorer output: `promote`, no problems, and a valid lock. The manifest points to `analyze.py:145`, where the claim is assembled. The smoke passed using the existing dry5 rows, and the code hash matches the report.

The changes are confined to smoke reporting and verification. They cannot alter the full run’s verdict, units, arms, or delays.

```launch
ok_to_launch: true
code_sha256: d2805ea695bcecf9d1edb0d27b4206825079bd869a2613b2abe5a46a632b29e6
issues: []
```