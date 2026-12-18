# Reads per-episode outcomes from evaluator logs: p2 release env (rel/p2_f_t{t}_o{off}.log, 5 episodes each from init off), p1 our stack 3.8.1 (rel/f381_t{t}.log), p1 bare 2.3.7 swap (rel/f237_t{t}.log). Writes results/probes/p2_frozen.json + prints tables.
import re, glob, json, sys, os
R = sys.argv[1] if len(sys.argv) > 1 else '/SSD/dl_imp_vla/work/E-0058/rel'
pat = re.compile(r'task=(\d+) episode=(\d+) success=(True|False)')
def rd(files, off):
    u = {}
    for f, o in zip(files, off):
        seen = {}
        for m in pat.finditer(open(f, errors='ignore').read()): seen[int(m.group(2))] = m.group(3) == 'True'   # duplicate log lines collapse
        for e, s in seen.items(): u[(int(m.group(1)) if False else None, o + e)] = s
    return u
rel, p381, p237 = {}, {}, {}
for t in range(10):
    for o in (0, 5, 10, 15):
        f = f'{R}/p2_f_t{t}_o{o}.log'
        if os.path.exists(f):
            seen = {int(m.group(2)): m.group(3) == 'True' for m in pat.finditer(open(f, errors='ignore').read())}
            for e, s in seen.items(): rel[(t, o + e)] = s
    for tag, d in (('f381', p381), ('f237', p237)):
        f = f'{R}/{tag}_t{t}.log'
        if os.path.exists(f):
            for m in pat.finditer(open(f, errors='ignore').read()): d[(t, int(m.group(2)))] = m.group(3) == 'True'
rows, T = [], [0, 0, 0]
print('task | release env (done/20, succ) | p1 ours 3.8.1 | p1 bare 2.3.7 | paired vs 3.8.1: lost/gained | vs bare 2.3.7: lost/gained')
for t in range(10):
    k = [i for i in range(20) if (t, i) in rel]; a = sum(rel[(t, i)] for i in k); b = sum(p381.get((t, i), 0) for i in range(20)); c = sum(p237.get((t, i), 0) for i in range(20))
    l1 = sum(1 for i in k if p381.get((t, i)) and not rel[(t, i)]); g1 = sum(1 for i in k if not p381.get((t, i)) and rel[(t, i)])
    l2 = sum(1 for i in k if p237.get((t, i)) and not rel[(t, i)]); g2 = sum(1 for i in k if not p237.get((t, i)) and rel[(t, i)])
    print(f'{t} | {len(k)}/20, {a} | {b}/20 | {c}/20 | -{l1}/+{g1} | -{l2}/+{g2}'); T[0] += len(k); T[1] += a; T[2] += b
print('total release env', T[1], 'of', T[0], '| p1 ours 3.8.1 total', T[2], '| line: 179 of 200')
json.dump(dict(rel={f'{t},{i}': v for (t, i), v in rel.items()}, p381={f'{t},{i}': v for (t, i), v in p381.items()}, p237={f'{t},{i}': v for (t, i), v in p237.items()}), open('/SSD/dl_imp_vla/work/E-0058/p2_frozen_units.json', 'w'))
