# E-0057 p2 step 1 audit: no verdict unit in dev / training / earlier panels by task, scene, instruction and init-state content. Writes results/manifest_audit.json.
import json, os, collections
W = os.environ.get('E57', '/SSD/dl_imp_vla/work/E-0057'); R = W + '/results'
V = json.load(open(R + '/manifest.json'))['units']; D = json.load(open(R + '/dev_manifest.json'))['units']; std = json.load(open(W + '/std_ref.json'))
TRAIN = set(range(20, 39)); PRIOR = {0, 1}  # training rollouts used inits 20-38 (gate objection 4); E-0042 panel / p4 used inits 0, 1
out = {}
trainsha = {s['task']: {s['init_sha'][k] for k in TRAIN} for s in std}; priorsha = {s['task']: {s['init_sha'][k] for k in PRIOR} for s in std}
out['verdict_init_content_equals_training_state'] = [u['unit'] for u in V if u['init_sha'] in trainsha[u['task']]]
out['verdict_init_content_equals_E0042_state_0_1'] = [u['unit'] for u in V if u['setting'] == 'perturbed' and u['init_sha'] in priorsha[u['task']]]
out['verdict_nominal_idx_in_0_5_or_20_38'] = [u['unit'] for u in V if u['setting'] == 'nominal' and (u['init'] < 6 or u['init'] > 19)]
dk = {(u['task'], u['bddl_sha'], u['lang'], u['init_sha']) for u in D}; out['verdict_in_dev_by_content'] = [u['unit'] for u in V if (u['task'], u['bddl_sha'], u['lang'], u['init_sha']) in dk]
out['verdict_variant_names_in_dev'] = sorted({u['name'] for u in V if u['setting'] == 'perturbed'} & {u['name'] for u in D if u['setting'] == 'perturbed'})
out['verdict_prior_exposed'] = [u['unit'] for u in V if u['prior_exposed'] and u['setting'] == 'perturbed']
out['duplicate_units_verdict'] = len(V) - len({u['unit'] for u in V}); out['duplicate_units_dev'] = len(D) - len({u['unit'] for u in D}); out['seeds_unique_verdict'] = len({u['ep_seed'] for u in V}) == len(V)
cnt = collections.Counter((u['task'], u['family']) for u in V if u['setting'] == 'perturbed'); out['verdict_perturbed_strata'] = len(cnt); out['verdict_stratum_sizes'] = dict(collections.Counter(cnt.values())); out['verdict_two_unit_strata'] = [list(k) for k, v in cnt.items() if v == 2]
out['verdict_by_family'] = dict(collections.Counter(u['family'] for u in V)); out['verdict_by_task_perturbed'] = dict(collections.Counter(u['task'] for u in V if u['setting'] == 'perturbed')); out['verdict_nominal_by_task'] = dict(collections.Counter(u['task'] for u in V if u['setting'] == 'nominal'))
out['dev_by_family'] = dict(collections.Counter(u['family'] for u in D)); out['dev_prior_exposed_by_family'] = dict(collections.Counter(u['family'] for u in D if u['prior_exposed'] and u['setting'] == 'perturbed'))
out['objects_verdict_init'] = sorted({u['init'] for u in V if u['family'] == 'Objects Layout'}); out['nonobject_verdict_init_range'] = [min(u['init'] for u in V if u['setting'] == 'perturbed' and u['family'] != 'Objects Layout'), max(u['init'] for u in V if u['setting'] == 'perturbed' and u['family'] != 'Objects Layout')]
out['ok'] = not any(out[k] for k in ('verdict_init_content_equals_training_state', 'verdict_init_content_equals_E0042_state_0_1', 'verdict_nominal_idx_in_0_5_or_20_38', 'verdict_in_dev_by_content', 'verdict_variant_names_in_dev', 'verdict_prior_exposed')) and out['duplicate_units_verdict'] == 0 and out['duplicate_units_dev'] == 0 and out['seeds_unique_verdict']
json.dump(out, open(R + '/manifest_audit.json', 'w'), indent=1); print(json.dumps({k: (v if not isinstance(v, list) or len(v) < 6 else f'{len(v)} items') for k, v in out.items()}))
