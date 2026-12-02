The capture job is still running. I'll stop here and wait for the automatic completion notification, then proceed to scoring and the write-up.

<!-- rloop: format repair -->
```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0022/results
sanity_test_passed: false
deviations: []
changed_files_outside_experiment: []
summary: "Capture job still running, awaiting completion notification before proceeding to scoring"
```

<!-- rloop: format repair -->
~~~brief
**What changed.** Experiment E-0022 capture job is still executing; no result data available yet.
**What was run.** E-0022 capture job on local executor (1 GPU).
**Result.** Pending completion; no metrics yet.
**Checks.** Sanity test not performed (job incomplete; sanity_test_passed: false).
**Caveats.** Experiment blocked awaiting job completion notification before proceeding to scoring; gpu_h_used: 0.0 so far.
~~~
