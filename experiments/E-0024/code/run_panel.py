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


T3_REQ = {'t': 0, 'acts': 0, 'raw': 7, 'clip': 7, 'ee_pre': 3, 'ee_post': 3, 'goal_pos': 3, 'obs_sha': None, 'robot_contacts': None,
          'ncon': 0, 't_plan': None, 'i': None}
NTR3 = 40   # rt_eval_e24.py logs tr3 for t < NTR3


def _num_vec(v, n):
    return isinstance(v, (list, tuple)) and len(v) == n and all(isinstance(x, (int, float)) and x == x for x in v)


def trace_status(r, nopen=8):
    """Validate the aligned opening trace of one episode row against its recorded length.
    Returns (valid, opening_complete, why). Checks: tr / tr2 / tr3 lengths agree with the episode length
    (tr3 = min(len(tr), NTR3) rows), timestamps t = 0,1,2,... equal to tr[j][0] and tr2[j][0], required tr3 fields present with
    the right shape (raw, clip, ee_pre, ee_post, goal_pos, robot_contacts, obs_sha, ...), execution counter 'acts' non-decreasing in
    steps of 0/1, decision index t_plan / in-plan index i consistent (i = t - t_plan) at executed steps.
    opening_complete = >= nopen executed steps. A valid trace with fewer executed steps ended early (genuine early
    termination: placement is kept, the opening is inconclusive); a longer episode (len(tr) >= NTR3) must complete."""
    tr, tr2, t3 = r.get('tr'), r.get('tr2'), r.get('tr3')
    if not (tr and tr2 and t3 and r.get('scene0') and r.get('ctrl')):
        return False, False, 'empty trace/scene0/ctrl'
    T = r.get('t')
    if not isinstance(T, int) or isinstance(T, bool): return False, False, 'episode length r[t] missing'
    if not (len(tr) == len(tr2) == T): return False, False, f'tr/tr2 length {len(tr)}/{len(tr2)} vs recorded t={T}'
    if len(t3) != min(T, NTR3): return False, False, f'tr3 length {len(t3)} vs episode {T}'
    prev, n_exec = 0, 0
    for j, e in enumerate(t3):
        for k, n in T3_REQ.items():
            if k not in e: return False, False, f'tr3[{j}] missing {k}'
            if n and not _num_vec(e[k], n): return False, False, f'tr3[{j}].{k} shape'
        if e['t'] != j or tr[j][0] != j or tr2[j][0] != j: return False, False, f'timestamp at {j}'
        if not isinstance(e['robot_contacts'], list) or not isinstance(e['obs_sha'], str): return False, False, f'tr3[{j}] fields'
        d = e['acts'] - prev
        if d not in (0, 1): return False, False, f'acts jump at {j}'
        if d == 1:
            n_exec += 1
            if e['t_plan'] is None or e['i'] != e['t'] - e['t_plan'] or e['i'] < 0: return False, False, f'plan index at {j}'
        prev = e['acts']
    complete = n_exec >= nopen
    if not complete and T >= NTR3: return False, False, f'only {n_exec} executed in {len(tr)} steps'
    return True, complete, 'ok'


def out_ok(p, task=None, arm=None, ns=None, nopen=8):
    """Valid only if the saved args match the requested job (task, pose arm, noise seed, registered configuration) and
    trace_status() accepts the aligned trace (early termination is valid, the opening then inconclusive)."""
    try:
        d = json.load(open(p)); r = d['rows']; a = d['args']
        if not (len(r) == 1 and 'ok' in r[0]):
            return False
        if any(a.get(k) != v for k, v in EXPECT.items()):
            return False
        if task is not None and (a.get('task') != task or a.get('armnom') != (1 if arm == 'nom' else 0)
                                 or a.get('noise_seed') != ns):
            return False
        return trace_status(r[0], nopen)[0]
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
