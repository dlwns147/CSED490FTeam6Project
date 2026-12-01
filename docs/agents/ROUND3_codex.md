The main decisions are mostly mechanically correct, but P-CAMF is over-scoped, Q-Pi37 swap has the wrong mechanistic interpretation, and P-ROLE should not run as written.

## 1. Rule audit

### P-NFE

The withdrawal decision is rule-literal:

- Oracle scheduler − NFE4/d2 = +2 [−10, +14], so gate (i) fails.
- Lower CI −10 < −5 and selected mean NFE 2.49 > 2.0, so gate (ii) fails.
- All arms share fingerprint `c254e7`.

Three corrections are still required:

- “NFE1 is within 2 points of NFE4 at every delay” is false: at d4 it is 64 vs. 60, a 4-point difference.
- Selected NFE is not the oracle’s incurred compute: evaluating candidates 1, 2, and 4 costs seven Euler evaluations per decision. That is acceptable for an oracle gate but must not be reported as scheduler runtime.
- The preregistered carrying-specific choice distribution, flow evaluations/episode, and separate head wall-clock were not reported.

Therefore: accept the withdrawal, but restrict the deployment statement to “fixed NFE1 is a board-timing candidate.” “No detected cost” has not established equivalence and should be removed.

### P-CAMF

The replacement of 15 LIBERO-Plus camera cells by 20 fresh random-yaw cells is acceptable for the narrow \(R_z(\theta)\) gauge hypothesis. Indeed, it is a cleaner intervention because the exact yaw is defined and supplied to O.

It is not a substitute for the official LIBERO-Plus camera category. Those scenes can involve translations, pitch/look-at changes, visibility, scale, or occlusion that are not captured by `rand30`.

The registered gate clearly fails: +1.7 [−11.7, +16.7], with zero nominal loss. Thus:

- It is valid to close arm S and reject “known yaw-coordinate mismatch explains the orbit residual.”
- It is not valid to say “the camera residual is not a coordinate gauge” generally.
- “The remaining loss happens in grasp execution and transport” is also too strong. First-close metrics are conditioned on reaching a close and therefore can hide approach failures; 7/40 compound failures occurred before lift in both arms.

Use: “True yaw canonicalization did not improve this orbit family; the observed failures were predominantly downstream of the current lift marker.”

### Q-Pi37 object and swap

The object verdict is clean. The fingerprints match g258, the +3.3 [−6.7, +13.3] gain criterion is not met, and the π0.5 comparison is correctly reported.

The swap accuracy result is also mechanically clean—0/30 versus 0/30—but the write-up needs two changes:

- The preregistered CI was omitted. Because every task-level difference is zero, the task-cluster bootstrap result is 0 [0, 0].
- “No gain because identity is teacher-bounded” is contradicted by the traces. BCall lifts the correct bowl in 83% versus π0.5’s 87%, and carries it approximately as far. Spatial swap is a destination-binding failure, not a source-identity failure.

Numerical “no gain” stands; the prespecified explanation does not.

### P-ROLE

Do not run g319 as written. Equal rollout data is a good correction, and omitting an action transform is mathematically correct for a pure translation: Cartesian deltas, rotation deltas, and gripper commands are unchanged by shifting the coordinate origin.

The current comparison is nevertheless confounded:

- O receives an exact role-object pose through \(h-r\), whereas C′ sees only \(h\). O can win because oracle geometry bypasses visual localization, not because the primitive is portable.
- Switching at a 2 cm z-rise can fire on a bump or marginal lift. O can fail because its reference jumps to the basket prematurely.
- Overall success can improve through pre-lift approach alone, although the card asks whether a role-bound manipulation primitive transports correctly.

I would make these exact changes:

1. Give both arms identical oracle information. With hand \(h\), source \(s\), destination \(d\), phase \(p\), and unchanged remaining proprioception \(q\):

   \[
   C=[h,s,d,p,q]
   \]

   \[
   O=[h-r,s-r,d-r,p,q],\quad r=s\text{ before carry},\ r=d\text{ during carry}.
   \]

   C therefore has at least as much geometric information; an O advantage cannot be attributed to an extra pose sensor.

2. Define carry semantically, not by z displacement:

   \[
   p=1 \iff \text{gripper grasps target and target is no longer supported by its initial support}.
   \]

   Revert to \(p=0\) after loss of grasp before placement, permitting regrasp. Use simulator contact/support predicates and expose the same phase bit to both arms.

3. Make the primary 40-cell swap evaluation start from identical valid post-grasp snapshots, with the correct target securely held and unsupported. Construct them by transferring a successful nominal hand–object grasp transform into each swap scene; use no swap actions or labels. Keep full end-to-end rollouts only as secondary diagnostics.

4. Keep the original gate—O−C ≥30 with lower CI >0 and at most one nominal loss—but apply it to completion from those post-grasp snapshots. This makes it a decisive portability test.

If later using an object-oriented rotation rather than only an origin translation, action deltas must be rotated too.

## 2. Is the post-lift pattern real?

There is a real downstream signal, but the broad claim is not yet cleanly established.

