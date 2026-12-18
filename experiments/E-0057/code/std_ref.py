# E-0057: the standard LIBERO-10 suite (env: /SSD/dl_imp_vla/env): task order, language, bddl and init-state content hashes -> argv[1] json
import sys, json, hashlib, numpy as np
from libero.libero import benchmark, get_libero_path
B = benchmark.get_benchmark_dict()['libero_10'](); out = []
for i, t in enumerate(B.tasks):
    S = B.get_task_init_states(i); b = open(f"{get_libero_path('bddl_files')}/{t.problem_folder}/{t.bddl_file}", 'rb').read()
    out.append(dict(task=i, name=t.name, lang=t.language, bddl_sha=hashlib.sha256(b).hexdigest(), n_init=len(S), init_sha=[hashlib.sha256(np.ascontiguousarray(np.asarray(S[k], np.float64)).tobytes()).hexdigest() for k in range(len(S))], root=get_libero_path('bddl_files')))
json.dump(out, open(sys.argv[1], 'w')); print([(o['task'], o['name'][:50], o['n_init']) for o in out], out[0]['root'])
