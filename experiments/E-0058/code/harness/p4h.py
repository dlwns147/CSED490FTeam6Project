# harness p4h v1 (the 'bc' reference = the evaluator loading the whole file turbo_bcall.pth; ours = released + bc_weights.pt + aux_bc.npz as served)
# harness p4h v1 (E-0058 p4). Part 1 'adapt': the same stored observations through the released evaluator's policy path and through our moving runner's path
# (tv_io + stored text features, the files the Pi uses), FP32, per cell and time point. Usage: p4h.py adapt CK(rel|bc) OUT.json [--cells cells.json]
import sys, os, json, time, hashlib, numpy as np, torch
E43 = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code'; TV = '/SSD/dl_imp_vla/baselines/turbovla'; A = '/SSD/dl_imp_vla/work/E-0043/tv'
sys.path[:0] = [E43, TV, TV + '/third_party/vla_adapter', '/NAS/SJ/POSTECH/dl_imp/project/vla_gate']
CELLS = [(2,27),(2,10),(2,11),(8,4),(8,47),(8,10),(6,10),(6,11),(9,10),(9,11)]
def load_ref(ck, dev, vis_fp32=False):
    from turbovla.evaluation.suite_policy import TurboVLAPolicy
    p = TurboVLAPolicy(ckpt_path=('/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth' if ck == 'bc' else '/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth'), dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch', bert_path='/SSD/huggingface/google-bert/bert-base-uncased',
        device='cpu', precision='fp32', verbose=False, stats_path=TV + '/experiments/libero/configs/libero_all4_stats.json', stats_key='libero_all4_no_noops')
    p.model.float().to(dev).eval(); p.device = torch.device(dev)
    if vis_fp32: p.model.vision_encoder.set_compute_precision('fp32')
    return p
def sd_hash(m):
    h = hashlib.sha256()
    for k, v in sorted(m.state_dict().items()): h.update(k.encode()); h.update(v.detach().cpu().float().numpy().tobytes())
    return h.hexdigest()[:16]