- On the 210 paired board cells, BCall has 25 downstream failures versus π0.5’s 12, while pre-lift failures are 7 versus 10. Conditional on crossing the current lift marker, failure is about 12.3% versus 6.0%.
- Spatial swap is the strongest evidence: BCall and π0.5 lift the right bowl and carry comparable distances, yet final bowl–plate distance is 23.7 versus 4.5 cm. This cannot plausibly be explained by a momentary z bump.
- P-CAMF is weaker cross-policy evidence: its first-close equality is B versus O, not student versus π0.5, and both are student heads.

The z-rise marker can still inflate the board-wide post-lift count when an object is bumped, briefly raised, or never stably grasped. Before claiming a general post-lift bottleneck, perform a locked reclassification using:

\[
\text{semantic pickup}=\text{grasp(target)}\land\neg\text{supported-on-initial-surface}.
\]

Pre-register the broad pattern as confirmed only if, over the 210 paired cells:

- the task-cluster 95% CI for the pre-pickup BCall−π0.5 failure difference lies wholly within ±5 points; and
- the lower CI for the post-pickup failure difference is above zero.

Otherwise, retain the narrower conclusion: destination transport is demonstrably broken on Spatial swaps, but the board-wide phase imbalance remains marker-sensitive.

## 3. Two targeted ideas

These directions have close prior work and should not be presented as conceptually novel. Object-centric subtask frames appear in [DynaMimicGen](https://arxiv.org/abs/2511.16223), and [Goal-VLA](https://arxiv.org/abs/2506.23919) treats object state as the high/low-level interface. Hierarchical path or key-action interfaces are central to [HAMSTER](https://proceedings.iclr.cc/paper_files/paper/2025/hash/3bfee3bc6639c36e6e7b058db909f760-Abstract-Conference.html) and the 2026 [H-VLA](https://arxiv.org/abs/2609.22895) preprint. Textual phase/subaction supervision is already covered by [ECoT](https://proceedings.mlr.press/v270/zawalski25a.html) and [CoTinyVLA](https://arxiv.org/abs/2607.25487).

### Idea 1: Destination-relative transport primitive

Use the revised P-ROLE experiment above: role-relative coordinates, identical oracle information, and state-restored post-grasp evaluation.

First probe: the revised oracle-role gate, using existing nominal π0.5 rollouts and head-only training.

Exact rule:

- Proceed to a learned binder only if O−C ≥30 points on 40 post-grasp swap starts, task-cluster CI lower >0;
- O loses at most 1/10 nominal successes;
- report final destination error, but do not add a second success criterion after seeing it.

Proper baseline: the equal-data world-frame C arm with identical oracle source/destination/phase inputs—not dagger2 and not a vision-only C′.

### Idea 2: Explicit destination key-action interface

Factor destination grounding from low-level transport. A high-level module outputs the currently bound destination pose; a compact low-level controller acts conditioned on the carried-object-to-destination transform. This is a Goal-VLA/HAMSTER/H-VLA-style interface, not vague subgoal relabelling.

First probe, capped at one GPU-hour:

- Train two equal-data post-carry heads on existing nominal π0.5 segments.
- M is the monolithic control.
- K* additionally receives the simulator’s exact bound destination pose at each replan.
- Evaluate both from the same 40 post-grasp swap snapshots plus 10 nominal snapshots.

Exact oracle gate:

- K*−M ≥20 success points, task-cluster CI lower >0;
- median final destination error improves by at least 10 cm, CI lower >0;
- K* loses at most one nominal success.

Failing this gate rejects key-action factorization for this failure. Passing it justifies learning the destination module. The proper architectural baseline is HAMSTER-style path conditioning; the proper data baseline is equal-budget teacher-driven BC on the same perturbation, since the existing camera results show that DAgger alone is not the proper comparator.

| item | your verdict | what must change | the first experiment to run |
|---|---|---|---|
| P-NFE | ACCEPT | Fix the d4 “within 2” error; report carrying choices, actual oracle evaluations/episode, and wall-clock; remove the equivalence-like deployment claim | No new rollout—complete the registered reporting from g316 logs |
| P-CAMF | REVISE | Accept random-yaw substitution only for the known-yaw gauge; do not generalize to all LIBERO-Plus camera residuals or assert transport causality | None; close arm S and correct the scope |
| Q-Pi37 object | ACCEPT | No scientific change | None |
| Q-Pi37 swap | REVISE | Add 0 [0,0]; replace “identity-bounded” with “destination-binding failure” | Semantic pickup/carry reanalysis of existing swap traces |
| P-ROLE as written | REVISE | Information-match C and O, replace the 2 cm switch with semantic grasp/support state, and gate on identical post-grasp starts | Revised 40-swap/10-nominal oracle-role gate |
| Broad post-lift claim | REVISE | Reclassify with grasp-plus-support predicates and require pre-pickup equivalence plus positive post-pickup excess | Locked semantic-phase reclassification of the 210 paired board traces |
| Destination-relative primitive | ACCEPT | Use the revised P-ROLE design and equal-information world-frame baseline | Revised P-ROLE gate |
| Destination key-action hierarchy | ACCEPT | Run an oracle destination-pose gate before building a learned high-level module; compare against equal-data BC and HAMSTER-style conditioning | K* versus monolithic head on post-grasp swap snapshots |