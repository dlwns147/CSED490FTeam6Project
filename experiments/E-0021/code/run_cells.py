#!/usr/bin/env python3
"""E-0021 rollout orchestrator.

Drives a frozen baseline VLA (pi0.5 teacher or BC-adapted TurboVLA) through the LIBERO-Object
crossed-instruction (P-XINST) cells, matching E-0010's frozen-BCall execution settings exactly
(--policy ... --suite libero_object --v 0 --E 8 --d 2 --mode async --nfe 4 --seed 9500 --init0 60),
except the policy is served remotely (baselines/serve_*.py) and reached with --policy remote --rport.

Starts one server per (gpu x srv_per_gpu) slot, waits for each to print "ready", then runs the eval
cells with one worker per server (each serve_*.py handles a single connection at a time). Reruns any
missing/empty output once, then kills every server it started.

Outputs: <outdir>/<model>_<cell>_t<task>.json  (consumed by score.py; glob <model>_s*_t*.json)
"""
import argparse, os, subprocess, sys, threading, time, json, signal, queue

REPO = '/NAS/SJ/POSTECH/dl_imp/project'
PY = '/SSD/dl_imp_vla/env/bin/python'
RT_RUN = '/SSD/dl_imp_vla/rt_run_exp.sh'   # base env (libero_object, as E-0010/g363 used)
TURBO_CKPT = '/SSD/dl_imp_vla/turbo_ft/turbo_bcall.pth'
CELL_XINST = {'s0A': '0,A', 's0B': '0,B', 's1A': '1,A', 's1B': '1,B'}

MODELS = {
    'pi05': dict(
        base_port=10300,
        serve=lambda port, dev: ['bash', '-c',
            f'. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; '
            f'PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site '
            f'exec {PY} baselines/serve_pi05.py {port} cuda:{dev}']),
    'turbo': dict(
        base_port=10590,
        serve=lambda port, dev: ['bash', '-c',
            f'. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; '
            f'exec {PY} baselines/serve_turbovla2.py {port} cuda:{dev} 0 {TURBO_CKPT}']),
}


def log(m): print(f'[{time.strftime("%H:%M:%S")}] {m}', flush=True)


def wait_ready(logf, port, timeout, proc=None):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            if os.path.exists(logf) and 'ready %d' % port in open(logf, errors='replace').read():
                return True
        except Exception:
            pass
        if proc is not None and proc.poll() is not None:
            return False  # server died before printing ready -> fail fast
        time.sleep(3)
    return False


def eval_cmd(model, port, dev, task, cell, eps, out):
    return [RT_RUN, '--policy', 'remote', '--rport', str(port), '--suite', 'libero_object',
            '--v', '0', '--E', '8', '--d', '2', '--mode', 'async', '--nfe', '4',
            '--task', str(task), '--eps', str(eps), '--seed', '9500', '--init0', '60',
            '--xinst', CELL_XINST[cell], '--trace', '1', '--dev', f'cuda:{dev}', '--out', out]


