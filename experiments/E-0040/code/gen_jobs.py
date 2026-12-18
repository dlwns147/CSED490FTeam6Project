# E-0040 job lists. Usage: gen_jobs.py OUT_DIR [--gpu 0] [--pace 1] [--mix-k 4] [--tasks 0,1,2,6,8 --init0 0 --eps 20 --seed-base 13000 (registered panel)]
# Writes OUT_DIR/../<name>_board.jobs (BOARD moving + speed 0, one client), _mix.jobs (BOARD-MIX moving, mix-k clients), _sim.jobs (SIM moving + speed 0, 2 workers). 97 + 97 + 97 + 194 = 485 episodes.
# Job grouping = E-0038: 10 episodes per job, seed 13000+100*task+init0, episode index 0-9 (the belt, delay and noise streams depend on it). All env / control flags are E-0038's.
import argparse, json, os
p = argparse.ArgumentParser(); p.add_argument('out'); p.add_argument('--gpu', type=int, default=0); p.add_argument('--pace', type=int, default=1); p.add_argument('--mix-k', type=int, default=4)
p.add_argument('--tasks', default='0,1,2,6,8'); p.add_argument('--init0', type=int, default=0); p.add_argument('--eps', type=int, default=20); p.add_argument('--seed-base', type=int, default=13000); a = p.parse_args()
RG = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0038/results/m2_ranges.json'; R = json.load(open(RG))['tasks']; RS = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/resize_ms.json'))['resize_ms']
ok = lambda t, i: any(q['init'] == i and q['hi'] - q['lo'] >= 0.05 for q in R[str(t)]['per_init']); T = [int(x) for x in a.tasks.split(',')]; out = a.out.rstrip('/')
PI = f'--policy pi --resize_ms {RS} --d 2 --dauto 1 --mode async'; ARM = dict(BOARD=f'{PI} --pace {a.pace}', MIX=f'{PI} --dd_mix 0.07', SIM='--policy sp --ckpt t2_ours_para_t.pt --d 2 --dauto 1 --dd_mix 0.07 --mode async')
for name, arm, conds, k in (('board', 'BOARD', ('mov', 's0'), 1), ('mix', 'MIX', ('mov',), a.mix_k), ('sim', 'SIM', ('mov', 's0'), 2)):
    J = []; n = 0
    for i0 in range(a.init0, a.init0 + a.eps, 10):  # moving and speed 0 of a chunk back to back; first halves of all tasks before the second halves
        e = min(10, a.init0 + a.eps - i0)
        for t in T:
            u = sum(ok(t, i) for i in range(i0, i0 + e))
            for c in conds if u else (): n += u; J.append(f"{ARM[arm]} --suite libero_spatial --task {t} --eps {e} --seed {a.seed_base+100*t+i0} --init0 {i0} --E 8 --nfe 4 --m2 1 --m2_ranges {RG} --tau 1 --m2_on table --m2_belt step --v {10 if c == 'mov' else 0} --wallcap 1200 --trace 1 --mtrace 1 --dev cuda:{a.gpu} --out {out}/M2_{c}_{arm}_t{t}_i{i0}.json")
    open(f'{out}_{name}.jobs', 'w').write('\n'.join(f'W {a.gpu} {1+i%k} {j}' for i, j in enumerate(J)) + '\n'); print(name, len(J), 'jobs', n, 'episodes')
