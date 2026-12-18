# E-0057 p2 sanity (native adapter vs the stock benchmark environment), one development unit per setting. GPU via --dev. Writes results/sanity_native.json.
#  A reset state / perturbation parameters / instruction / success flags / images: stock OffScreenRenderEnv (same call sequence, no snapshot hook, noise off) against Scene57 for a fixed seeded action sequence (30 steps).
#  B Sensor: stock corruption (noise on, global numpy stream seeded) against Scene57's corrupt() on the stock's own uncorrupted image.
#  C policy57.Head.plan against the p4 policy.Head.plan on the same observations (plain and incumbent): arrays equal.
import os, sys, json, numpy as np, torch
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, C); W = os.path.abspath(C + '/..'); dev = sys.argv[1] if len(sys.argv) > 1 else 'cuda:4'; torch.cuda.set_device(int(dev.split(':')[1]))
from scene57 import Scene, CAMS, corrupt; from libero.libero.envs import OffScreenRenderEnv
D = json.load(open(W + '/results/dev_manifest.json'))['units']; CAT = {r['name']: r['id'] for r in json.load(open(W + '/catalog_raw.json'))}
pick = {}
for u in D: pick.setdefault(u['family'], u)
rng = np.random.RandomState(7); ACT = [np.concatenate([rng.uniform(-0.4, 0.4, 6), [-1.0 if k % 20 < 10 else 1.0]]) for k in range(30)]
res = {}; keep = None
for fam, u in pick.items():
    r = {}; S = Scene(CAT[u['name']]) if u['setting'] == 'perturbed' else Scene(None, u['name'], u['lang']); seed = u['ep_seed']
    # stock path: the benchmark's own calls only
    from libero.libero import get_libero_path
    bddl = (f"{get_libero_path('bddl_files')}/libero_10/{S.tk.bddl_file}" if u['setting'] == 'perturbed' else f"{get_libero_path('bddl_files')}/libero_10/{u['name']}.bddl") if hasattr(S, 'tk') else f"{get_libero_path('bddl_files')}/libero_10/{u['name']}.bddl"
    K = OffScreenRenderEnv(bddl_file_name=bddl, camera_heights=256, camera_widths=256); sev = K.noise; K.reset(); n0 = len(K.env.object_property_initializers)
    np.random.seed(seed); del K.env.object_property_initializers[n0:]; K.env.horizon = 10 ** 8; K.seed(seed); K.noise = 0; K.reset(); raw = K.set_init_state(S.init[u['init'] % len(S.init)] if u['setting'] == 'perturbed' else S.init[u['init']])
    for _ in range(10): raw, *_ = K.step([0, 0, 0, 0, 0, 0, -1])
    ours = S.reset(u['init'], seed, native=False)
    r['sev'] = sev; r['instruction_equal'] = (S.desc == (S.tk.language if hasattr(S, 'tk') else u['lang'])) and S.desc == u['lang']; r['qpos_reset_equal'] = bool(np.array_equal(K.env.sim.data.qpos, S.R.sim.data.qpos)); r['qpos_reset_maxdiff'] = float(np.abs(K.env.sim.data.qpos - S.R.sim.data.qpos).max())
    m1, m2 = K.env.sim.model._model, S.R.sim.model._model; pd = {}
    for k in ('cam_pos', 'cam_quat', 'cam_fovy', 'light_pos', 'light_dir', 'light_diffuse', 'light_ambient', 'light_specular', 'geom_rgba', 'mat_rgba', 'geom_matid', 'tex_data', 'body_pos', 'body_quat', 'geom_size'): pd[k] = bool(np.array_equal(getattr(m1, k), getattr(m2, k)))
    r['perturbation_params_equal'] = pd; im_eq = []; st_eq = []; ok_eq = []; maxd = 0.0
    for t in range(1, 31):
        raw, _, dn, _ = K.step(ACT[t - 1]); o2, d2 = S.step(ACT[t - 1]); pic = S.draw(t, 'P', None)  # t-th picture of ours, uncorrupted
        im_eq.append(all(np.array_equal(raw[c + '_image'][::-1] if False else raw[c + '_image'], pic[c]) for c in CAMS)); st_eq.append(bool(np.array_equal(K.env.sim.data.qpos, S.R.sim.data.qpos))); ok_eq.append(bool(K.check_success()) == bool(S.P.check_success()))
        if t == 1: img_diff = {c: float(np.abs(raw[c + '_image'].astype(int) - pic[c].astype(int)).max()) for c in CAMS}
        keep_raw = raw
    r['images_equal_30_steps'] = int(sum(im_eq)); r['qpos_equal_30_steps'] = int(sum(st_eq)); r['success_flag_equal_30_steps'] = int(sum(ok_eq)); r['first_step_image_maxdiff'] = img_diff
    if sev:  # B: corruption: stock with noise on, global stream seeded, against ours on the same uncorrupted image
        K.noise = sev; np.random.seed(555); raw2, *_ = K.step(ACT[0]); un = None
        K.noise = 0; K2 = K; cur = raw2['agentview_image']
        # recompute: the stock noisy image is the corruption of the stock clean image of the same step; re-run the same step on a second stock env state is not possible, so compare statistically: ours on a clean image with the same seed.
        r['sensor_note'] = 'stock noisy image drawn with global stream seeded 555 at the step call; compared below on the next two lines'
        K3 = OffScreenRenderEnv(bddl_file_name=bddl, camera_heights=256, camera_widths=256); n0 = len(K3.env.object_property_initializers); K3.reset(); del K3.env.object_property_initializers[n0:]; K3.seed(seed); K3.noise = 0; K3.reset(); K3.set_init_state(S.init[u['init']]); [K3.step([0, 0, 0, 0, 0, 0, -1]) for _ in range(10)]
        K4 = OffScreenRenderEnv(bddl_file_name=bddl, camera_heights=256, camera_widths=256); n0 = len(K4.env.object_property_initializers); K4.reset(); del K4.env.object_property_initializers[n0:]; K4.seed(seed); K4.noise = sev; K4.reset(); K4.set_init_state(S.init[u['init']]); [K4.step([0, 0, 0, 0, 0, 0, -1]) for _ in range(10)]
        np.random.seed(555); ra, *_ = K3.step(ACT[0]); np.random.seed(555); rb, *_ = K4.step(ACT[0])  # clean vs noisy stock step with the same global seed before the call
        np.random.seed(555); ours_c = np.asarray(corrupt(ra['agentview_image'], sev)); r['sensor_stock_noisy_equals_ours_corrupt_of_stock_clean'] = bool(np.array_equal(ours_c, rb['agentview_image'])); r['sensor_corrupt_maxdiff'] = float(np.abs(ours_c.astype(int) - rb['agentview_image'].astype(int)).max())
        r['sensor_wrist_unchanged_in_stock'] = bool(np.array_equal(ra['robot0_eye_in_hand_image'], rb['robot0_eye_in_hand_image']))
        K3.close(); K4.close()
    if keep is None and u['setting'] == 'perturbed' and fam == 'Camera Viewpoints': keep = (u, S)
    res[fam] = r; print(fam, {k: v for k, v in r.items() if k != 'perturbation_params_equal'}, 'params_all_equal', all(pd.values()), flush=True)
    K.close(); S.P.close(); del S, K
