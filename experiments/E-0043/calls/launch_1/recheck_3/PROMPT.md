Second recheck of launch_1 for E-0043 (your last answer: not ok, 4 issues). Files here were updated in place: experiments/E-0043/{prereg.md,prereg.lock,code,results/smoke,results/probes/p4.md,fixcheck_3.md}. Diffs since your last check: recheck_3/code.diff, recheck_3/prereg.diff.
Check each of your 4 issues and every changed function; do not re-trace unchanged code.
Facts: (1) fixcheck_3 passed for revision 6 and prereg.md is locked; the only edit after that pass is its `Fix-checked` line. (2) The stored scores were made under that locked file. (3) No simulation was rerun: the smoke ran again from the existing dry5 rows. (4) `ran_on` stays "sim" because the prereg's target is simulation; the device is in each row's `runtime`.
Judge in particular whether any change could alter a verdict, a unit, an arm or a delay of the full run.
End with the same ```launch block (ok_to_launch, code_sha256 from results/smoke/smoke.md, issues).
