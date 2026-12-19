# E-0058 p9 (copy of E-0043 pool.py): runs a job list ("J <args>") with K workers per GPU on one shared queue, in list order (longest first). Usage: pool.py JOBS GPUS(1,2,3) K
# Placeholders filled per worker: GPU, PORT_rel, PORT_bc, PORT_pi0 (the servers of servers.sh on the same GPU). Jobs whose --out exists are skipped (outputs are written atomically), so a re-run resumes.
# GPU loss: every GPU is tested each 20 s and after every failed job (gpu_ok.sh); on a loss OUT_DIR/GPU_LOST is written, running jobs are killed, exit 4: their episodes leave no json and are re-run, never scored as failures.
# A job that fails while the GPUs are fine is retried once at the end, then listed in OUT_DIR/FAILED_JOBS, exit 5.
import sys, os, subprocess, threading, time, signal, collections, json
C = os.path.dirname(os.path.abspath(__file__)); G = sys.argv[2].split(','); K = int(sys.argv[3]); oof = lambda a: a[a.index('--out') + 1]
Q = collections.deque(a for a in (l.split()[1:] for l in open(sys.argv[1]) if l.strip()) if not (os.path.exists(oof(a)) and os.path.getsize(oof(a)))); run = {}; lock = threading.Lock(); stop = threading.Event(); tries = collections.Counter(); bad = []
D = os.path.dirname(oof(next(l.split()[1:] for l in open(sys.argv[1]) if l.strip()))); N = len(Q); done = [0]; T0 = time.time()
port = lambda g, k: str((10950 if k == 'openpi' else dict(rel=10600, bc=10601, pi0=10602)[k] + 10 * int(g))); fill = lambda a, g: [port(g, x[5:]) if x.startswith('PORT_') else x.replace('cuda:GPU', 'cuda:' + g) for x in a]
alive = lambda g: subprocess.run(['bash', C + '/gpu_ok.sh', g]).returncode == 0
def killall():
    with lock:
        stop.set()
        for p, _ in run.values():
            try: os.killpg(p.pid, signal.SIGKILL)
            except ProcessLookupError: pass
        return [o for _, o in run.values()]
def lost(g):
    if stop.is_set(): return
    k = killall(); json.dump(dict(time=int(time.time()), gpu=g, killed=k), open(D + '/GPU_LOST', 'w')); print('GPU_LOST gpu', g, int(time.time()), 'killed', len(k), 'jobs', flush=True)
def worker(g, k):
    time.sleep(0.5 * k)
    while True:
        with lock:
            if stop.is_set() or not Q: return
            a = Q.popleft(); o = oof(a); p = subprocess.Popen(['bash', C + '/p9_run_job.sh'] + fill(a, g), stdout=open(o[:-5] + '.log', 'w'), stderr=subprocess.STDOUT, env=dict(os.environ, E38_GL=g), start_new_session=True); run[(g, k)] = (p, o); t = time.time()
        rc = p.wait()
        with lock: run.pop((g, k), None)
        if stop.is_set(): return
        if rc or not os.path.exists(o):
            if not alive(g): lost(g); return
            tries[o] += 1; print('JOB FAILED', rc, o, 'try', tries[o], flush=True)
            with lock: Q.append(a) if tries[o] < 2 else bad.append((o, rc))
        else: done[0] += 1; print('done', done[0], 'of', N, os.path.basename(o), round(time.time() - t), 's gpu', g, 'at', round(time.time() - T0), flush=True)
def watch():
    while not stop.wait(20):
        for g in G:
            if not alive(g): lost(g); return
def term(*_): killall(); print('POOL KILLED', flush=True); os._exit(143)
signal.signal(signal.SIGTERM, term); signal.signal(signal.SIGINT, term)
W = [threading.Thread(target=worker, args=(g, k)) for k in range(K) for g in G]; threading.Thread(target=watch, daemon=True).start(); [t.start() for t in W]
for t in W:
    while t.is_alive(): t.join(1)
print('wall', round(time.time() - T0), 's', done[0], 'jobs', flush=True)
if os.path.exists(D + '/GPU_LOST'): sys.exit(4)
open(D + '/FAILED_JOBS', 'w').write(''.join(f'{rc} {o}\n' for o, rc in bad)); sys.exit(5 if bad else 0)
