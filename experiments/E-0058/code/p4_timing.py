# E-0058 p4 Part 3 (copy of b_timing.py with E = actions executed between decisions as argv[3] (openpi: 5 of its 10) and the host load recorded):
# E-0058 Part B: end-to-end time of one pi0.5 decision through our deployment path (client -> pickled request -> server -> chunk), 200 decisions on real observations,
# and the 50 ms steps that follow. Also saves the 20 first observations + the replies (b_obs20.npz) for the comparison with the official path.
# Usage: b_timing.py PORT OUT.json   (inside dlimp, E-0043 env; server = serve_pi05_43.py)
import sys, os, json, time, socket, struct, pickle, numpy as np, torch
port, out = int(sys.argv[1]), sys.argv[2]; EXE = int(sys.argv[3]) if len(sys.argv) > 3 else 8; LOADS = []
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env, make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
def rd(c, n):
    b = bytearray()
    while len(b) < n: b += c.recv(n - len(b))
    return bytes(b)
c = socket.create_connection(('127.0.0.1', port)); c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
def call(m):
    b = pickle.dumps(m); t0 = time.perf_counter(); c.sendall(struct.pack('!I', len(b)) + b); n = struct.unpack('!I', rd(c, 4))[0]; r = pickle.loads(rd(c, n)); return r, 1e3 * (time.perf_counter() - t0)
obs, rows, saved = [], [], dict(img1=[], img2=[], state=[], task=[], chunk=[])
for t in range(10):  # 20 observations per task would be the whole run; take 20 decisions per task along a real episode (zero actions + chunk replay is not needed: observations come from the scene at init and after executing the server's own chunk)
    cfg = LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][t]; pre, _ = make_env_pre_post_processors(cfg, None)
    desc = env.call('task_description')[0]; w = env.envs[0]; w.init_state_id = 2; o, _ = env.reset(seed=[58000 + t]); call(dict(reset=True, task=desc))
    for k in range(20):
        oc = pre(preprocess_observation(o)); img = {kk: (oc[kk][0].permute(1, 2, 0).numpy() * 255).round().astype(np.uint8) for kk in ('observation.images.image', 'observation.images.image2')}
        st = oc['observation.state'][0].numpy().astype(np.float32); r, ms = call(dict(images=img, state=st, task=desc, key=[58000, t * 100 + k]))
        rows.append(dict(task=t, k=k, rtt_ms=ms, server_ms=r['ms'], load1=os.getloadavg()[0]))
        if k < 2 and len(saved['task']) < 20: saved['img1'].append(img['observation.images.image']); saved['img2'].append(img['observation.images.image2']); saved['state'].append(st); saved['task'].append(desc); saved['chunk'].append(np.asarray(r['chunk'], np.float32))
        for a in np.asarray(r['chunk'], np.float32)[:EXE]: o, *_ = env.step(a[None])  # execute 8 actions (E8) so the next observation is a later scene state
    env.close()
rt = np.array([r['rtt_ms'] for r in rows]); sv = np.array([r['server_ms'] for r in rows]); first = [r['rtt_ms'] for r in rows if r['k'] == 0]
res = dict(executed_per_decision=EXE, load1_median=float(np.median([r['load1'] for r in rows])), load1_max=float(max(r['load1'] for r in rows)), n=len(rows), rtt_median=float(np.median(rt)), rtt_p95=float(np.percentile(rt, 95)), rtt_max=float(rt.max()), server_median=float(np.median(sv)), server_p95=float(np.percentile(sv, 95)),
           steps_50ms_median=int(np.ceil(np.median(rt) / 50)), steps_50ms_p95=int(np.ceil(np.percentile(rt, 95) / 50)), first_call_per_task_ms=first, rows=rows)
json.dump(res, open(out, 'w')); print({k: v for k, v in res.items() if k not in ('rows', 'first_call_per_task_ms')})
np.savez(out.replace('.json', '_obs20.npz'), img1=np.stack(saved['img1']), img2=np.stack(saved['img2']), state=np.stack(saved['state']), task=np.array(saved['task']), chunk=np.stack(saved['chunk']))
