"""Off-board reset-only check (no policy, no Pi) for E-0025 --reset-seed. Runs inside dlimp on gs09 (env_plus).
usage: reset_check.py <frozen_cells.json> <rt_eval_exp.py> <out.txt>
For 2 Language + 2 Robot-init cells: build the same env as rt_eval_exp.py (suite libero_spatial, task t, init0 0, ep 0), reset with
seed = reset_seed + 0 for reset_seed in 5000 (control), 5101 (would-be fresh seed if --seed drove the reset), and report the realized start
row rt_eval_exp would write as rows[0].tr[0]: [t, obj xyz, eef xyz, act6, vcur, held, fingers(2), act xyz]. Columns 0, 7, 8, 9 are
policy-side constants at t=0 (taken from the g339 record); columns 12-14 (executed action) are copied but NOT hashed; columns 1-6, 10-11 come from the simulator at reset. The sha256 uses the same
rounding / serialization as reversal_scorer.start_sha256."""
import sys, json, hashlib, re, os
fc, src, out = sys.argv[1:4]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, torch
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env
cells = json.load(open(fc))["cells"]; G = "/SSD/dl_imp_vla/rt/g339"
def sha(r): return hashlib.sha256(json.dumps([round(float(x), 4) for x in (r[:-3] if len(r) == 15 else r)]  # pre-action row (executed xyz action, last 3 columns, excluded; as reversal_scorer.start_sha256)
    , separators=(",", ":")).encode()).hexdigest()
L = []
line = [l for l in open(src) if "env.reset(seed=" in l][0]
L.append("rt_eval_exp.py reset line: " + re.search(r"env\.reset\(seed=\[[^\]]*\]\)", line).group(0))
assert "A.reset_seed" in line, "the runner under check has no --reset-seed"
ok_all = True; teeth = []
for fam, code in (("Language", "Langu"), ("Robot-init", "Robot")):
    for t in cells[fam][:2]:
        orig = json.load(open(f"{G}/pibcallSp_{code}_sc5000_t{t}.json"))["rows"][0]["tr"][0]
        cfg = LiberoEnv(task="libero_spatial", task_ids=[t], observation_height=256, observation_width=256)
        env = make_env(cfg, n_envs=1)["libero_spatial"][t]; w = env.envs[0]; R = w._env.env
        def free(n):
            try: return isinstance(R.sim.model.get_joint_qpos_addr(R.get_object(n).joints[-1]), tuple) and n in R.obj_body_id
            except Exception: return False
        c = [n for n in R.obj_of_interest if free(n)] or [n for n in R.objects_dict if free(n)]
        bid = R.obj_body_id[c[0]]
        L.append(f"\n== {fam} t{t}  g339 start_sha256={sha(orig)}")
        for rs, ist in ((5000, 0), (5101, 0), (5207, 0), (5349, 0), (5000, 0), (5000, 1)):  # last: init_state_id 1 = a deliberately different start (teeth)   # last 5000 repeats the control after other resets
            w.init_state_id = ist
            env.reset(seed=[rs + 0])
            row = list(orig)
            ob = R.sim.data.body_xpos[bid]; ee = R.sim.data.site_xpos[R.robots[0].eef_site_id]; fg = R.sim.data.qpos[R.robots[0]._ref_gripper_joint_pos_indexes]
            for i, v in zip((1, 2, 3, 4, 5, 6, 10, 11), (*ob, *ee, *fg)): row[i] = round(float(v), 4 if i < 7 else 5)  # rt_eval_exp rounds positions to 4, finger joints to 5
            eq = sha(row) == sha(orig); same = (rs == 5000) or True
            L.append(f"  reset_seed={rs} init_state_id={ist}: start_sha256={sha(row)} equals_g339={eq}  obj={np.round(ob,4).tolist()} eef={np.round(ee,4).tolist()}")
            if not eq: L.append(f"    row   ={[round(float(x),5) for x in row]}\n    g339  ={orig}")
            if (rs, ist) == (5000, 0): ok_all &= eq
            if ist == 1: teeth.append(not eq)
        env.close()
L.append("\nTEETH init_state_id=1 differs from g339 in how many of 4 cells: " + str(sum(teeth)))
L.append("\nRESULT control(reset_seed=5000) equals g339 for every cell: " + str(ok_all))
open(out, "w").write("\n".join(L) + "\n"); print("\n".join(L))
