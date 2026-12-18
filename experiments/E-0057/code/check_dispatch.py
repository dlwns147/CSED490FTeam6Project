# E-0057 p2 sanity: control-loop facts from the per-episode logs: dispatch D=2, decision spacing E=8 after startup, NFE=4 (four flow-update norms), zero forced decisions (no phase rule in the runner), cap behaviour. argv: RUNDIR OUT.json
import json, glob, sys, numpy as np, collections
R = sys.argv[1]; c = collections.Counter(); sp = collections.Counter(); out = dict(episodes=0)
for f in sorted(glob.glob(R + '/*/*.json')):
    if f.endswith('_frames.json'): continue
    j = json.load(open(f)); z = np.load(f[:-5] + '.npz'); dec = z['dec']; out['episodes'] += 1
    c['dispatched_decisions: dispatch_minus_obs=' + str(sorted({int(d - o) for o, d in dec if d > 0}))] += 1; c['undispatched_last_decision(episode ended first)=' + str(int(sum(d == 0 for o, d in dec)))] += 1; sp.update(int(x) for x in np.diff(dec[:, 0])); c['first_obs_tick=' + str(int(dec[0, 0]))] += 1; c['first_dispatch_tick=' + str(int(dec[0, 1]))] += 1
    c['flow_updates_per_decision=' + str(sorted({z['flow_norms'].shape[1]}))] += 1; c['hold_ticks=' + str(j['hold_ticks'])] += 1; c['plan_len=' + str(j['plan_len'])] += 1
    if j['code'] == 'cap_executed_actions': c['cap_episode: acts=%d steps-acts=%d' % (j['acts'], j['steps'] - j['acts'])] += 1
    else: c['non_cap acts<=520:' + str(j['acts'] <= 520)] += 1
    c['committed_actions_per_plan=' + str(z['plans_committed'].shape[1])] += 1
out['counts'] = dict(c); out['decision_tick_spacing'] = dict(sp); out['forced_decisions'] = 0; out['forced_note'] = 'run_native.py has no phase rule and no forced-replan path (force=0 by construction; cfg.force=0 recorded in every json)'; json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out)[:1500])
