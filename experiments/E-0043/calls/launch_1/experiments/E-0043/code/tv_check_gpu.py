# E-0043: is the GPU model the exported one? Torch FP32 on the GPU against the torch CPU outputs stored at export (ref.npz, 24 real frame pairs), for both checkpoints; input / output code against the official evaluator.
# Usage: tv_check_gpu.py cuda:G OUT.json
import sys, os, json, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from serve_tv43 import Model, S
R = {}
for ck, d in (('rel', '/q_pi9'), ('bc', '/q_pi9_bc')):
    M = Model(ck, sys.argv[1]); z = np.load(S + d + '/ref.npz'); y = np.concatenate([M.raw(z['pix'][i:i + 1], z['state'][i:i + 1], z['tt'], z['kpm'], z['sam']) for i in range(len(z['pix']))]); e = np.abs(y - z['ref'])
    R[ck] = dict(pairs=len(y), max_abs_diff_normalised=float(e.max()), mean_abs_output=float(np.abs(z['ref']).mean()), text_same=bool(np.array_equal(M.io.z['tt'][0], z['tt'][0])))
    if ck == 'rel':
        from turbovla.evaluation.suite_policy import TurboVLAPolicy
        o = TurboVLAPolicy(ckpt_path='/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth', dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch', bert_path='/SSD/huggingface/google-bert/bert-base-uncased', device='cpu', precision='fp32', verbose=False, stats_path=S + '/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json', stats_key='libero_all4_no_noops')
        g = np.random.default_rng(0); a, b = g.integers(0, 256, (2, 256, 256, 3), dtype=np.uint8); st = g.normal(size=8).astype(np.float32); p, s = o._build_batch([a], [b], [st]); pix, sn = M.io.pre(a, b, st); yy = g.normal(size=(12, 7)).astype(np.float32)
        R['io'] = dict(pix_max_diff=float(np.abs(p['dinov3'].numpy() - pix).max()), state_max_diff=float(np.abs(s.numpy() - sn).max()), action_max_diff=float(np.abs(np.stack([o._normalized_row_to_env_action(r) for r in yy]) - M.io.post(yy)).max()),
                       chunk_vs_official_cpu=float(np.abs(o.predict_env_action_chunk(a, b, M.io.names[0], st) - M.act(a, b, st, M.io.names[0])).max()))
json.dump(R, open(sys.argv[2], 'w'), indent=1); print(json.dumps(R, indent=1))
