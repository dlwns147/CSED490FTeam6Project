Based on the `previous_answer.md` which indicates the task was waiting for a capture to complete, and the absence of any experiment results in the working directory, here is the required `exec-report` block:

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0022/results
sanity_test_passed: false
deviations: ["Execution did not complete; waiting for capture completion"]
changed_files_outside_experiment: []
summary: "Execution blocked waiting for capture to complete; no results generated"
```