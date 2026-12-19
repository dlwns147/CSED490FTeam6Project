# E-0058 p9: the 24 development starts, shared waits, paths. Usage: p9_paths.py CLEARDIR OUTDIR UNITS_JSON
# Starts: tasks 2 6 8 9; the first six units of E-0043 units.json 'mov' that p8 did not use (p8 used 10-15). Half of each task at each wait: positions 0,2,4 of the list -> wait 2 s (40 env steps), positions 1,3,5 -> wait 8 s (160 steps).
# Path rule as p8: speed 10 cm/s, E = 20 cm (out of reach beyond E + 3 cm = miss), F = 40 cm (the one reversal), directions = free 15-degree directions in -45..15 whose clearance >= F + 5 cm; the drawn one is
# angles[RandomState(seed*1000+0+5151).randint(n)] with seed = 43000+100*task+init (one start per job, episode index 0) -> same in every arm. Leave time = wait + E/v (lift flag to the plate passing E).
import sys, json, glob, numpy as np
D, O, UJ = sys.argv[1], sys.argv[2], sys.argv[3]; E, F, V = 0.20, 0.40, 0.10; AMIN, AMAX = -45, 15; U = json.load(open(UJ))['units']
CL = {}
for f in sorted(glob.glob(D + '/clear_t*.json')):
    for r in json.load(open(f)): CL[(r['task'], r['init'])] = r
starts = []
for t in (2, 6, 8, 9):
    L = [i for i in U[str(t)]['mov'] if not 10 <= i <= 15][:6]
    for pos, i in enumerate(L): starts.append((t, i, 40 if pos % 2 == 0 else 160))
def build(wait_of):
    out = []
    for t, i, w in starts:
        r = CL[(t, i)]; ang = sorted(int(a) for a, c in r['clear'].items() if c >= F + 0.05 and AMIN <= int(a) <= AMAX); seed = 43000 + 100 * t + i
        ai = int(np.random.RandomState(seed * 1000 + 0 + 5151).randint(len(ang))); wt = wait_of(w)
        out.append(dict(task=t, init=i, angles=ang, ai=ai, angle=ang[ai], E=E, F=F, v=V, wait=wt, t_leave=round(wt * 0.05 + E / V, 3), clear=r['clear'], stop=r['stop'], plate0=r['plate0'], eef0=r.get('eef0')))
    return out
json.dump(build(lambda w: w), open(O + '/paths_main.json', 'w'), indent=1)
for T in (3, 4.5, 6, 9, 12, 18): json.dump(build(lambda w: int(round((T - E / V) / 0.05))), open(O + f'/paths_L{T}.json', 'w'), indent=1)
for w in (40, 160): json.dump(build(lambda _: w), open(O + f'/paths_w{w}.json', 'w'), indent=1)
with open(O + '/starts.txt', 'w') as f:
    for p, (t, i, w) in zip(build(lambda w: w), starts): print(f"task {t} init {i} wait {w * 0.05:.1f} s (T_leave {p['t_leave']} s) angles {p['angles']} drawn {p['angle']} (index {p['ai']})  clearance(drawn) {p['clear'][str(p['angle'])]} m", file=f)
print(open(O + '/starts.txt').read())
