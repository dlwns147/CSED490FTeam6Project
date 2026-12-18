# p4: names of the LIBERO-Plus Camera-family cells of the libero_10 benchmark (600 < id < 1100): base task and (a, b, c, d, e); json to argv[1]
import re, json, sys
from libero.libero import benchmark
B = benchmark.get_benchmark_dict()['libero_10'](); out = []
for i in range(601, 1100):
    n = B.tasks[i].name; m = re.search(r'view_(\d+)_(\d+)_(\d+)_(\d+)_(\d+)', n)
    out.append(dict(id=i, name=n, base=re.split(r'_view_', n)[0], view=[int(x) for x in m.groups()] if m else None, init=int(re.search(r'initstate_(\d+)', n).group(1)) if 'initstate' in n else None))
json.dump(out, open(sys.argv[1], 'w')); print(len(out), sum(o['view'] is None for o in out))
