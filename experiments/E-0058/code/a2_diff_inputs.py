# E-0058 Part A step 2: first differing input between the released evaluator's path and our runner's path, same unit (task, init).
# Usage: a2_diff_inputs.py OUT.json GPU "task:init,task:init,..."   (run inside dlimp with E-0043's env.sh)
import sys, os, json, numpy as np, torch
out, gpu, units = sys.argv[1], int(sys.argv[2]), [tuple(map(int, u.split(':'))) for u in sys.argv[3].split(',')]
C = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code'; sys.path.insert(0, C); sys.path.insert(0, '/SSD/dl_imp_vla/baselines/turbovla')
dev = f'cuda:{gpu}'; R = {}
# ---- ours: Model of serve_tv43 (fp32, cached text features) ----
from serve_tv43 import Model
M = Model('rel', dev); io = M.io
# ---- released policy object, fp32, online BERT ----
from turbovla.evaluation.suite_policy import TurboVLAPolicy, rotate_libero_image
S = '/SSD/dl_imp_vla'
P = TurboVLAPolicy(ckpt_path='/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth', dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch', bert_path='/SSD/huggingface/google-bert/bert-base-uncased',
                   device=dev, precision='fp32', verbose=False, stats_path=S + '/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json', stats_key='libero_all4_no_noops')
# 1. text features: cached (ours) vs online encoder (released), all 10 Spatial instructions
tx = {}
with torch.inference_mode():
    for i, n in enumerate(io.names):
        t, kpm, sam = P.model.text_encoder([n], torch.device(dev)); t = t.float().cpu().numpy(); kpm = kpm.cpu().numpy(); sam = sam.cpu().numpy()
        tt, k2, s2 = io.text(n)
        tx[i] = dict(text=n, tok_shape=list(t.shape), cached_shape=list(tt.shape), max_abs_tt=float(np.abs(t - tt).max()) if t.shape == tt.shape else None, scale_tt=float(np.abs(t).max()), kpm_equal=bool(np.array_equal(kpm, k2)) if kpm.shape == k2.shape else None, sam_equal=bool(np.array_equal(sam, s2)) if sam.shape == s2.shape else None)
R['text'] = tx
# 2. observations on the same unit
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
bm = benchmark.get_benchmark_dict()['libero_spatial']()
def rel_obs(t, i):
    task = bm.get_task(t); f = os.path.join(get_libero_path('bddl_files'), task.problem_folder, task.bddl_file)
    env = OffScreenRenderEnv(bddl_file_name=f, camera_heights=256, camera_widths=256); env.seed(7); env.reset(); obs = env.set_init_state(bm.get_task_init_states(t)[i])
    for _ in range(10): obs, _, _, _ = env.step([0, 0, 0, 0, 0, 0, -1])
    r = dict(obs=obs, lang=task.language); env.close(); return r
def our_obs(t, i):
    from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env, make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
    cfg = LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256); env = make_env(cfg, n_envs=1)['libero_spatial'][t]; pre, _ = make_env_pre_post_processors(cfg, None)
    desc = env.call('task_description')[0]; w = env.envs[0]; w.init_state_id = i; obs, _ = env.reset(seed=[1000 + i]); o = pre(preprocess_observation(obs))
    a = (o['observation.images.image'][0].permute(1, 2, 0).numpy() * 255).round().astype(np.uint8); b = (o['observation.images.image2'][0].permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)
    r = dict(a=a, b=b, st=o['observation.state'][0].numpy().astype(np.float32), desc=desc); env.close(); return r
from turbovla.evaluation.policy import state_from_libero_obs
R['units'] = {}
for t, i in units:
    ro = rel_obs(t, i); oo = our_obs(t, i); ob = ro['obs']
    ra, rb = rotate_libero_image(ob['agentview_image']), rotate_libero_image(ob['robot0_eye_in_hand_image']); rs = state_from_libero_obs(ob)
    d = dict(lang_released=ro['lang'], lang_ours=oo['desc'], same_lang=ro['lang'] == oo['desc'],
             img_primary_maxabs=int(np.abs(ra.astype(int) - oo['a'].astype(int)).max()), img_primary_mean=float(np.abs(ra.astype(float) - oo['a']).mean()),
             img_wrist_maxabs=int(np.abs(rb.astype(int) - oo['b'].astype(int)).max()), img_wrist_mean=float(np.abs(rb.astype(float) - oo['b']).mean()),
             state_released=rs.tolist(), state_ours=oo['st'].tolist(), state_maxabs=float(np.abs(rs - oo['st']).max()))
    # flipped variants, to name an orientation difference if there is one
    for nm, f in dict(ud=lambda x: x[::-1], lr=lambda x: x[:, ::-1], both=lambda x: x[::-1, ::-1]).items(): d['img_primary_vs_' + nm] = float(np.abs(f(ra).astype(float) - oo['a']).mean())
    # 3. chunks: released path (own inputs) vs ours (own inputs) vs crossings
    rc = P.predict_normalized_action_chunk(ra, rb, ro['lang'], ob)  # (12, 7) normalised
    pix, st = io.pre(oo['a'], oo['b'], oo['st']); oc = M.raw(pix, st, *io.text(oo['desc']))[0][:12]
    pix2, st2 = io.pre(ra, rb, rs); c_imgrel = M.raw(pix2, st2, *io.text(oo['desc']))[0][:12]       # ours with the released unit's images and state
    c_imgours_textonline = None
    d['chunk_range'] = float(np.ptp(rc)); d['chunk_released_vs_ours'] = float(np.abs(rc - oc).max()); d['chunk_released_vs_ours_on_released_inputs'] = float(np.abs(rc - c_imgrel).max())
    d['chunk_mean_abs_released_vs_ours'] = float(np.abs(rc - oc).mean()); d['rc0'] = rc[0].tolist(); d['oc0'] = oc[0].tolist()
    R['units'][f'{t}:{i}'] = d; print(t, i, {k: v for k, v in d.items() if k not in ('state_released', 'state_ours', 'rc0', 'oc0')}, flush=True)
json.dump(R, open(out, 'w'), indent=1)
