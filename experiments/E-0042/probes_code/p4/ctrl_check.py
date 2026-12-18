# p4 control: the incumbent's closed-loop episodes on the 15 seen cells vs the locked run's logs (same cells, inits, arms, seed 5000): every logged array equal?
import sys, json, numpy as np, glob, os
CL, FULL = sys.argv[1], sys.argv[2]; n = same = 0; bad = []
for f in sorted(glob.glob(f'{CL}/incumbent/c*_i*_*.npz')):
    b = os.path.basename(f); g = f'{FULL}/{b}'
    if not os.path.exists(g): continue
    a, c = np.load(f, allow_pickle=True), np.load(g, allow_pickle=True); n += 1
    eq = all(np.array_equal(a[k], c[k]) for k in a.files if k in c.files and a[k].dtype != object and not k.startswith('ne_pix')); same += eq
    if not eq: bad.append(b)
print('CTRL incumbent episodes also in the locked run:', n, 'with every logged array identical:', same, 'differing:', bad[:10])
