# E-0058 Part D: per-episode read of the after-success runs. Usage: d_read.py D_DIR OUT.json
import sys, os, json, glob, numpy as np
D, out = sys.argv[1:3]; res = []
for f in sorted(glob.glob(f'{D}/PI0_*_t*_i*.json')):
    d = json.load(open(f)); r = d['rows'][0]; a = r.get('after'); name = os.path.basename(f)[:-5]
    e = dict(unit=name, ok=bool(r['ok']), t_total=r['t'], t_succ=None if not a else a['t_succ'])
    if a and a['t_succ'] is not None:
        L = [x for x in a['log'] if x[0] <= 100]; A = np.array(L, float)  # [xn, on, hand, table, hand-bowl xy, hand-bowl z, bowl-plate xy, opening, cmd]
        e.update(n_after=len(L), on_plate_end=int(A[-1, 1]), on_plate_share=float(A[:, 1].mean()), table_steps=int(A[:, 3].sum()), hand_contact_steps=int(A[:, 2].sum()),
                 hand_xy_min=float(A[:, 4].min()), hand_xy_at_start=float(A[0, 4]), hand_xy_end=float(A[-1, 4]), hand_z_min=float(A[:, 5].min()), bowl_plate_xy_end=float(A[-1, 6]), bowl_plate_xy_max=float(A[:, 6].max()),
                 gripper_open_end=float(A[-1, 7]), cmd_closed_steps=int((A[:, 8] > 0).sum()), cmd_changes=int((np.diff((A[:, 8] > 0).astype(int)) != 0).sum()),
                 returns=bool(A[:, 4].max() - A[:, 4].min() > 0.05 and (A[:, 4][np.argmax(A[:, 4]):].min() < A[:, 4].max() - 0.05)), hand_xy_trace=[round(float(x), 3) for x in A[::10, 4]])
    res.append(e)
json.dump(res, open(out, 'w'), indent=1)
for e in res: print({k: v for k, v in e.items() if k != 'hand_xy_trace'})
