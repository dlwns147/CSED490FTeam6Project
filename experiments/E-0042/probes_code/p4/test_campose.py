# known-answer: the generator at each of the 15 Camera cells' parameters vs the cell's measured moved pose (probes p2_cams_known.json), nominal pose of the same cell as input
import json, re, sys, itertools, numpy as np
from campose import apply, rel
c = json.load(open(sys.argv[1]))['cams']; best = None
for sg in itertools.product([1, -1], repeat=4):
    errs = []
    for k, v in c.items():
        a, b, cc, d, e = [float(x) for x in re.search(r'view_(\d+)_(\d+)_(\d+)_(\d+)_(\d+)', v['task']).groups()]
        p, M = apply(v['nominal']['pos'], v['nominal']['mat'], a, b, cc, d, e, sg); ang, dist = rel(p, M, v['moved']['pos'], v['moved']['mat']); errs.append((ang, dist * 100))
    errs = np.array(errs); print('signs', sg, 'max rot err deg %.2f  max pos err cm %.2f' % (errs[:, 0].max(), errs[:, 1].max()))
    if best is None or errs[:, 0].max() + errs[:, 1].max() < best[0]: best = (errs[:, 0].max() + errs[:, 1].max(), sg, errs)
print('BEST', best[1]); [print(k, 'rot err %.2f deg, pos err %.2f cm' % tuple(e)) for k, e in zip(c, best[2])]
