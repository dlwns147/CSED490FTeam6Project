# Sanity 1: step-by-step comparison with E-0032's runner (rt_gate/rt_eval_exp.py). sanity_steps.py REF.json RUN.npz ...  (pairs)
# Hand xyz, gripper command and the xyz action of every step; the reference logs 4 (hand, action) and 2 (gripper) decimals.
import sys, json, numpy as np
for r, f in zip(sys.argv[1::2], sys.argv[2::2]):
    d = json.load(open(r)); q = d['rows'][0]; T = np.array(q['tr']); Z = np.load(f); J = json.load(open(f[:-4] + '.json')); n = min(len(T), len(Z['act'])); h = np.abs(T[:n, 4:7] - Z['hand'][:n]).max(1); a = np.abs(T[:n, 12:15] - Z['act'][:n, :3]).max(1); g = np.abs(T[:n, 7] - Z['act'][:n, 6])
    bad = np.where((h > 6e-5) | (a > 6e-5) | (g > 6e-3))[0]
    print(r.split('/')[-1], 'vs', f.split('/')[-1], '| steps', len(T), len(Z['act']), '| same text', d['desc'] == J['desc'], '| same outcome', bool(q['ok']) == J['ok'], '| first differing step', int(bad[0]) if len(bad) else None, '| max hand diff cm %.4f, action %.5f' % (100 * h.max(), a.max()))
