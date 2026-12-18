# Fix check of E-0043: does the prereg about to be locked close each issue of the last review?

Files here: `review_N.md` (the last review), `prereg.prev.md` (the version that review saw), `prereg.md` (the version
the author wants to lock). You cannot run code. Read each file once. This is not a new review: do not raise new design
points, re-judge an issue the author rejected with a reason, or ask for more data.

For each issue of `review_N.md`, in order:
1. Find the clause in the **body** of `prereg.md` that closes it (the equation, threshold, comparator, endpoint or
   action the executor and the scorer read) and quote it. A disposition or revision note alone is not a clause.
2. Apply the issue's own counterexample (its `flip` and `bound`) and its `closure` to that clause: can the same wrong outcome or action
   still happen? A weaker fix than the one asked for (a wider margin, a guard in place of the endpoint, a renamed
   metric with its computation undefined) is partial when the counterexample still goes through.
3. Status:
   - `closed`: the clause blocks the counterexample;
   - `partial`: it does not fully; give the remaining path in one line;
   - `log-only`: the disposition says fixed, but the body still has the old rule or contradicts the fix;
   - `missing`: no clause and no disposition;
   - a `measure` disposition: judge the clause with the probe result in this folder (`results/probes/pN.md`) as
     `closed` or `partial`; no result -> `missing`;
   - `rejected`: the author rejected it with a reason in the prereg (do not judge the reason);
   - `removed`: the prior and current bodies show that a deletion eliminates the counterexample (a deletion that
     only hides it, or removes what the test needs to reach WIN or KILL, is `partial`).
Also report any contradiction the edit itself created (two rules for the same case, a threshold changed in one
place only), as `{issue: new, status: conflict, ...}`, only when the registered procedure on these units can reach it (reachable ties
and rounding count; a case the procedure cannot produce does not).

End with exactly one block:
```fix_check
issues:
- {issue: 1, status: closed, clause: "<quoted body clause>"}
- {issue: 2, status: partial, clause: "<quoted>", gap: "<the counterexample path that remains>"}
ok_to_lock: false     # true only if every issue is closed, removed or rejected and there is no conflict
```

Note: the last review here is review_fixcheck_2.md, a fix check of prereg.prev.md. Its closed issues (2 to 5) need only a check that this edit did not reopen them. Issue 1 is the lock marker: the author adds the line `- Fix-checked: fixcheck_3, sha256 <hash>` only after your pass, so the pending marker is expected now; mark it 'closed' if nothing else is missing. Judge 6 and 7 in full.
