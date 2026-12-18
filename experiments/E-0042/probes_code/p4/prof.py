import sys, os, json, time, numpy as np, torch
from rollenv import Roll
D = '/SSD/dl_imp_vla/work/E-0042/p4work/data/dagger_l10_1/c_s1110000_t0'; z = np.load(D + '.npz'); A = json.load(open(D + '.json'))['args']; ix = np.where(z['ep'] == 2)[0]
R = Roll(0)
for mode in ('steps', 'camlight+rerender-nominal', 'pose+draw-agentview'):
    obs = R.reset(24, A['seed'] + 2); ob = R.proc(obs); T = {}; mx = 0; t0 = time.time()
    for i in range(120):
        if mode == 'camlight+rerender-nominal': R.draw(['agentview'])
        if mode == 'pose+draw-agentview': R.set_pose(30, 6, 120); o = R.draw(['agentview']); R.set_nominal()
        obs, *_ = R.env.step(z['act'][ix[i]][None].astype(np.float32)); ob = R.proc(obs); mx = max(mx, float(np.abs(ob['observation.state'][0].numpy() - z['st'][ix[i + 1]]).max()))
    print('PROF', mode, 'max state diff over 120 steps', mx, 'ms/step', round((time.time() - t0) / 120 * 1000, 1), flush=True)
