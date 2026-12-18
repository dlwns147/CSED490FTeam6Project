# STAGE B (board run), UNTESTED: see run_stage.sh. Chunks must equal those of ../gen_jobs.py (the plate path depends on the chunk).
# Runs a job list ("W g k args"): one sequential worker per (g,k). Skips lines whose --out exists (outputs are written atomically), so a re-run resumes.
# GPU loss: a watchdog tests every GPU each 20 s and after every failed job (gpu_ok.sh). On a loss it writes OUT_DIR/GPU_LOST (time, GPU, jobs
# killed), kills the running jobs, starts no more, and exits 4; the killed episodes leave no json, so they are re-run, never scored as failures.
# A job that fails while the GPUs are fine is listed in OUT_DIR/FAILED_JOBS and the pool exits 5 after the other jobs. Usage: pool.py JOBS
import sys, os, subprocess, threading, time, signal, collections, json
C = os.path.dirname(os.path.abspath(__file__)); Q = collections.defaultdict(list); run = {}; lock = threading.Lock(); stop = threading.Event(); bad = []
for l in open(sys.argv[1]):
    w = l.split()
    if w: Q[(w[1], w[2])].append(w[3:])
outs = [a[a.index('--out') + 1] for J in Q.values() for a in J]; D = os.path.dirname(outs[0])
def alive(g): return subprocess.run(['bash', C + '/gpu_ok.sh', g]).returncode == 0
def killall():
    with lock:
        stop.set()
        for p, _ in run.values():
            try: os.killpg(p.pid, signal.SIGKILL)
            except ProcessLookupError: pass
        return [o for _, o in run.values()]
def lost(g):
    with lock:
        if stop.is_set(): return
        stop.set()
    k = killall(); json.dump(dict(time=int(time.time()), gpu=g, killed=k, note='GPU lost: run stopped; restart the container, then re-run launch.sh (finished jsons are kept)'), open(D + '/GPU_LOST', 'w'))
    print('GPU_LOST gpu', g, int(time.time()), 'killed', len(k), 'jobs', flush=True)
def worker(g, k):
    for a in Q[(g, k)]:
        o = a[a.index('--out') + 1]
        if os.path.exists(o) and os.path.getsize(o): continue
        with lock:
            if stop.is_set(): return
            p = subprocess.Popen(['bash', C + '/run_job.sh'] + a, stdout=open(o[:-5] + '.log', 'w'), stderr=subprocess.STDOUT, env=dict(os.environ, E38_GL=g), start_new_session=True); run[(g, k)] = (p, o)
        rc = p.wait()
        with lock: run.pop((g, k), None)
        if stop.is_set(): return
        if rc or not os.path.exists(o):
            if not alive(g): lost(g); return
            bad.append((o, rc)); print('JOB FAILED', rc, o, flush=True)
def watch():
    while not stop.wait(20):
        for g in sorted({g for g, _ in Q}):
            if not alive(g): lost(g); return
def term(*_): killall(); print('POOL KILLED', flush=True); os._exit(143)
signal.signal(signal.SIGTERM, term); signal.signal(signal.SIGINT, term)
if os.path.exists(D + '/FAILED_' + os.path.basename(sys.argv[1])): os.remove(D + '/FAILED_' + os.path.basename(sys.argv[1]))
T = [threading.Thread(target=worker, args=q) for q in Q]; threading.Thread(target=watch, daemon=True).start()
[t.start() for t in T]
for t in T:
    while t.is_alive(): t.join(1)
if os.path.exists(D + '/GPU_LOST'): sys.exit(4)
if bad: open(D + '/FAILED_' + os.path.basename(sys.argv[1]), 'w').write('\n'.join(f'{rc} {o}' for o, rc in bad) + '\n'); sys.exit(5)
