# E-0058 Part B: official openpi pi05_libero (JAX, quantile normalisation, action_horizon 10, 10 flow steps) on the 20 recorded observations of b_timing.py,
# compared with our server's chunk (LeRobot port, 50-step chunk). Also times the official policy.infer and measures its own noise spread (two seeds).
# Usage (openpi venv): b_official.py OBS.npz OUT.json
import sys, os, json, time, numpy as np
os.environ.setdefault('OPENPI_DATA_HOME', '/SSD/dl_imp_vla/work/E-0058/openpi_data'); os.environ.setdefault('XLA_PYTHON_CLIENT_MEM_FRACTION', '0.5')
from openpi.training import config as _config; from openpi.policies import policy_config; from openpi_client import image_tools
Z = np.load(sys.argv[1]); cfg = _config.get_config('pi05_libero'); ck = '/SSD/dl_imp_vla/work/E-0058/openpi_data/openpi-assets/checkpoints/pi05_libero'
res = dict(config='pi05_libero', action_horizon=cfg.model.action_horizon, ckpt=ck, n=int(len(Z['task'])), units=[])
def mk(seed): return policy_config.create_trained_policy(cfg, ck, pytorch_device=None) if False else policy_config.create_trained_policy(cfg, ck)
P = mk(0); ex = lambda i: {'observation/image': image_tools.convert_to_uint8(image_tools.resize_with_pad(Z['img1'][i], 224, 224)), 'observation/wrist_image': image_tools.convert_to_uint8(image_tools.resize_with_pad(Z['img2'][i], 224, 224)), 'observation/state': Z['state'][i], 'prompt': str(Z['task'][i])}
P.infer(ex(0)); T = []
A1, A2 = [], []
for i in range(res['n']):
    t0 = time.perf_counter(); a = np.asarray(P.infer(ex(i))['actions']); T.append(1e3 * (time.perf_counter() - t0)); b = np.asarray(P.infer(ex(i))['actions']); A1.append(a); A2.append(b)
A1, A2, O = np.stack(A1), np.stack(A2), Z['chunk']; H = A1.shape[1]
rng = np.ptp(O[:, :H, :6].reshape(-1, 6), axis=0)  # per-dimension size of an action in our chunks
def rep(X, Y, nm):
    d = np.abs(X[:, :, :6] - Y[:, :H, :6] if Y.shape[1] >= H else None) if False else np.abs(X[:, :H, :6] - Y[:, :H, :6])
    g = (np.sign(X[:, :H, 6]) != np.sign(Y[:, :H, 6]))
    return dict(name=nm, max_abs=float(d.max()), mean_abs=float(d.mean()), mean_abs_first5=float(d[:, :5].mean()), max_over_action_range=float((d.max(axis=(0, 1)) / rng).max()), mean_over_action_range=float((d.mean(axis=(0, 1)) / rng).mean()), gripper_sign_mismatch=float(g.mean()))
res['official_vs_ours'] = rep(A1, O, 'official (draw 1) vs ours'); res['official_vs_official'] = rep(A1, A2, 'official draw 1 vs draw 2 (its own sampling noise)')
res['ours_action_range_per_dim'] = rng.tolist(); res['official_infer_ms_median'] = float(np.median(T)); res['official_infer_ms_p95'] = float(np.percentile(T, 95)); res['official_first_action'] = A1[0, 0].tolist(); res['ours_first_action'] = O[0, 0].tolist()
res['per_obs_max_abs_official_vs_ours'] = [float(np.abs(A1[i, :, :6] - O[i, :H, :6]).max()) for i in range(res['n'])]
json.dump(res, open(sys.argv[2], 'w'), indent=1); print({k: v for k, v in res.items() if k not in ('per_obs_max_abs_official_vs_ours',)})
