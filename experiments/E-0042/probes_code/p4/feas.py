# p4 step 1 (feasibility): do the stored rollouts (act, st, F per step) replay from their known init state, and does a nominal re-render give the stored features?
# usage: E42CODE=.. python feas.py NPZ JSON EP TASK_LOCAL_ID [MAXSTEPS]
import sys, os, json, numpy as np, torch
sys.path.insert(0, os.environ['E42CODE']); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scene import Scene, CAMS; import policy
f, jf, ep, task = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); mx = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
A = json.load(open(jf))['args']; z = np.load(f, allow_pickle=True); ix = np.where(z['ep'] == ep)[0][:mx]; init, seed = A['init0'] + ep, A['seed'] + ep
print('file', f, 'ep', ep, 'rows', len(ix), 'init', init, 'seed', seed, 'task', task)
S = Scene(task); raw = S.reset(init, seed); H = policy.Head(S.desc, 'cuda:0')
rs_of = lambda r: (r['robot0_eef_pos'], r['robot0_eef_quat'], r['robot0_gripper_qpos'])
ds, df, prev = [], [], None
for k, i in enumerate(ix):
    rs = rs_of(raw); pic = S.draw(S.t, 'C', None)
    ob = policy.observation({'agentview': pic[CAMS[0]], 'robot0_eye_in_hand': pic[CAMS[1]]}, rs); st = ob['observation.state'][0].numpy()
    ds.append(float(np.abs(st - z['st'][i]).max()))
    if k in (0, 30): print('DBG', k, 'mine', st.round(4).tolist(), 'stored', z['st'][i].round(4).tolist())
    Fn = (H.feat(ob)[0] * H.C['Is']).half().cpu().numpy(); df.append(float(np.abs(Fn.astype(np.float32) - z['F'][i].astype(np.float32)).max()))
    raw, term = S.step(z['act'][i])
    if term: print('terminated at', k); break
ds, df = np.array(ds), np.array(df); sc = float(np.abs(z['F'][ix].astype(np.float32)).max())
print('state max abs diff: first 5', ds[:5].round(5).tolist(), 'max', ds.max(), 'mean', ds.mean(), 'at last', ds[-1])
print('feature max abs diff: first 5', df[:5].round(4).tolist(), 'max', df.max(), 'mean', df.mean(), '| stored feature max abs', sc)
json.dump(dict(file=f, ep=ep, init=init, seed=seed, n=len(ix), state_diff=ds.tolist(), feat_diff=df.tolist(), feat_scale=sc), open(os.environ.get('OUT', '/tmp/feas.json'), 'w'))
