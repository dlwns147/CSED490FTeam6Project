# p2 step 2b: frame and sign of the commanded translation (act[:, :3]) against the hand motion it causes, from the stored PP traces of the 15 Camera cells (no paired comparison).
import sys, json, numpy as np; from common import *
d = sys.argv[1]; out = {}; rows = []
for c in CELLS:
    for i in (0, 1):
        z = np.load(f'{d}/c{c}_i{i}_PP.npz'); a = z['act'][:, :3]; h = z['hand']; n = min(len(a) - 1, 200)
        # hand displacement over the next 4 steps vs the sum of the 4 commands, steps 10..n
        dh = h[14:n + 4] - h[10:n]; sa = sum(a[10 + k:n + k] for k in range(4)) if False else np.array([a[t:t + 4].sum(0) for t in range(10, n)])
        m = min(len(dh), len(sa)); rows.append((dh[:m], sa[:m]))
DH = np.concatenate([r[0] for r in rows]); SA = np.concatenate([r[1] for r in rows])
M, *_ = np.linalg.lstsq(SA, DH, rcond=None)  # DH ~ SA @ M
res = dict(n=int(len(DH)), M=M.round(5).tolist(), corr_xyz=[float(np.corrcoef(SA[:, k], DH[:, k])[0, 1]) for k in range(3)], offdiag_over_diag_xy=float(np.abs(M[[0, 1], [1, 0]]).max() / np.abs(np.diag(M)[:2]).min()))
print(json.dumps(res)); json.dump(res, open(sys.argv[2], 'w'), indent=1)
