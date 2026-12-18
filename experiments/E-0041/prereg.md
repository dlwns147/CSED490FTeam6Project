# E-0041 — A moving-target task whose motion continues until the success check (feasibility, project track, G-10)

- Id: E-0041. Track: project. Runs on: gs09 simulation only.
- Reviewed: none (feasibility brief)
- Gap: G-10 asks that the target keep moving until success is judged. In E-0038's belt a touched bowl moves about 1 cm/s; in E-0033's receptacle family the receptacle stops for good at the first lifted release. Every dynamic claim is therefore limited to "moves until touched".
- Question: can a LIBERO-Spatial placement task keep its receptacle moving through approach, release and settling, with valid physics, so that success means "the bowl rests on a receptacle that is still moving"?
- Why the receptacle: nothing has to drive a grasped object, which is where both earlier belts failed (the bowl stalled or was launched).
- Success: bowl supported by the receptacle, gripper open and clear, and the bowl's velocity relative to the receptacle below a fixed bound for a fixed time, all while the receptacle moves. Scored in the receptacle's frame.
- Feasibility gates, fixed before any policy is compared:
  g1 physics: a bowl placed on the receptacle by script stays on it for 10 s of motion in >= 95% of trials, with no launch (speed above 0.5 m/s) and no penetration above 2 mm.
  g2 motion: the receptacle follows its commanded path within 5 mm before, during and after contact with the bowl or the hand, or the episode logs where it did not.
  g3 check: the success check agrees with a reader's judgement on 20 recorded outcomes that include near misses.
  g4 range: at speed 0 the method in use solves >= 80%; moving, no arm is at 0% or 100% on the smoke units.
- Units: development units only (init states and seeds not used by E-0038 or E-0039). No comparison of policies is claimed from this experiment.
- Budget: <= 6 GPU-h, gs09 GPUs 1-3.
- Actions: all gates pass -> it becomes the family of the next dynamic comparison. A gate fails -> the cause is written with the evidence; no second variant without a cause analysis.
