# STAGE B (board run), UNTESTED: see run_stage.sh. Chunks must equal those of ../gen_jobs.py (the plate path depends on the chunk).
# E-0043 job lists. Usage: gen_jobs.py OUT_DIR [--tasks 0,..,9] [--mov '10-19;2-7' --s0 10-14 | --dry] [--gpus 1,2,3] ; writes OUT_DIR/../<name>_board.jobs, _gpu.jobs, _pi0.jobs
# Units from results/units.json (registered panel); arm settings from results/config.json (chosen checkpoint, Pi delay of TurboVLA in steps and its mix).
# A chunk is a run of initial states: A = 10-19, B = 2-9 (only the registered ones), speed 0 = 10-14. Episode with initial state i has seed 43000+100*task+i in every arm; the plate path depends on seed base and chunk, both equal in every arm.
#  board (one client, GPU 1 renders): blocks of one task, ours then TurboVLA, each moving then speed 0; both paced like a 20 Hz robot, delay = ceil(own time on the Pi / 50 ms) per decision.
#  gpu: TV0 (chosen checkpoint, zero delay), TV7 (7 steps), TVX (the other checkpoint at the Pi's delay); pi0: pi0.5 at its own measured time per call (one client alone on its GPU).
import argparse, json, os
p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--tasks', default=''); p.add_argument('--dry', type=int, default=0); p.add_argument('--gb', type=int, default=1); p.add_argument('--gt', type=int, default=2); p.add_argument('--gp', type=int, default=3); p.add_argument('--k', type=int, default=3); a = p.parse_args()
H = os.path.dirname(os.path.abspath(__file__)); E = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043'; U = json.load(open(H + '/../results/units.json')); K = json.load(open(H + '/../results/config.json')); ck = K['board_checkpoint']; ot = {'rel': 'bc', 'bc': 'rel'}[ck]; out = a.out.rstrip('/'); SB = U['seed_base']
T = [int(x) for x in a.tasks.split(',')] if a.tasks else U['tasks']; X = K['tv_pi_delay']; dl = f"--d {X['steps']}" if not X['share_next'] else f"--d {X['steps']} --dauto 1 --dd_lo {X['steps']} --dd_mix {X['share_next']}"
ARM = dict(OURS='--policy pi --d 2 --dauto 1 --mode async --E 8 --pace 1', TV=f'--policy remote --rport 19913 --rck {ck}@pi --d 24 --dauto 1 --mode sync --E 12 --pace 1',
           TV0=f'--policy remote --rport PORT --rck {ck}@gpu --d 0 --mode sync --E 12', TV7=f'--policy remote --rport PORT --rck {ck}@gpu --d 7 --mode sync --E 12', TVX=f'--policy remote --rport PORT --rck {ot}@gpu {dl} --mode sync --E 12', PI0='--policy remote --rport 10500 --d 3 --dauto 1 --mode async --E 8')
def chunks(t, c):
    u = U['units'][str(t)]
    if a.dry: return [(min(u['dry']), sorted(u['dry']))]
    s = set(u['mov' if c == 'mov' else 's0']); return [(lo, sorted(i for i in s if lo <= i <= hi)) for lo, hi in ((10, 19), (2, 9)) if any(lo <= i <= hi for i in s)]
def job(arm, t, c, lo, I, g):
    return f"{ARM[arm]} --arm {arm} --cond {c} --suite libero_spatial --task {t} --eps {max(I) - lo + 1} --m_inits {','.join(map(str, I))} --seed {SB + 100 * t + lo} --init0 {lo} --nfe 4 --m1 1 --stage 1 --stay 3 --m1_ranges {E}/results/ranges.json --tau 1 --v {10 if c == 'mov' else 0} --wallcap 1320 --trace 1 --mtrace 1 --snaps {out}/snaps --dev cuda:{g} --out {out}/{arm}_{c}_t{t}_i{lo}.json"
n = {}; B = []
for t in T:
    for arm in ('OURS', 'TV'):
        for c in ('mov', 's0'):
            for lo, I in chunks(t, c): B.append(f'W {a.gb} 1 ' + job(arm, t, c, lo, I, a.gb)); n[arm] = n.get(arm, 0) + len(I)
G = []; Q = []
for c in ('mov', 's0'):
    for t in T:
        for lo, I in chunks(t, c):
            for arm in ('TVX', 'TV0', 'TV7'): G.append((arm, t, c, lo, I)); n[arm] = n.get(arm, 0) + len(I)
            Q.append(f'W {a.gp} 1 ' + job('PI0', t, c, lo, I, a.gp)); n['PI0'] = n.get('PI0', 0) + len(I)
port = lambda arm, k: 10510 + k + (10 if arm == 'TVX' else 0); L = [f'W {a.gt} {1 + j % a.k} ' + job(*x, a.gt).replace('PORT', str(port(x[0], 1 + j % a.k))) for j, x in enumerate(G)]
for nm, J in (('board', B), ('gpu', L), ('pi0', Q)): open(f'{out}_{nm}.jobs', 'w').write('\n'.join(J) + '\n'); print(nm, len(J), 'jobs')
json.dump(dict(gpu=[f'tv:{c}:{a.gt}:{port(x, k)}' for k in range(1, a.k + 1) for c, x in ((ck, 'TV0'), (ot, 'TVX'))], pi0=[f'pi0:{a.gp}:10500'], ck=ck), open(f'{out}_servers.json', 'w')); print('episodes', n)
