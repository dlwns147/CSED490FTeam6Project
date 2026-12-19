# E-0058 p8 part 1: run the scripted placement trials, one fresh process per trial (state of an earlier trial in the same process leaked into the next one: explosions in trials 2+), K workers per GPU.
# Usage: p8_sdrive.py W(work dir with paths.json) PHASE(nat|late|toolate) GPUS K   ; nat: hover 0, angles first / middle / last of the free list; late / toolate: hover from nat results so that the release is at T_leave - 0.5 s / T_leave + 1.0 s
import sys, os, json, subprocess, threading, collections, glob
W, PH, G, K = sys.argv[1], sys.argv[2], sys.argv[3].split(','), int(sys.argv[4]); P = json.load(open(W + '/paths.json')); B = W + '/src'; out = f'{W}/sc_{PH}'; os.makedirs(out, exist_ok=True); J = []
for q in P:
    n = len(q['angles']); ais = list(range(n)) if PH == 'all' else sorted(set([0, n // 2, n - 1]))
    for ai in ais:
        h = 0
        if PH not in ('nat', 'all'):
            f = f"{W}/sc_nat/t{q['task']}_i{q['init']}_a{ai}_h0.json"
            if not os.path.exists(f): continue
            r = json.load(open(f))['rows'][0]; ls = r['t_lift_sub'] / 25 if r['t_lift_sub'] is not None else None
            if ls is None: continue
            rel_s = (r['ev']['rel'] - ls) * 0.05; tgt = q['t_leave'] - 0.5 if PH == 'late' else q['t_leave'] + 1.0; h = int(round((tgt - rel_s) / 0.05))
            if h <= 0: continue
        o = f"{out}/t{q['task']}_i{q['init']}_a{ai}_h{h}.json"
        if not os.path.exists(o): J.append((q['task'], q['init'], ai, h, o))
Q = collections.deque(J); lock = threading.Lock()
def worker(g):
    while True:
        with lock:
            if not Q: return
            t, i, ai, h, o = Q.popleft()
        subprocess.run(['bash', f'{B}/experiments/E-0058/code/p8_py.sh', 'p8_script.py', o, W + '/paths.json', str(t), str(i), '--hover', str(h), '--ai', str(ai)], env=dict(os.environ, B=B, E38_GL=g), stdout=open(o[:-5] + '.log', 'w'), stderr=subprocess.STDOUT)
print(len(J), 'trials', flush=True)
T = [threading.Thread(target=worker, args=(g,)) for g in G for _ in range(K)]; [t.start() for t in T]; [t.join() for t in T]; print('done', flush=True)
