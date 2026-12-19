# E-0058 p9 part 1 (and part 4's script column): scripted placements (p8_script.py unchanged), one fresh process per trial, drawn angle of each start only.
# Usage: p9_sdrive.py W PATHSFILE OUTDIR PHASE GPUS K   PHASE: h0 (hover 0: the script's own release time) | late (release at T_leave + 1 s, from h0's release time) | reach<X> (nomiss, release when the plate is X cm out: wait*0.05 + X/10 s after the lift)
import sys, os, json, subprocess, threading, collections
W, PF, OUT, PH, G, K = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5].split(','), int(sys.argv[6]); P = json.load(open(f'{W}/{PF}')); B = W + '/src'; os.makedirs(OUT, exist_ok=True); J = []
h0dir = OUT if PH in ('h0',) or PH.startswith('static') else OUT.rsplit('/', 1)[0] + '/' + OUT.rsplit('/', 1)[1].split('__')[0] + '__h0'
for q in P:
    h, nm = 0, 0
    if PH != 'h0' and not PH.startswith('static'):
        f = f"{h0dir}/t{q['task']}_i{q['init']}.json"
        if not os.path.exists(f): print('missing', f); continue
        r = json.load(open(f))['rows'][0]
        if r['t_lift_sub'] is None: continue
        rel_s = (r['ev']['rel'] - r['t_lift_sub'] / 25) * 0.05
        tgt = q['t_leave'] + 1.0 if PH == 'late' else q['wait'] * 0.05 + float(PH[5:]) / 10.0; nm = 1 if PH.startswith('reach') else 0
        h = int(round((tgt - rel_s) / 0.05))
        if h <= 0: continue
    o = f"{OUT}/t{q['task']}_i{q['init']}.json"
    if not os.path.exists(o): J.append((q['task'], q['init'], q['ai'], h, nm, o))
Q = collections.deque(J); lock = threading.Lock()
def worker(g):
    while True:
        with lock:
            if not Q: return
            t, i, ai, h, nm, o = Q.popleft()
        subprocess.run(['bash', f'{B}/experiments/E-0058/code/p8_py.sh', ('p9_reach.py' if PH.startswith('static') else 'p8_script.py'), o, f'{W}/{PF}', str(t), str(i), '--hover', str(h), '--ai', str(ai), '--nomiss', str(nm)] + (['--static', str(float(PH[6:]) / 100)] if PH.startswith('static') else []), env=dict(os.environ, B=B, E38_GL=g), stdout=open(o[:-5] + '.log', 'w'), stderr=subprocess.STDOUT)
print(len(J), 'trials', flush=True)
T = [threading.Thread(target=worker, args=(g,)) for g in G for _ in range(K)]; [t.start() for t in T]; [t.join() for t in T]; print('done', flush=True)
