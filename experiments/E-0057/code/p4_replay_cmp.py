import numpy as np, json, glob, os, sys
W = '/SSD/dl_imp_vla/work'; R = W + '/E-0057/results/p4_replay'; res = []
for f in sorted(glob.glob(R + '/*/c*.npz')):
    h = f.split('/')[-2]; b = os.path.basename(f); s = f'{W}/E-0042/p4work/cl/{h}/{b}'
    a, o = np.load(f), np.load(s); keys = sorted(set(a.files) | set(o.files)); bad = [k for k in keys if k not in a.files or k not in o.files or a[k].shape != o[k].shape or not (a[k].tobytes() == o[k].tobytes())]
    ja, jo = json.load(open(f[:-4] + '.json')), json.load(open(s[:-4] + '.json'))
    res.append(dict(file=f'{h}/{b}', n_arrays=len(keys), arrays_differ=bad, ok=(ja['ok'], jo['ok']), t=(ja['t'], jo['t']), identical=(not bad and ja['ok'] == jo['ok'] and ja['t'] == jo['t'])))
json.dump(res, open(R + '/compare.json', 'w'), indent=1); [print(r) for r in res]
