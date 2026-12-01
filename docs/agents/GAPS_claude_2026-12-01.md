# Claude's gaps, round 1 (written before seeing Codex's)

## G1. Camera / background robustness of a 9.5M int8 encoder
- **Evidence:** P-HEADSIM pooled over 315 pairs. The remaining gap to π0.5 is camera 53 vs. 69% and background 80 vs. 100%; the other five categories are at or above the teacher.
- **Hypothesis:** the encoder's 7×7 grid at 224 px plus int8 quantisation loses the global-geometry cues that a SigLIP-scale tower keeps. This is not a data problem: BCall already trains on camera / background-perturbed teacher rollouts.

### IDEA-claude-1: viewpoint-equivariant pooling
- **Mechanism:** replace the spatial-softmax keypoints (image-coordinate dependent) with features computed in a canonical frame, estimated from the robot base visible in the image (a learned 2D affine alignment, spatial-transformer style, before pooling).
- **PoC:** an oracle variant first. Warp with the *known* camera transform in sim (privileged) and train with BCall data. If the oracle does not close the camera gap, no learned alignment will.
- **Rule:** oracle-warp camera category − BCall camera (sim, 45 episodes) CI > 0.

## G2. The long-horizon (LIBERO-10) gap is not explained by any single component
- **Evidence:** five interventions (capacity, DAgger, more BC, stage memory, π0.5 features) each gave about +5 points, none significant, none closing more than a quarter of the gap.
- **Hypothesis:** the student's flow head conditions on a pooled sentence vector. Multi-step instructions ("put X and Y in the basket") need the instruction to be decomposed into the current sub-goal. That is an interaction between language and progress, not perception or memory alone.

### IDEA-claude-2: sub-goal relabelling from π0.5's own attention / segmentation
- **Mechanism:** relabel each rollout segment with the sub-instruction π0.5 is executing (segments from gripper cycles; sub-instruction from the instruction's conjunct order). Train the student on (frame, current sub-instruction) pairs.
- **PoC:** LIBERO-10 BC data relabelled offline, with no new collection.
- **Rule:** sub-goal head − BCall on the 105 LIBERO-10 tasks, CI > 0.

## G3. Mixed heads are sensitive to the int8 encoder error, and a Gaussian surrogate does not help
- **Hypothesis:** the error is input-dependent; training on the real chip features is the principled fix.

### IDEA-claude-3: train on Hailo features for a small subset
- **PoC:** re-encode the layout-shift BC frames (≈20k) through the NPU, then fine-tune the hybrid head.
- **Rule:** HEF-in-the-loop at 8 cm ≥ 56.

## G4. Teacher-bounded identity
- Six methods failed on object identity after position swaps, because π0.5's labels point to the old position.
- **Open:** a grounding source that is not π0.5, e.g. an open-vocabulary detector used only at training time to relabel the approach phase. I rate this as heuristic-adjacent and would want Codex's view.
