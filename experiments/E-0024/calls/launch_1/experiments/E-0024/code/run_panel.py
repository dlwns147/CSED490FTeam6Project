#!/usr/bin/env python3
"""E-0024 paired-panel runner.

Runs the deployed BCall Spatial head (float, NFE4, async E8/d2) on the 30 LIBERO-Plus Spatial Robot-init
cells of the g338 manifest, each under TWO initial-arm poses -- the official perturbed Robot-init pose
(--armnom 0) and the matched NOMINAL home pose (--armnom 1, same scene/objects) -- at THREE policy-noise
seeds (--noise_seed 0,1,2) that are shared across the two arms and leave the reset/start fixed.

30 cells x 2 arms x 3 noise draws = 180 single-episode rollouts (the prereg cap). Each rollout is one
rt_run_plus.sh subprocess (loads the head in-process; no server). Jobs are spread over the given GPUs.
Outputs: results/rollouts/{pert|nom}_t{task}_n{ns}.json  (--trace 1 --rtraj 1).
"""
import argparse, os, subprocess, sys, threading, time, json, queue

REPO = '/NAS/SJ/POSTECH/dl_imp/project'
RT = REPO + '/experiments/E-0024/code/rt_run_e24.sh'   # fix round 2: E-0024 copy of rt_eval_exp.py with the extra --rtraj logging
CKPT = 't2_ours_dagger3bcall.pt'
ROBOT_IDS = [270, 291, 297, 303, 312, 315, 367, 372, 397, 407, 411, 412, 415, 417, 423,
             431, 432, 461, 463, 464, 479, 481, 495, 525, 531, 539, 551, 556, 557, 562]
ARMS = {'pert': [], 'nom': ['--armnom', '1']}


def log(m): print(f'[{time.strftime("%H:%M:%S")}] {m}', flush=True)


EXPECT = dict(policy='sp', suite='libero_spatial', eps=1, seed=5000, init0=0, E=8, d=2, mode='async', nfe=4,
              ckpt=CKPT, trace=1, rtraj=1)


def out_ok(p, task=None, arm=None, ns=None, nopen=8):
    """Valid only if the saved args match the requested job (task, pose arm, noise seed, registered configuration) and
    the aligned opening trace (tr3: >= nopen executed steps with goal / contacts) and tr / tr2 are non-empty."""
    try:
        d = json.load(open(p)); r = d['rows']; a = d['args']
        if not (len(r) == 1 and 'ok' in r[0] and r[0].get('tr') and r[0].get('tr2') and r[0].get('tr3')
                and r[0].get('scene0') and r[0].get('ctrl')):
            return False
        if any(a.get(k) != v for k, v in EXPECT.items()):
            return False
        if task is not None and (a.get('task') != task or a.get('armnom') != (1 if arm == 'nom' else 0)
                                 or a.get('noise_seed') != ns):
            return False
        t3 = r[0]['tr3']; ex = [e for e in t3 if 'goal_pos' in e]
        if len(ex) < len(t3) or not (len(r[0]['tr']) == len(r[0]['tr2'])):
            return False
        n_exec = 0; prev = 0
        for e in t3:
            if e['acts'] > prev: n_exec += 1
            prev = e['acts']
        return n_exec >= nopen or len(r[0]['tr']) < 40
    except Exception:
        return False


def cmd(task, arm, ns, dev, out):
    return ['bash', RT, '--policy', 'sp', '--ckpt', CKPT, '--suite', 'libero_spatial',
            '--task', str(task), '--eps', '1', '--seed', '5000', '--init0', '0',
            '--E', '8', '--d', '2', '--mode', 'async', '--nfe', '4', '--noise_seed', str(ns),
            '--trace', '1', '--rtraj', '1', *ARMS[arm], '--dev', f'cuda:{dev}', '--out', out]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gpus', default='0,1,2,3')
    ap.add_argument('--tasks', default='')           # optional comma list override (smoke)
    ap.add_argument('--ns', default='0,1,2')
    ap.add_argument('--outdir', default=f'{REPO}/experiments/E-0024/results/rollouts')
    ap.add_argument('--logdir', default=f'{REPO}/experiments/E-0024/results/logs')
    A = ap.parse_args()
    os.chdir(REPO); os.makedirs(A.outdir, exist_ok=True); os.makedirs(A.logdir, exist_ok=True)
    gpus = [g for g in A.gpus.split(',') if g]
    tasks = [int(t) for t in A.tasks.split(',') if t] or ROBOT_IDS
    nss = [int(x) for x in A.ns.split(',') if x != '']
    jobs = [(t, arm, ns) for t in tasks for arm in ARMS for ns in nss]
    log(f'{len(jobs)} rollouts: {len(tasks)} cells x {len(ARMS)} arms x {len(nss)} noise seeds; gpus={gpus}')

    q = queue.Queue()
    for j in jobs: q.put(j)
    res = {}; lock = threading.Lock()

    def worker(dev):
        while True:
            try: t, arm, ns = q.get_nowait()
            except queue.Empty: return
            out = f'{A.outdir}/{arm}_t{t}_n{ns}.json'
            jl = f'{A.logdir}/{arm}_t{t}_n{ns}.log'
            if out_ok(out, t, arm, ns):
                with lock: res[(t, arm, ns)] = 'skip'
                q.task_done(); continue
            t0 = time.time()
            with open(jl, 'w') as fh:
                rc = subprocess.run(cmd(t, arm, ns, dev, out), cwd=REPO, stdout=fh,
                                    stderr=subprocess.STDOUT).returncode
            ok = out_ok(out, t, arm, ns)
            with lock:
                res[(t, arm, ns)] = 'ok' if ok else f'FAIL rc={rc}'
                log(f'  {arm} t{t} n{ns} cuda{dev}: {res[(t,arm,ns)]} {time.time()-t0:.0f}s')
            q.task_done()

    ths = [threading.Thread(target=worker, args=(g,)) for g in gpus]
    for th in ths: th.start()
    for th in ths: th.join()

    # one rerun pass for any missing
    miss = [j for j in jobs if not out_ok(f'{A.outdir}/{j[1]}_t{j[0]}_n{j[2]}.json', j[0], j[1], j[2])]
    if miss:
        log(f'rerun pass: {len(miss)} missing')
        for j in miss: q.put(j)
        ths = [threading.Thread(target=worker, args=(g,)) for g in gpus]
        for th in ths: th.start()
        for th in ths: th.join()

    done = sum(1 for j in jobs if out_ok(f'{A.outdir}/{j[1]}_t{j[0]}_n{j[2]}.json', j[0], j[1], j[2]))
    log(f'DONE {done}/{len(jobs)} rollouts ok')
    if done < len(jobs):
        log('MISSING: ' + ', '.join(f'{a}_t{t}_n{n}' for (t, a, n) in jobs
            if not out_ok(f'{A.outdir}/{a}_t{t}_n{n}.json', t, a, n)))
    sys.exit(0 if done == len(jobs) else 1)


if __name__ == '__main__':
    main()
