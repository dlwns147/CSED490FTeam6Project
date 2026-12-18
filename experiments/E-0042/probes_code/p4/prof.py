# known-answer: pictures drawn from snapshots (hooked env) equal the benchmark's own pictures (unhooked env), nominal camera, every checked frame; the hooked replay keeps the state exact
import sys, os, json, time, numpy as np, torch
from rollenv import Roll
import rollenv
D = '/SSD/dl_imp_vla/work/E-0042/p4work/data/dagger_l10_1/c_s1110000_t0'; z = np.load(D + '.npz'); A = json.load(open(D + '.json'))['args']; ix = np.where(z['ep'] == 2)[0]
R = Roll(0)
# unhooked reference run
type(R.R.sim).render = Roll._orig_render; ref = []
R.set_cam(None); R.w.init_state_id = 24; obs, _ = R.env.reset(seed=[A['seed'] + 2]); ref.append(obs['pixels']['image'][0].copy())
for i in range(40): obs, *_ = R.env.step(z['act'][ix[i]][None].astype(np.float32)); ref.append((obs['pixels']['image'][0].copy(), obs['pixels']['image2'][0].copy()) if i % 10 == 9 else None)
# hooked run (a hard reset in Roll.reset re-hooks)
R = Roll(0)  # re-hooks (class level)
obs = R.reset(24, A['seed'] + 2); mx = 0; res = []
for i in range(40):
    obs = R.step(z['act'][ix[i]])
    if i % 10 == 9:
        p = R.draw_snap(i + 1, ('agentview', 'robot0_eye_in_hand')); o = R.proc_pics(p); r = ref[i + 1]
        res.append((int(np.abs(p['agentview'].astype(int) - r[0].astype(int)).max()), int(np.abs(p['robot0_eye_in_hand'].astype(int) - r[1].astype(int)).max())))
    mx = max(mx, float(np.abs(R.proc(obs)['observation.state'][0].numpy() - z['st'][ix[i + 1]]).max()))
print('PROF snapshot-vs-benchmark picture max abs (agentview, wrist) at steps 10,20,30,40:', res, 'state diff', mx, flush=True)
