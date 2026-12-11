#!/usr/bin/env python3
"""E-0028 driver (runs inside the dlimp container on gs09): one rt_eval_fc.py process per Robot-init cell (both poses, 3 seeds, student + teacher).
Teacher server must already listen on --tport. Skips cells whose output is valid."""
import argparse, json, os, subprocess, sys, threading, queue, time
REPO = '/NAS/SJ/POSTECH/dl_imp/project'; E = f'{REPO}/experiments/E-0028'
RT = f'{E}/code/rt_run_fc.sh'
ROBOT_IDS = [270, 291, 297, 303, 312, 315, 367, 372, 397, 407, 411, 412, 415, 417, 423,
             431, 432, 461, 463, 464, 479, 481, 495, 525, 531, 539, 551, 556, 557, 562]
def ok(p):
    try: d = json.load(open(p)); return len(d['rows']) == 6 or d.get('synth_ok', False) or len(d['rows']) == 6
    except Exception: return False
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--dev', default='cuda:7'); ap.add_argument('--tasks', default=''); ap.add_argument('--tport', type=int, default=10460)
    ap.add_argument('--par', type=int, default=3); ap.add_argument('--outdir', default=f'{E}/results/cells'); ap.add_argument('--logdir', default=f'{E}/results/logs'); ap.add_argument('--synth', type=int, default=0)
    A = ap.parse_args(); os.makedirs(A.outdir, exist_ok=True); os.makedirs(A.logdir, exist_ok=True)
    tasks = [int(t) for t in A.tasks.split(',') if t] or ROBOT_IDS
    q = queue.Queue(); [q.put(t) for t in tasks]; fail = []
    def worker():
        while True:
            try: t = q.get_nowait()
            except queue.Empty: return
            out = f'{A.outdir}/{"synth" if A.synth else "cell"}_t{t}.json'
            if ok(out): continue
            cmd = ['bash', RT, '--policy', 'sp', '--ckpt', 't2_ours_dagger3bcall.pt', '--suite', 'libero_spatial', '--task', str(t), '--eps', '1', '--seed', '5000', '--init0', '0',
                   '--E', '8', '--d', '2', '--mode', 'async', '--nfe', '4', '--noise_seed', '0', '--dev', A.dev, '--out', out, '--firstchunk', '1', '--tport', str(A.tport), '--synth', str(A.synth)]
            if A.synth: cmd += ['--armnom', '1']
            env = dict(os.environ, RT_SCRIPT_OVERRIDE='1')
            t0 = time.time()
            with open(f'{A.logdir}/{"synth" if A.synth else "cell"}_t{t}.log', 'w') as fh:
                rc = subprocess.run(cmd, cwd=REPO, stdout=fh, stderr=subprocess.STDOUT).returncode
            print(f'[{time.strftime("%H:%M:%S")}] t{t} rc={rc} ok={os.path.exists(out)} {time.time()-t0:.0f}s', flush=True)
            if not os.path.exists(out): fail.append(t)
    ths = [threading.Thread(target=worker) for _ in range(A.par)]; [th.start() for th in ths]; [th.join() for th in ths]
    print('DONE failed:', fail); sys.exit(1 if fail else 0)
main()
