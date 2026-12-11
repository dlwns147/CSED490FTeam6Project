#!/usr/bin/env python3
"""E-0024 smoke checks (fix round 2): (1) exact no-op replay: observation-frame hashes, raw commands, applied controller goals and
poses identical through the 8th executed action (and the whole logged window); (2) alignment of the opening signals
(decision/execution indices, raw vs clipped command, controller goal, realized pose, tr2 command); (3) scene invariants across the
pose arms (settled non-robot state hashes) and pair eligibility."""
import json, sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import score as S
R = 'experiments/E-0024/results/smoke'
ld = lambda p: json.load(open(p))['rows'][0]
nom, pert, rep = ld(f'{R}/rollouts/nom_t270_n0.json'), ld(f'{R}/rollouts/pert_t270_n0.json'), ld(f'{R}/replay/pert_t270_n0.json')
res = {}
def window(x, k=S.KOPEN):
    """tr3 rows through the 8th executed action PLUS the next row: each row's obs_sha is taken before env.step, so the row after the
    8th execution carries the post-step observation of that action."""
    st = S.exec_steps(x, k); last = st[-1]['t']
    return [e for e in x['tr3'] if e['t'] <= last + 1]
a, b = window(pert), window(rep)
res['replay_window_steps'] = (len(a), len(b))
res['replay_post8_obs_row_present'] = bool(a and b and a[-1]['t'] == S.exec_steps(pert)[-1]['t'] + 1 and b[-1]['t'] == a[-1]['t'])
res['replay_post8_obs_sha_equal'] = bool(res['replay_post8_obs_row_present'] and a[-1]['obs_sha'] == b[-1]['obs_sha'])
res['replay_obs_sha_equal'] = all(x['obs_sha'] == y['obs_sha'] for x, y in zip(a, b)) and len(a) == len(b)
res['replay_raw_equal'] = all(x['raw'] == y['raw'] for x, y in zip(a, b))
res['replay_goal_maxdiff'] = float(max(np.abs(np.array(x['goal_pos']) - np.array(y['goal_pos'])).max() for x, y in zip(a, b)))
res['replay_ee_post_maxdiff'] = float(max(np.abs(np.array(x['ee_post']) - np.array(y['ee_post'])).max() for x, y in zip(a, b)))
n = min(len(pert['tr']), len(rep['tr']))
res['replay_tr_maxdiff_whole'] = float(np.abs(np.array(pert['tr'])[:n] - np.array(rep['tr'])[:n]).max())
res['replay_scene0_equal'] = pert['scene0'] == rep['scene0']
res['replay_ok_len'] = [pert['ok'], rep['ok'], len(pert['tr']), len(rep['tr'])]
# alignment (per arm)
for nm, x in (('nom', nom), ('pert', pert)):
    st = S.exec_steps(x); tr2 = {r[0]: r for r in x['tr2']}; sc = x['ctrl']['output_max'][0]
    al = dict(n_exec=len(st), exec_t=[e['t'] for e in st], t_plan=[e['t_plan'] for e in st], i_in_plan=[e['i'] for e in st],
              first_exec_vs_old_nonzero_rule=[S._first_exec(x['tr']), st[0]['t']],
              tr2_cmd_eq_raw=all(np.allclose(tr2[e['t']][-7:], e['raw'], atol=1e-3) for e in st),
              ee_post_eq_next_ee_pre=all(np.allclose(st[j]['ee_post'], [e for e in x['tr3'] if e['t'] == st[j]['t'] + 1][0]['ee_pre'], atol=1e-6) for j in range(len(st) - 1)),
              goal_minus_pre_over_scale=[[round(v, 3) for v in ((np.array(e['goal_pos']) - np.array(e['ee_pre'])) / sc).tolist()] for e in st[:3]],
              clip_xyz=[[round(v, 3) for v in e['clip'][:3]] for e in st[:3]], raw_xyz=[[round(v, 3) for v in e['raw'][:3]] for e in st[:3]],
              realized_over_scale=[[round(v, 3) for v in ((np.array(e['ee_post']) - np.array(e['ee_pre'])) / sc).tolist()] for e in st[:3]],
              zero_translation_steps_in_window=[int(np.abs(e['raw'][:3]).sum() < 1e-6) for e in st],
              contact_pairs_step0=st[0]['robot_contacts'][:4], ncon_by_step=[e['ncon'] for e in st], ctrl=x['ctrl'])
    res['align_' + nm] = al
# scene invariants across pose arms + eligibility
sa, sb = nom['scene0'], pert['scene0']
res['scene_nonrobot_bodies_equal'] = sa['nonrobot_bodies_sha'] == sb['nonrobot_bodies_sha']
res['scene_nonrobot_qpos_equal'] = sa['nonrobot_qpos_sha'] == sb['nonrobot_qpos_sha']
res['nonrobot_body_maxdiff']=max(float(np.abs(np.array(sa['bodies'][k])-np.array(sb['bodies'][k])).max()) for k in sa['bodies'])
res['arm_qpos_maxdiff_rad'] = float(np.abs(np.array(sa['arm_qpos']) - np.array(sb['arm_qpos'])).max())
res['obs0_sha_differs_across_arms'] = sa['obs0_sha'] != sb['obs0_sha']
res['scene0_nom_note'] = sa['note']
json.dump(res, open(f'{R}/smoke_check.json', 'w'), indent=1)
print(json.dumps(res, indent=1))
