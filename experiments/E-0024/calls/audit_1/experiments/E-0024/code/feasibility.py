#!/usr/bin/env python3
"""E-0024 feasibility / sanity probe (CPU, no policy).

Decides whether the prereg's manipulated variable is constructible: for the LIBERO-Plus
Spatial Robot-init family, is the perturbation carried ONLY by the initial robot joint
configuration (objects/scene held fixed), and can a matched NOMINAL arm start be built by
substituting the canonical Panda home qpos into the same scene while leaving objects invariant?

For each probed Robot-init variant (official init0=0, eval seed 5000, as g338):
  1. reset -> read perturbed arm qpos, gripper qpos, eef site xyz, every object body xyz.
  2. across variants that SHARE a base task, check whether object positions coincide (if so the
     family's variation is scene-shared and the pose is the manipulated axis) or differ.
  3. build the nominal state = flattened sim state with the arm qpos replaced by R.robots[0].init_qpos
     (arm qvel zeroed), set it, mj_forward, and measure: object displacement (must be ~0 for a clean
     scene-invariant substitution) and the eef move from perturbed->nominal (the perturbation size).
Writes results/feasibility.json and prints a human summary. No GPU, no rollout.
"""
import os, sys, json, numpy as np

REPO = '/NAS/SJ/POSTECH/dl_imp/project'
OUT = f'{REPO}/experiments/E-0024/results/feasibility.json'
SUITE = 'libero_spatial'
SEED = 5000
INIT0 = 0
# Robot-init family ids from the g338 manifest (simbcallSp_Robot_sc5000_t*.json); probe a spread,
# including same-base-task groups (291/297/312/315 share 'next_to_the_ramekin').
PROBE_IDS = [270, 291, 297, 312, 315, 367, 479, 562]

from lerobot.envs.configs import LiberoEnv
from lerobot.envs.factory import make_env


def reset_and_read(task):
    cfg = LiberoEnv(task=SUITE, task_ids=[task], observation_height=256, observation_width=256)
    env = make_env(cfg, n_envs=1)[SUITE][task]
    desc = env.call('task_description')[0]
    w = env.envs[0]; R = w._env.env; R.horizon = 10**8
    w.init_state_id = INIT0
    env.reset(seed=[SEED])
    rob = R.robots[0]
    arm_q_idx = np.asarray(rob._ref_joint_pos_indexes)
    arm_v_idx = np.asarray(rob._ref_joint_vel_indexes)
    grip_idx = np.asarray(rob._ref_gripper_joint_pos_indexes)
    eef_id = rob.eef_site_id['right'] if isinstance(rob.eef_site_id, dict) else rob.eef_site_id
    arm_q = R.sim.data.qpos[arm_q_idx].copy()
    grip_q = R.sim.data.qpos[grip_idx].copy()
    eef = R.sim.data.site_xpos[eef_id].copy()
    objs = {k: R.sim.data.body_xpos[b].copy() for k, b in R.obj_body_id.items()}
    home = np.asarray(rob.init_qpos, dtype=float).copy()

    # build nominal-arm state and measure scene invariance + perturbation size
    st = R.sim.get_state().flatten().copy()
    # flattened MjSimState layout: [time, qpos(nq), qvel(nv), act(na?), ...]; qpos starts at index 1
    nq = R.sim.model.nq
    qpos0 = st[1:1 + nq].copy()
    st2 = st.copy()
    st2[1 + arm_q_idx] = home[:len(arm_q_idx)] if home.shape[0] >= len(arm_q_idx) else home
    # zero arm velocities (qvel block starts at 1+nq)
    st2[1 + nq + arm_v_idx] = 0.0
    from robosuite.utils.binding_utils import MjSimState
    R.sim.set_state(MjSimState.from_flattened(st2, R.sim))
    R.sim.forward()
    eef_nom = R.sim.data.site_xpos[eef_id].copy()
    arm_q_nom = R.sim.data.qpos[arm_q_idx].copy()
    objs_nom = {k: R.sim.data.body_xpos[b].copy() for k, b in R.obj_body_id.items()}
    obj_shift = max(float(np.linalg.norm(objs_nom[k] - objs[k])) for k in objs)

    env.close()
    return dict(
        task=task, desc=desc,
        base=desc.split(' view ')[0] if ' view ' in desc else desc,
        arm_q=arm_q.tolist(), grip_q=grip_q.tolist(), eef=eef.tolist(),
        home=home.tolist(), arm_q_nom=arm_q_nom.tolist(), eef_nom=eef_nom.tolist(),
        objs={k: v.tolist() for k, v in objs.items()},
        n_arm=int(len(arm_q_idx)), nq=int(nq),
        eef_perturb_mm=float(np.linalg.norm(eef - eef_nom) * 1000),
        arm_perturb_rad=float(np.linalg.norm(arm_q - home[:len(arm_q_idx)])),
        obj_shift_after_nominal_m=obj_shift,
    )


def main():
    recs = []
    for t in PROBE_IDS:
        try:
            r = reset_and_read(t)
            recs.append(r)
            print(f"[t{t}] base='{r['base'][:55]}' | arm joints={r['n_arm']} | "
                  f"eef perturb vs home {r['eef_perturb_mm']:.1f} mm | arm |Δ| {r['arm_perturb_rad']:.3f} rad | "
                  f"obj shift after nominal-arm sub {r['obj_shift_after_nominal_m']*1000:.3f} mm", flush=True)
        except Exception as e:
            import traceback; traceback.print_exc()
            recs.append(dict(task=t, error=str(e)))

    # same-base-task grouping: do variants sharing a base task share object positions?
    groups = {}
    for r in recs:
        if 'error' in r:
            continue
        groups.setdefault(r['base'], []).append(r)
    group_report = []
    for base, rs in groups.items():
        if len(rs) < 2:
            continue
        # max pairwise object-position spread for shared object keys
        keys = set(rs[0]['objs'])
        for r in rs[1:]:
            keys &= set(r['objs'])
        spreads = {}
        for k in keys:
            P = np.array([r['objs'][k] for r in rs])
            spreads[k] = float(np.max(np.linalg.norm(P - P.mean(0), axis=1)))
        arm_spread = float(np.max([np.linalg.norm(np.array(r['arm_q']) - np.array(rs[0]['arm_q'])) for r in rs]))
        group_report.append(dict(base=base, n=len(rs), tasks=[r['task'] for r in rs],
                                 max_obj_spread_m=max(spreads.values()) if spreads else None,
                                 arm_spread_rad=arm_spread))
        print(f"\n[group] '{base[:55]}' n={len(rs)} tasks={[r['task'] for r in rs]}\n"
              f"   max object-position spread across variants: {max(spreads.values())*1000:.1f} mm\n"
              f"   arm-qpos spread across variants:            {arm_spread:.3f} rad", flush=True)

    json.dump(dict(suite=SUITE, seed=SEED, init0=INIT0, records=recs, groups=group_report),
              open(OUT, 'w'), indent=1)
    print(f"\nwrote {OUT}", flush=True)


if __name__ == '__main__':
    main()