def stat(a, b): d = np.abs(np.asarray(a, np.float64) - np.asarray(b, np.float64)); return float(d.max()), float(d.mean())
def adapt(ck, out, dev='cuda:0', cells=CELLS):
    from serve_tv43 import Model
    from lerobot.envs.configs import LiberoEnv; from lerobot.envs.factory import make_env, make_env_pre_post_processors; from lerobot.envs.utils import preprocess_observation
    from turbovla.evaluation import policy as bp
    ours = Model(ck, dev); ref = load_ref(ck, dev); ref2 = load_ref(ck, dev, vis_fp32=True)
    res = dict(ck=ck, hash_ours=sd_hash(ours.m), hash_ref=sd_hash(ref.model), hash_ref_fp32vis=sd_hash(ref2.model), rt=ours.rt, rows=[], text=[])
    amin, amax = ours.io.z['amin'], ours.io.z['amax']; scale = np.maximum((amax - amin) / 2, 1e-6)  # arm dims: normalised-unit divisor
    # text: stored features against the model's own live text encoder
    for i, n in enumerate(ours.io.names):
        with torch.inference_mode(): tt, kpm, sam = ref.model.text_encoder([n], device=torch.device(dev))
        res['text'].append(dict(task=n, tt=stat(tt.float().cpu().numpy(), ours.io.z['tt'][i:i+1]), kpm_eq=bool((kpm.cpu().numpy() == ours.io.z['kpm'][i:i+1]).all()), sam_eq=bool((sam.cpu().numpy() == ours.io.z['sam'][i:i+1]).all())))
    envs = {}
    for (t, i) in cells:
        if t not in envs:
            cfg = LiberoEnv(task='libero_spatial', task_ids=[t], observation_height=256, observation_width=256); envs[t] = (make_env(cfg, n_envs=1)['libero_spatial'][t], make_env_pre_post_processors(cfg, None)[0])
        env, pre = envs[t]; w = env.envs[0]; R = w._env.env
        if not hasattr(w, '_p4'):
            w._p4 = True; _o = w._env.step
            def _st(a, _o=_o, w=w): r = _o(a); w._last = r[0]; return r
            w._env.step = _st
        desc = env.call('task_description')[0]; w.init_state_id = i
        obs, _ = env.reset(seed=[43000 + 100 * t + i])
        chunk = None
        for tp in (0, 12, 24):
            if tp:
                for k_ in range(12): obs, *_ = env.step(np.asarray(chunk[k_], np.float32)[None])
            o1 = pre(preprocess_observation(obs)); img = [(o1[k][0].permute(1, 2, 0).numpy() * 255).round().clip(0, 255).astype(np.uint8) for k in ('observation.images.image', 'observation.images.image2')]; st = o1['observation.state'][0].numpy().astype(np.float32)
            raw = w._last; rp = bp.rotate_libero_image(raw['agentview_image']); rw = bp.rotate_libero_image(raw['robot0_eye_in_hand_image']); rst = bp.state_from_libero_obs(raw)
            row = dict(task=t, init=i, t=tp, desc_in_names=desc in list(ours.io.names), pic_raw_vs_runner=[stat(rp, img[0]), stat(rw, img[1])], state_raw_vs_runner=stat(rst, st))
            pix, st_n = ours.io.pre(img[0], img[1], st); yo = ours.raw(pix, st_n, *ours.io.text(desc))[0]; yo_s = bp.sanitize_pred_chunk(yo)
            ours_env = ours.io.post(yo)
            ref_raw = ref.predict_normalized_action_chunk(rp, rw, desc, raw)             # evaluator path, its own pictures / state / live text
            ref_st = ref.predict_normalized_action_chunk(img[0], img[1], desc, st)       # evaluator policy on the runner's stored pictures and state
            ref_st2 = ref.predict_normalized_action_chunk(img[0], img[1], desc, st)      # again: floor
            ref_v32 = ref2.predict_normalized_action_chunk(img[0], img[1], desc, st)     # evaluator policy with the vision tower in fp32 (as the Pi / our server)
            e_ref = ref.predict_env_action_chunk(img[0], img[1], desc, st); e_ref_raw = ref.predict_env_action_chunk_from_obs(raw, desc); e_v32 = ref2.predict_env_action_chunk(img[0], img[1], desc, st)
            n = lambda x: float((np.abs(np.asarray(x, np.float64)) ).max())
            row.update(floor_ref_vs_ref=stat(ref_st, ref_st2), ours_vs_ref_samein=stat(yo_s, ref_st), ours_vs_ref_vis32=stat(yo_s, ref_v32), ref_vs_ref_vis32=stat(ref_st, ref_v32), ours_vs_ref_raw=stat(yo_s, ref_raw), ref_samein_vs_raw=stat(ref_st, ref_raw),
                env_ours_vs_ref=stat(ours_env, e_ref), env_ours_vs_ref_raw=stat(ours_env, e_ref_raw), env_ours_vs_vis32=stat(ours_env, e_v32),
                env_arm_norm_ours_vs_ref=float((np.abs(ours_env[:, :6] - e_ref[:, :6]) / scale[:6]).max()), grip_sign_diff=int((ours_env[:, 6] != e_ref[:, 6]).sum()), grip_sign_diff_vis32=int((ours_env[:, 6] != e_v32[:, 6]).sum()), chunk_shape=list(ref_st.shape))
            res['rows'].append(row); chunk = ours_env
            print(json.dumps(row), flush=True)
    json.dump(res, open(out, 'w'), indent=1)
if __name__ == '__main__':
    if sys.argv[1] == 'adapt': adapt(sys.argv[2], sys.argv[3], dev=os.environ.get('P4_DEV', 'cuda:0'), cells=CELLS[:int(os.environ.get('P4_NCELLS', 10))])
