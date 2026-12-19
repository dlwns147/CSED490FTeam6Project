import numpy as np, json, sys
d = sys.argv[1]; C = [np.load(f'{d}/direct_s{s}.npz')['chunks'] for s in range(1, 6)]
out = {'shape': list(C[0].shape), 'per_start_vs_s1_max': [float(np.abs(c - C[0]).max()) for c in C], 'bit_equal_to_s1': [bool(np.array_equal(c, C[0])) for c in C],
       'per_request_spread_max': [float(max(np.abs(c[i] - C[0][i]).max() for c in C)) for i in range(C[0].shape[0])]}
out['requests_not_bit_equal'] = int(sum(v > 0 for v in out['per_request_spread_max'])); print(json.dumps(out)); json.dump(out, open(sys.argv[2], 'w'), indent=1)
