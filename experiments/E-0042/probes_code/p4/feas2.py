# p4 step 1 (feasibility), standard-LIBERO env of the rollouts: replay stored actions from the known init state; compare the stored state / features with a nominal re-render.
# usage: runs.sh feas2.py NPZ JSON EP TASK MAXSTEPS OUT
import sys, os, json, numpy as np, torch
from rollenv import Roll
f, jf, ep, task, mx, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
A = json.load(open(jf))['args']; z = np.load(f, allow_pickle=True); ix = np.where(z['ep'] == ep)[0][:mx]; init, seed = A['init0'] + ep, A['seed'] + ep
R = Roll(task); obs = R.reset(init, seed); ob = R.proc(obs)
import policy_std as policy
H = policy.Head(json.load(open(jf))['desc'], os.environ.get('P4DEV', 'cuda:4')); ds, df, dpix = [], [], []; FN = []
for k, i in enumerate(ix):
    st = ob['observation.state'][0].numpy(); ds.append(float(np.abs(st - z['st'][i]).max()))
    if k in (0, 40): print('DBG', k, 'mine', st.round(3).tolist(), 'stored', z['st'][i].round(3).tolist())
    Fn = (H.feat(ob)[0] * H.C['Is']).half().cpu().numpy().astype(np.float32); df.append(float(np.abs(Fn - z['F'][i].astype(np.float32)).max())); FN.append(Fn)
    obs, *_ = R.env.step(z['act'][i][None].astype(np.float32)); ob = R.proc(obs)
ds, df = np.array(ds), np.array(df)
Z = z['F'][ix].astype(np.float32); FN = np.array(FN); n = len(ix)
print('RES state diff by step (first 60, x1000):', (ds[:60] * 1000).round(1).tolist())
for v in (0, 1): print('RES view', v, 'diff of my step k vs stored row k+j (mean over k<20), j=-3..4:', [round(float(np.mean([np.abs(FN[k, v] - Z[k + j, v]).max() for k in range(3, 20)])), 2) for j in range(-3, 5)])
sc = float(np.abs(z['F'][ix].astype(np.float32)).max())
print('RES state max abs diff: first 3', ds[:3].round(5).tolist(), 'max', ds.max(), 'mean', ds.mean(), 'last', ds[-1])
print('RES feature max abs diff: first 3', df[:3].round(4).tolist(), 'max', df.max(), 'mean', df.mean(), '| stored feature max abs', sc)
json.dump(dict(file=f, ep=ep, init=init, seed=seed, n=len(ix), state_diff=ds.tolist(), feat_diff=df.tolist(), feat_scale=sc), open(out, 'w'))
