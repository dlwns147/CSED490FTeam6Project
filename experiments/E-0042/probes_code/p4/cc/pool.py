# Runs a job list (gen_jobs.py), in its order: K workers per GPU, each takes the next job when it is free. A job whose episode jsons all exist is skipped and run_cell.py skips finished episodes, so a re-run resumes.
# GPU loss: every GPU is tested each 20 s and after every failed job (gpu_ok.sh); on a loss OUT_DIR/GPU_LOST is written, running jobs are killed, exit 4.
# A job that fails with the GPUs fine is retried once, then listed in OUT_DIR/FAILED_JOBS; exit 5 after the other jobs. Usage: pool.py JOBS GPUS K
import sys, os, subprocess, threading, time, signal, collections, json
C = os.path.dirname(os.path.abspath(__file__)); run = {}; lock = threading.Lock(); stop = threading.Event(); bad = []
Q = collections.deque(l.split() for l in open(sys.argv[1]) if l.strip()); W = [(g, k) for k in range(int(sys.argv[3])) for g in sys.argv[2].split(',')]
arg = lambda a, k: a[a.index(k) + 1]; D = arg(Q[0], '--out-dir')
outs = lambda a: [f"{D}/c{a[0]}_i{i}_{m}.json" for i in arg(a, '--inits').split(',') for m in arg(a, '--arms').split(',')]
done = lambda a: all(os.path.exists(o) and os.path.getsize(o) for o in outs(a))
alive = lambda g: subprocess.run(['bash', C + '/gpu_ok.sh', g]).returncode == 0
def killall():
    with lock:
        stop.set()
        for p in run.values():
            try: os.killpg(p.pid, signal.SIGKILL)
            except ProcessLookupError: pass
        return len(run)
def lost(g):
    if stop.is_set(): return
    n = killall(); json.dump(dict(time=int(time.time()), gpu=g, killed=n, note='GPU lost: restart the container, then run launch.sh again (finished episodes are kept)'), open(D + '/GPU_LOST', 'w')); print('GPU_LOST gpu', g, int(time.time()), flush=True)
def worker(g, k):
    while True:
        try: a = Q.popleft()
        except IndexError: return
        for n in range(2):
            if done(a): break
            with lock:
                if stop.is_set(): return
                p = subprocess.Popen(['bash', C + '/run_py.sh', 'run_cell.py'] + a + ['--dev', f'cuda:{g}'], stdout=open(f"{D}/c{a[0]}_i{arg(a, '--inits')}_{arg(a, '--arms').replace(',', '')}.log", 'a'), stderr=subprocess.STDOUT, start_new_session=True); run[(g, k)] = p
            rc = p.wait()
            with lock: run.pop((g, k), None)
            if stop.is_set(): return
            if not done(a):
                if not alive(g): lost(g); return
                print('JOB FAILED' if n else 'job failed once, retry', rc, a[0], arg(a, '--inits'), flush=True)
                if n: bad.append((a[0], arg(a, '--inits'), rc))
def watch():
    while not stop.wait(20):
        for g in sorted({g for g, _ in W}):
            if not alive(g): lost(g); return
def term(*_): killall(); print('POOL KILLED', flush=True); os._exit(143)
signal.signal(signal.SIGTERM, term); signal.signal(signal.SIGINT, term)
for m in ('FAILED_JOBS', 'GPU_LOST'):
    if os.path.exists(f'{D}/{m}'): os.remove(f'{D}/{m}')
T = [threading.Thread(target=worker, args=q) for q in W]; threading.Thread(target=watch, daemon=True).start(); [t.start() for t in T]
for t in T:
    while t.is_alive(): t.join(1)
if os.path.exists(D + '/GPU_LOST'): sys.exit(4)
if bad: open(D + '/FAILED_JOBS', 'w').write('\n'.join(map(str, bad)) + '\n'); sys.exit(5)
