# E-0057 p2: per-episode rows from a run dir (both heads), with hold-event extraction from the logged per-object hold flag. argv: RUNDIR MANIFEST OUT.jsonl
import json, sys, os, glob, hashlib, numpy as np
R, MAN, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; UN = json.load(open(MAN))['units'] if MAN != 'x' else []; H5 = lambda s: hashlib.sha256(s.encode()).hexdigest()[:12]
def hold_events(held, fing):
    """held: (T, n_obj) bool per step from reset; fing: (T, 2). A grasp = off->on transition of the object's hold flag after reset (t >= 1), release = on->off; held at reset (t = 0) is logged apart."""
    held = np.asarray(held, bool); T, n = held.shape if held.ndim == 2 else (len(held), 1); held = held.reshape(T, n); ap = (np.asarray(fing)[:, 0] - np.asarray(fing)[:, 1]) * 100  # cm
    ev = []
    for k in range(n):
        h = held[:, k]; at0 = bool(h[0]); on = np.where(~h[:-1] & h[1:])[0] + 1; off = np.where(h[:-1] & ~h[1:])[0] + 1
        ev.append(dict(obj=k, held_at_reset=at0, grasps=[int(i) for i in on], releases=[int(i) for i in off], aperture_cm_at_grasp=[round(float(ap[i]), 2) for i in on], steps_held=int(h.sum())))
    return ev
if __name__ == '__main__' and len(sys.argv) > 4 and sys.argv[4] == 'holdcheck':  # the logged soup and moka examples of p5 (p4 replays: 744 plain PP, held from 193 at 5.6 cm; 1010 incumbent CC soup, held 80-120 at 6.4 cm)
    out = {}
    for f in sorted(glob.glob(R + '/*/c*.npz')):
        z = np.load(f); ev = hold_events(z['held'], z['fing']); out[f.split('/')[-2] + '/' + os.path.basename(f)] = dict(events=ev, ok=bool(json.load(open(f[:-4] + '.json'))['ok']))
    json.dump(out, open(OUT, 'w'), indent=1); [print(k, [(e['grasps'], e['releases'], e['aperture_cm_at_grasp'], e['held_at_reset']) for e in v['events']]) for k, v in out.items()]; sys.exit(0)
rows = []; miss = []
for u in UN:
    for h in ('incumbent', 'plain'):
        f = f'{R}/{h}/{H5(u["unit"])}'
        if not os.path.exists(f + '.json'): miss.append((u['unit'], h)); continue
        j = json.load(open(f + '.json')); z = np.load(f + '.npz'); ev = hold_events(z['held'], z['fing']); anyhold = any(e['grasps'] or e['held_at_reset'] for e in ev); pred_any = bool(np.asarray(z['pred']).any()); ap = [a for e in ev for a in e['aperture_cm_at_grasp']]
        act = z['act']; cl = float((act[:, 6] > 0).mean()) if len(act) else None
        typ = 'success' if j['ok'] else ('loss_after_delivery_evidence' if pred_any else 'hold_without_delivery' if anyhold else 'no_hold')
        rows.append(dict(unit=u['unit'], head=h, setting=u['setting'], family=u['family'], task=u['task'], name=u['name'], subtype=u['subtype'], init=u['init'], ep_seed=u['ep_seed'], prior_exposed=u['prior_exposed'], ok=int(j['ok']), steps=j['steps'], acts=j['acts'], hold_ticks=j['hold_ticks'], code=j['code'], n_dec=j['n_dec'], instruction=j['instruction'], n_tokens=j['n_tokens'], token_ids=j['token_ids'], plan_len=j['plan_len'],
                         dispatch_minus_obs=sorted({d - o for d, o in zip(j['dispatch'], j['obs_ticks'])}), flow_norm_mean=float(np.mean(z['flow_norms'])) if len(z['flow_norms']) else None, first_chunk_grip=float(z['first_chunk'][0, 6]) if len(z['first_chunk']) else None, frac_close_cmd=cl,
                         n_grasps=sum(len(e['grasps']) for e in ev), n_releases=sum(len(e['releases']) for e in ev), held_at_reset=any(e['held_at_reset'] for e in ev), first_grasp_t=min([g for e in ev for g in e['grasps']], default=None), aperture_cm_at_grasp=ap, steps_held=sum(e['steps_held'] for e in ev), failure_type=typ,
                         obj_pred_any=pred_any, s=j['s'], s_reset=j['s_reset'], ran_on=j['ran_on'], files=f'{h}/{H5(u["unit"])}.npz'))
with open(OUT, 'w') as fo: [fo.write(json.dumps(r) + '\n') for r in rows]
print(len(rows), 'rows; missing', len(miss), miss[:3])
