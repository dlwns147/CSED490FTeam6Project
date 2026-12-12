#!/usr/bin/env python3
"""E-0027 teacher rollouts (pi0.5 remote, native E5, zero delay, sync) on the 30 Robot-init cells.

Arms (same args as g360 apart from --armnom / --noise_seed):
  pert: official perturbed Robot-init start. Draws 0,1,2 are all run here with --rtraj 1 (scene0 recorded); g360 is no longer used as draw 0.
  nom : same scene, arm joints set to the canonical Panda home (--armnom 1, E-0024 mechanism). Draws 0,1,2.
One pi0.5 server is started in this process on --port / cuda:--gpu (skipped with --noserve); --par client rollouts share it.
Output: OUT/{pert|nom}_t{task}_n{ns}.json. Existing valid outputs are skipped (resume).
usage: run_teacher.py --gpu 0 --port 10730 --out DIR --logdir DIR [--tasks ..] [--shard k/n] [--par 3]
"""
import argparse, json, os, queue, subprocess, threading, time

REPO = '/NAS/SJ/POSTECH/dl_imp/project'
RT = REPO + '/experiments/E-0027/code/rt_run_e27.sh'  # copy of rt_run_plus.sh -> rt_eval_e27.py (= E-0024's rt_eval_e24.py: --rtraj records scene0)
ROBOT_IDS = [270, 291, 297, 303, 312, 315, 367, 372, 397, 407, 411, 412, 415, 417, 423,
             431, 432, 461, 463, 464, 479, 481, 495, 525, 531, 539, 551, 556, 557, 562]
PLAN = [('pert', 0), ('pert', 1), ('pert', 2), ('nom', 0), ('nom', 1), ('nom', 2)]


def log(m): print(f'[{time.strftime("%H:%M:%S")}] {m}', flush=True)


def out_ok(p):
    try:
        r = json.load(open(p))['rows']
        return len(r) == 1 and 'ok' in r[0] and 'tr' in r[0]
    except Exception:
        return False


def cmd(task, arm, ns, port, out):
    c = ['bash', RT, '--policy', 'remote', '--rport', str(port), '--suite', 'libero_spatial', '--v', '0', '--E', '5',
         '--d', '0', '--mode', 'sync', '--task', str(task), '--eps', '1', '--seed', '5000', '--init0', '0',
         '--noise_seed', str(ns), '--trace', '1', '--rtraj', '1']
    if arm == 'nom': c += ['--armnom', '1']
    return c + ['--out', out]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gpu', default='0'); ap.add_argument('--port', type=int, required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--logdir', required=True)
    ap.add_argument('--tasks', default=''); ap.add_argument('--shard', default='0/1')
    ap.add_argument('--par', type=int, default=3); ap.add_argument('--noserve', action='store_true')
    A = ap.parse_args()
    os.chdir(REPO); os.makedirs(A.out, exist_ok=True); os.makedirs(A.logdir, exist_ok=True)
    tasks = [int(t) for t in A.tasks.split(',') if t] or ROBOT_IDS
    k, n = map(int, A.shard.split('/')); tasks = tasks[k::n]
    jobs = [(t, a, ns) for t in tasks for a, ns in PLAN]
    srv = None
    if not A.noserve:
        sl = f'{A.logdir}/serve_{A.port}.log'
        srv = subprocess.Popen(['bash', '-c', f'. /SSD/dl_imp_vla/renv.sh; exec env PYTHONPATH=/SSD/dl_imp_vla/baselines/pi05_site /SSD/dl_imp_vla/env/bin/python experiments/E-0027/code/serve_pi05_e27.py {A.port} cuda:{A.gpu}'],
                               stdout=open(sl, 'w'), stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        t0 = time.time()
        while 'ready' not in open(sl).read():
            if srv.poll() is not None or time.time() - t0 > 900: raise SystemExit(f'server failed, see {sl}')
            time.sleep(10)
        log(f'server ready port {A.port} cuda:{A.gpu} ({time.time()-t0:.0f}s)')
    q = queue.Queue(); [q.put(j) for j in jobs]; lock = threading.Lock(); fails = []

    def worker():
        while True:
            try: t, a, ns = q.get_nowait()
            except queue.Empty: return
            out = f'{A.out}/{a}_t{t}_n{ns}.json'
            if out_ok(out): continue
            t0 = time.time()
            with open(f'{A.logdir}/{a}_t{t}_n{ns}.log', 'w') as fh:
                rc = subprocess.run(cmd(t, a, ns, A.port, out), stdout=fh, stderr=subprocess.STDOUT).returncode
            ok = out_ok(out)
            with lock:
                if not ok: fails.append((t, a, ns))
                log(f'  {a} t{t} n{ns}: {"ok" if ok else "FAIL rc=%s" % rc} {time.time()-t0:.0f}s')

    ths = [threading.Thread(target=worker) for _ in range(A.par)]
    [x.start() for x in ths]; [x.join() for x in ths]
    if srv: srv.terminate(); srv.wait(timeout=60)
    log(f'done {len(jobs)} jobs, {len(fails)} failed {fails}')
    raise SystemExit(1 if fails else 0)


if __name__ == '__main__':
    main()