def out_ok(path):
    try:
        d = json.load(open(path))
        return isinstance(d.get('rows'), list) and len(d['rows']) > 0 and all('xinst' in r for r in d['rows'])
    except Exception:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', required=True, choices=list(MODELS))
    ap.add_argument('--tasks', default='0,1,2,3,4,5,6,7,8,9')
    ap.add_argument('--cells', default='s0A,s0B,s1A')
    ap.add_argument('--eps', type=int, default=5)
    ap.add_argument('--gpus', default='0,2,3')
    ap.add_argument('--srv_per_gpu', type=int, default=2)
    ap.add_argument('--outdir', default=f'{REPO}/experiments/E-0021/results/rollouts')
    ap.add_argument('--logdir', default=f'{REPO}/experiments/E-0021/results/logs')
    ap.add_argument('--tag', default='full')
    ap.add_argument('--ready_timeout', type=int, default=900)
    A = ap.parse_args()

    os.chdir(REPO)
    os.makedirs(A.outdir, exist_ok=True); os.makedirs(A.logdir, exist_ok=True)
    gpus = [g.strip() for g in A.gpus.split(',') if g.strip() != '']
    tasks = [int(t) for t in A.tasks.split(',')]
    cells = [c.strip() for c in A.cells.split(',')]
    spec = MODELS[A.model]

    # one server slot per (gpu, replica); slot i -> port base+i, device gpus[i % ngpu]
    nslot = len(gpus) * A.srv_per_gpu
    slots = []  # (port, dev, logf, proc)
    procs = []
    for i in range(nslot):
        port = spec['base_port'] + i
        dev = gpus[i % len(gpus)]
        logf = f'{A.logdir}/srv_{A.model}_{A.tag}_{port}.log'
        slots.append([port, dev, logf, None])

    def kill_all():
        for s in slots:
            p = s[3]
            if p and p.poll() is None:
                try: os.killpg(os.getpgid(p.pid), signal.SIGTERM)
                except Exception:
                    try: p.terminate()
                    except Exception: pass
        time.sleep(2)
        for s in slots:
            p = s[3]
            if p and p.poll() is None:
                try: os.killpg(os.getpgid(p.pid), signal.SIGKILL)
                except Exception: pass

    try:
        log(f'starting {nslot} {A.model} server(s) on gpus {gpus} (x{A.srv_per_gpu})')
        for s in slots:
            port, dev, logf, _ = s
            fh = open(logf, 'w')
            p = subprocess.Popen(spec['serve'](port, dev), cwd=REPO, stdout=fh, stderr=subprocess.STDOUT,
                                 stdin=subprocess.DEVNULL, start_new_session=True)
            s[3] = p
            log(f'  launched serve {A.model} port {port} dev cuda:{dev} pid {p.pid}')
            time.sleep(1)
        # wait for readiness
        ready = []
        for s in slots:
            port, dev, logf, p = s
            if wait_ready(logf, port, A.ready_timeout, p):
                log(f'  ready: port {port}')
                ready.append(s)
            else:
                log(f'  NOT READY: port {port}; tail of log:')
                try: log('    ' + '\n    '.join(open(logf, errors="replace").read().splitlines()[-15:]))
                except Exception: pass
        if not ready:
            log('FATAL: no server became ready'); kill_all(); sys.exit(2)
        log(f'{len(ready)}/{nslot} servers ready')

        # build job list
        jobs = [(cell, task) for cell in cells for task in tasks]
        log(f'{len(jobs)} cells to run (cells={cells} tasks={tasks} eps={A.eps})')

        q = queue.Queue()
        for j in jobs: q.put(j)
        results = {}
        lock = threading.Lock()

        def worker(slot):
            port, dev, logf, p = slot
            while True:
                try: cell, task = q.get_nowait()
                except queue.Empty: return
                out = f'{A.outdir}/{A.model}_{cell}_t{task}.json'
                jl = f'{A.logdir}/{A.model}_{cell}_t{task}.log'
                if out_ok(out):
                    with lock: results[(cell, task)] = ('skip', 0.0)
                    q.task_done(); continue
                cmd = eval_cmd(A.model, port, dev, task, cell, A.eps, out)
                t0 = time.time()
                with open(jl, 'w') as fh:
                    rc = subprocess.run(cmd, cwd=REPO, stdout=fh, stderr=subprocess.STDOUT).returncode
                dt = time.time() - t0
                ok = out_ok(out)
                with lock:
                    results[(cell, task)] = ('ok' if ok else f'FAIL rc={rc}', dt)
                    log(f'  {A.model} {cell} t{task} port{port} cuda{dev}: {"ok" if ok else "FAIL rc=%d" % rc} {dt:.0f}s')
                q.task_done()

        threads = [threading.Thread(target=worker, args=(s,)) for s in ready]
        for t in threads: t.start()
        for t in threads: t.join()

        # one rerun pass for missing/empty
        missing = [(c, t) for (c, t) in jobs if not out_ok(f'{A.outdir}/{A.model}_{c}_t{t}.json')]
        if missing:
            log(f'rerun pass: {len(missing)} missing')
            for j in missing: q.put(j)
            threads = [threading.Thread(target=worker, args=(s,)) for s in ready]
            for t in threads: t.start()
            for t in threads: t.join()

        done = sum(1 for (c, t) in jobs if out_ok(f'{A.outdir}/{A.model}_{c}_t{t}.json'))
        times = [dt for (st, dt) in results.values() if st == 'ok' and dt > 0]
        log(f'DONE {A.model}: {done}/{len(jobs)} cells ok; per-cell(eps={A.eps}) median {sorted(times)[len(times)//2]:.0f}s' if times else f'DONE {A.model}: {done}/{len(jobs)} cells ok')
        if done < len(jobs):
            log('WARNING: some cells missing: ' + ', '.join(f'{c}_t{t}' for (c, t) in jobs if not out_ok(f'{A.outdir}/{A.model}_{c}_t{t}.json')))
    finally:
        log('killing servers'); kill_all()
    sys.exit(0 if done == len(jobs) else 1)


if __name__ == '__main__':
    main()
