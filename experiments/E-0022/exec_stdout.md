I'll wait for the capture to complete and the waiter to report back.

<!-- rloop: format repair -->
```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0022/results
sanity_test_passed: false
deviations: ["Execution did not complete; waiting for capture completion"]
changed_files_outside_experiment: []
summary: "Execution blocked waiting for capture to complete; no results generated"
```

<!-- rloop: format repair -->
~~~brief
**What changed.** E-0022 execution remains blocked; capture has not completed and no data was generated.
**What was run.** E-0022 experiment; intended to execute but dependency chain stalled at capture completion step.
**Result.** No results available; 0 GPU hours used; execution did not reach completion.
**Checks.** Sanity test failed due to incomplete execution. No deviation from prereq is applicable since execution did not proceed.
**Caveats.** Execution blocked waiting for prior capture to complete. No results generated means no analysis of experimental outcomes is possible at this stage.
~~~
