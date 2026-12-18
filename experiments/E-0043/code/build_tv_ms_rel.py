# p2: results/tv_pi_ms_rel.json (format of tv_pi_ms.json) from the released checkpoint's steady phase on the Pi, and its comparison with BC. Usage (from experiments/E-0043): build_tv_ms_rel.py
import json, glob, numpy as np
R = 'results'; L = [json.loads(l) for l in open(R + '/boardlogs_tv_rel/tv.jsonl')]; T = json.load(open(R + '/tv_board_rel.json')); B = json.load(open(R + '/tv_board_bc.json')); bc = json.load(open(R + '/tv_pi_ms.json'))['ms']
n = T['steady']['decisions']; L = L[-n:]; assert len(L) == n and all(x['policy'] == 'tv_rel' for x in L); ms = [x['total'] for x in L]
assert abs(float(np.median(ms)) - T['steady']['ms'][0]) < 1.0, 'board log and client log disagree'
json.dump(dict(note="TurboVLA RELEASED checkpoint (FP32, 4 threads) on the Pi 5: time of every decision (image + state preparation, network, output step) in 20 min of steady use, one request per 1.8 s; results/boardlogs_tv_rel/tv.jsonl, the board's own log (last %d lines = the steady phase). Stage S arm TV draws from these." % n, ms=ms), open(R + '/tv_pi_ms_rel.json', 'w'))
st = lambda x: np.ceil(np.array(x) / 50).astype(int); q = lambda x: [round(float(v), 1) for v in (*np.percentile(x, [50, 5, 95]), np.min(x), np.max(x))]
cnt = lambda x: {int(k): int((st(x) == k).sum()) for k in np.unique(st(x))}; a, b = st(ms), st(bc)
out = dict(rel=dict(n=len(ms), ms_median_p5_p95_min_max=q(ms), steps=cnt(ms), share_steps=round(float(np.mean(a == 24)), 3), mean_steps=float(a.mean()), temp_max=max(x['temp'] for x in L), mhz_min=min(x['mhz'] for x in L), prep_median=float(np.median([x['prep'] for x in L])), net_median=float(np.median([x['net'] for x in L])), post_median=float(np.median([x['post'] for x in L])), peak_mb=max(x['peak_mb'] for x in L)),
           bc=dict(n=len(bc), ms_median_p5_p95_min_max=q(bc), steps=cnt(bc), mean_steps=float(b.mean())), median_ms_per_2min_rel=T['steady']['median_ms_per_2min'], median_gap_ms=round(float(np.median(ms)) - float(np.median(bc)), 2),
           ks_like_max_cdf_gap=float(max(abs(np.mean(a <= k) - np.mean(b <= k)) for k in range(20, 40))), parity=T['parity'])
json.dump(out, open(R + '/tv_rel_vs_bc.json', 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'parity'}, indent=1)); print(json.dumps(out['parity'], indent=1)[:1500])
