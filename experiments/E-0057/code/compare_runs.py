# E-0057 p2: repeatability (rep_run vs dev_run, byte-for-byte arrays, outcome and steps) and frame reruns vs dev_run. argv: RESULTS_DIR
import json, glob, os, sys, numpy as np
R = sys.argv[1]; out = {}
def cmp(A, B):
    r = []
    for f in sorted(glob.glob(A + '/*/*.json')):
        if f.endswith('_frames.json'): continue
        g = f.replace(A, B); ja, jb = json.load(open(f)), json.load(open(g)); za, zb = np.load(f[:-5] + '.npz'), np.load(g[:-5] + '.npz'); bad = [k for k in sorted(set(za.files) | set(zb.files)) if k not in za.files or k not in zb.files or za[k].tobytes() != zb[k].tobytes()]
        r.append(dict(file=f.split(A + '/')[1], ok=(ja['ok'], jb['ok']), steps=(ja['steps'], jb['steps']), arrays=len(za.files), arrays_differ=bad, identical=(not bad and ja['ok'] == jb['ok'] and ja['steps'] == jb['steps'])))
    return r
for n in ('rep_run', 'frames_run'): out[n] = cmp(f'{R}/{n}', f'{R}/dev_run')
out['summary'] = {n: dict(episodes=len(v), identical=sum(x['identical'] for x in v)) for n, v in out.items() if n != 'summary'}; json.dump(out, open(R + '/repeat_compare.json', 'w'), indent=1); print(out['summary']); [print(x) for n in ('rep_run', 'frames_run') for x in out[n] if not x['identical']]
