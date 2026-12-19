# harness p5_text v1 (E-0058 p5 Part 2, cached text). For CK in rel, bc: (1) every cache entry of the deployed aux_CK.npz against the checkpoint's OWN live text encoder (whole checkpoint file): names, nearest-live match, embedding error, masks;
# (2) on 30 stored observations (the ten p4 cells x time 0, 12, 24, driven by our cached-text chunks as p4h): our model with the cached text vs the same model with the live text substituted (only text changed), and vs the reference evaluator
# (fp32, vision tower fp32, own live text) -- max abs error of the normalised chunk and of the executed arm commands in reference-normalised units; gripper sign differences. Usage: p5_text.py CK OUT.json
import sys, os, json, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import p4h
from p4h import stat
ck, out = sys.argv[1], sys.argv[2]; dev = os.environ.get('P4_DEV', 'cuda:0')
from serve_tv43 import Model
from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env, make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
from turbovla.evaluation import policy as bp
from libero.libero import benchmark
ours = Model(ck, dev); ref = p4h.load_ref(ck, dev, vis_fp32=True); res = dict(ck=ck, aux=f'aux_{ck}.npz', rows=[], entries=[])
amin, amax = ours.io.z['amin'], ours.io.z['amax']; scale = np.maximum((amax - amin) / 2, 1e-6)
bm = benchmark.get_benchmark_dict()['libero_spatial'](); lang = [bm.get_task(i).language for i in range(10)]; res['names_equal_task_language_in_order'] = ours.io.names == lang; res['n_entries'] = len(ours.io.names)
live = {}
for n in ours.io.names:
    with torch.inference_mode(): tt, kpm, sam = ref.model.text_encoder([n], device=torch.device(dev))
    live[n] = (tt.float().cpu().numpy(), kpm.cpu().numpy(), sam.cpu().numpy())
for i, n in enumerate(ours.io.names):
    d = [stat(live[m][0], ours.io.z['tt'][i:i + 1])[0] for m in ours.io.names]
    res['entries'].append(dict(i=i, name=n, tt_err_own=d[i], nearest_live_index=int(np.argmin(d)), nearest_is_own=bool(np.argmin(d) == i), tt_err_next_best=float(sorted(d)[1]), kpm_eq=bool((live[n][1] == ours.io.z['kpm'][i:i + 1]).all()), sam_eq=bool((live[n][2] == ours.io.z['sam'][i:i + 1]).all())))
envs = {}
for (t, i) in p4h.CELLS:
    if t not in envs:
        cfg = LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256); envs[t] = (make_env(cfg, n_envs=1)['libero_spatial'][t], make_env_pre_post_processors(cfg, None)[0])
    env, pre = envs[t]; w = env.envs[0]; desc = env.call('task_description')[0]; w.init_state_id = i
    obs, _ = env.reset(seed=[43000 + 100 * t + i]); chunk = None
    for tp in (0, 12, 24):
        if tp:
            for k_ in range(12): obs, *_ = env.step(np.asarray(chunk[k_], np.float32)[None])
        o1 = pre(preprocess_observation(obs)); img = [(o1[k][0].permute(1, 2, 0).numpy() * 255).round().clip(0, 255).astype(np.uint8) for k in ('observation.images.image', 'observation.images.image2')]; st = o1['observation.state'][0].numpy().astype(np.float32)
        pix, st_n = ours.io.pre(img[0], img[1], st); y_c = bp.sanitize_pred_chunk(ours.raw(pix, st_n, *ours.io.text(desc))[0]); y_l = bp.sanitize_pred_chunk(ours.raw(pix, st_n, *live[desc])[0])
        y_ref = ref.predict_normalized_action_chunk(img[0], img[1], desc, st); e_c = ours.io.post(ours.raw(pix, st_n, *ours.io.text(desc))[0]); e_l = ours.io.post(ours.raw(pix, st_n, *live[desc])[0]); e_ref = ref.predict_env_action_chunk(img[0], img[1], desc, st)
        row = dict(task=t, init=i, t=tp, cached_vs_live_sub_norm=stat(y_c, y_l), cached_vs_ref_norm=stat(y_c, y_ref), live_sub_vs_ref_norm=stat(y_l, y_ref), arm_cmd_cached_vs_ref_refnorm=float((np.abs(e_c[:, :6] - e_ref[:, :6]) / scale[:6]).max()),
                   arm_cmd_cached_vs_live_sub_refnorm=float((np.abs(e_c[:, :6] - e_l[:, :6]) / scale[:6]).max()), grip_sign_diff_cached_vs_ref=int((e_c[:, 6] != e_ref[:, 6]).sum()), grip_sign_diff_cached_vs_live_sub=int((e_c[:, 6] != e_l[:, 6]).sum()))
        res['rows'].append(row); chunk = e_c; print(json.dumps(row), flush=True)
R = res['rows']; res['summary'] = dict(max_cached_vs_live_sub_norm=max(r['cached_vs_live_sub_norm'][0] for r in R), max_cached_vs_ref_norm=max(r['cached_vs_ref_norm'][0] for r in R), max_arm_cmd_cached_vs_ref_refnorm=max(r['arm_cmd_cached_vs_ref_refnorm'] for r in R),
    max_arm_cmd_cached_vs_live_sub_refnorm=max(r['arm_cmd_cached_vs_live_sub_refnorm'] for r in R), grip_sign_diffs=sum(r['grip_sign_diff_cached_vs_ref'] for r in R), tt_err_own_max=max(e['tt_err_own'] for e in res['entries']), all_nearest_own=all(e['nearest_is_own'] for e in res['entries']), all_masks_equal=all(e['kpm_eq'] and e['sam_eq'] for e in res['entries']))
json.dump(res, open(out, 'w'), indent=1); print(json.dumps(res['summary']))
