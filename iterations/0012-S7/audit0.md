# Pre-audit check (engine, no model call)

- exec-report does not say the sanity / known-answer test passed (sanity_test_passed: true)
- results/metrics.json is missing (needed for the preregistered predictions)

```verdict
pass: false
blocking:
  - "exec-report does not say the sanity / known-answer test passed (sanity_test_passed: true)"
  - "results/metrics.json is missing (needed for the preregistered predictions)"
```