# C: policy equivalence on a real observation
sys.path.insert(0, '/SSD/dl_imp_vla/work/E-0042/p4work/cc'); import importlib.util
from policy57 import Head as H57, observation
S = Scene(CAT[pick['Camera Viewpoints']['name']]); u = pick['Camera Viewpoints']; raw = S.reset(u['init'], u['ep_seed'], native=False)
for _ in range(9): S.step(ACT[_])
pics = [S.draw(t, 'P', None) for t in (8, 9)]; rs = lambda r: (np.array(r['robot0_eef_pos']), np.array(r['robot0_eef_quat']), np.array(r['robot0_gripper_qpos']))
raw8, _ = S.step(ACT[9]); o1 = observation(S.draw(10, 'P', None), rs(raw8)); o0 = observation(S.draw(9, 'P', None), rs(raw8))
pol = {}
for ck in ('t2_l10_dagger3bcall.pt', 't2_l10_p4_plain.pt'):
    os.environ['P4CKPT'] = ck; spec = importlib.util.spec_from_file_location('policy_p4_' + ck[:6], '/SSD/dl_imp_vla/work/E-0042/p4work/cc/policy.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    h0 = m.Head(S.desc, dev); a0 = h0.plan(o1, o0, seed=12345); h1 = H57(ck, dev); h1.set_text(S.desc); a1, nr = h1.plan(o1, o0, seed=12345); pol[ck] = dict(equal=bool(np.array_equal(a0, a1)), maxdiff=float(np.abs(a0 - a1).max()), norms=nr)
    del h0, h1
res['policy_equal'] = pol; print('policy', pol)
json.dump(res, open(W + '/results/sanity_native.json', 'w'), indent=1)
