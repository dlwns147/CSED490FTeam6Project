```launch
ok_to_launch: false
code_sha256: 9807b7ae44760d0558c4e30b0ad4fa69c8fd2dc492a4fdc6b97efc6c8f3d6ead
issues:
- {where: "code/namewin.py:capture_id, code/expert_gate.py:main, code/finalize.py:check_rec", registered: "Qualify ExpertP using the learner's two object names and their bearings at execution on the same restored decision.", computed: "ExpertP reads A, B, ee, posA, and posB from the sidecar. The capture hash omits all five fields, and check_rec does not compare their values with the learner record. Swapping posA and posB therefore passes the identity check while reversing the bearings used to score expert hits.", flip: "The expert gate can leave a qualified horizon open or authorize a prevalence verdict on the wrong bearings.", fix: "Bind both names and all three poses to the capture ID and compare them with the learner record. Add a planted case that swaps only the two object poses and requires the affected gate to remain open."}
```