# E-0043 p2: writes results/smoke/smoke.md, manifest.md, metrics.json from the dry4 run (called by smoke.sh from the project root). Usage: smoke_report.py NAME
import sys, os, json, glob, hashlib, subprocess, re, numpy as np
N = sys.argv[1]; E = 'experiments/E-0043'; R = E + '/results'; S = R + '/smoke'; W = '/SSD/dl_imp_vla/work/E-0043/out'; sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
code = subprocess.run(f'cd {E} && find code -type f -not -path "*/__pycache__/*" | sort | xargs sha256sum | sha256sum', shell=True, capture_output=True, text=True).stdout.split()[0]
st = json.load(open(f'{R}/{N}/stage.json')); pu = [json.loads(l) for l in open(f'{S}/per_unit.jsonl')]
log = open(f'{W}/{N}.log').read(); t0 = int(re.search(r'START (\d+)', log)[1]); t1 = int(open(f'{W}/{N}.end').read().split()[2]); wall = t1 - t0
eps = sum(c['n'] for k, c in st['cells'].items()); u = [x for x in open(f'{S}/gpu_sample.txt').read().split('\n') if x]
util = [[int(v) for v in l.split(',')[1:2]] for l in u if ',' in l]; mem = [int(l.split(',')[-1]) for l in u if ',' in l]; ug = np.array([x[0] for x in util]) if util else np.array([0])
rt = json.load(open(f'{R}/tv_board_rel.json')); rb = json.load(open(f'{R}/tv_board_bc.json')); gp = json.load(open(f'{R}/tv_gpu_check.json')); pr = rt['parity']
json.dump(dict(stage=st['stage'], verdict=st['verdict'], rule_win=st['rule_win'], rule_loss=st['rule_loss'], panel_verdicts=st['panel_verdicts'], episodes=eps, wall_s=wall, code_sha256=code), open(S + '/metrics.json', 'w'), indent=1)
rows = {(x['metric'], x['group']) for x in pu}; arms = sorted({x['group'].split('|')[0] for x in pu if '|' in x['group']})
cfg = json.load(open(R + '/config.json')); ds = {a: [(os.path.basename(p), sha(p)) for p in glob.glob(f'{W}/{N}/{a}_*_t*_i*.json')[:1]] for a in arms}
dd = {}
for f in glob.glob(f'{W}/{N}/TV*_t*.json'):
    d = json.load(open(f)); dd.setdefault(d['args']['arm'], set()).add(os.path.basename(d['args']['dd_file']))
steps = {a: st['cells'][f'{a} | mov']['steps'] for a in arms}
eta = wall * 1200 / eps
M = f"""# E-0043 smoke (probe p2, stage S) -- run {N}: `launch.sh {N} --dry 1 --tasks 1,6`, all {len(arms)} arms ({', '.join(arms)}), gs09 GPUs 1-3, then `finalize.sh`
code hash (`cd experiments/E-0043 && find code -type f | sort | xargs sha256sum | sha256sum`, without __pycache__): **{code}**
Status of this smoke: the numbers below; panel is 4 units x 2 tasks, so {st['verdict']} here shows that the code runs and is NOT evidence.

## Inputs (exact identity)
- results/units.json {sha(R + '/units.json')}, ranges.json {sha(R + '/ranges.json')}, config.json {sha(R + '/config.json')} = {cfg}
- delay files: tv_pi_ms_rel.json {sha(R + '/tv_pi_ms_rel.json')} ({len(json.load(open(R + '/tv_pi_ms_rel.json'))['ms'])} decisions, released checkpoint on the Pi), tv_pi_ms.json {sha(R + '/tv_pi_ms.json')} ({len(json.load(open(R + '/tv_pi_ms.json'))['ms'])} decisions, BC)
- delay file each arm's jobs ran with (from the result files' args): {({k: sorted(v) for k, v in dd.items()})}  -> TV: rel, TVX: bc, as registered by p2 step 2
- released ONNX {sha('/SSD/dl_imp_vla/q_pi9/turbovla_decision_text.onnx')}, BC ONNX {sha('/SSD/dl_imp_vla/q_pi9_bc/turbovla_decision_text.onnx')}, aux_rel {sha('/SSD/dl_imp_vla/work/E-0043/tv/aux_rel.npz')}, aux_bc {sha('/SSD/dl_imp_vla/work/E-0043/tv/aux_bc.npz')}, bc_weights {sha('/SSD/dl_imp_vla/work/E-0043/tv/bc_weights.pt')}
- units eligible under the prereg: dry units come from results/units.json 'dry' lists of tasks 1 and 6 (all arms, same units: pairing check below); no registered unit was run.
- Panel complete: analyze.py refuses incomplete panels (tested: test_analyze_S.txt, missing_job / missing_unit / extra_unit).

## Run
- {eps} arm-episodes (all arms, mov + s0, tasks 1 and 6, dry units) in **{wall} s** wall on 3 GPUs (servers start, jobs, continuations) = {eps / wall:.2f} episodes/s. GPU utilisation of GPUs 1-3 sampled every 10 s: mean {ug.mean():.0f} %, max {ug.max():.0f} %; peak memory per GPU {max(mem) if mem else 'n/a'} MiB (sampler file results/smoke/gpu_sample.txt).
- ETA of the registered 1200 episodes on the same 3 GPUs, if linear in episodes: {eta / 60:.0f} min; startup does not scale, so this is an upper bound; the projection in report.md (30-50 min) stands.
- Delay steps measured in the run (share of decisions): { {a: steps[a] for a in arms} }
- pairing: {st['pairing']}

## Sanity / known-answer / decision cases (results/test_analyze_S.txt, code/test_analyze.py, same analyze.py that finalize.sh runs, same rule rows score.py reads)
- sanity (arm values known): case `win`, ratio {2.15:.2f} = 28/13 computed by hand, diff +6.7 pp: asserted to 1e-9 in the test.
- known-answer contrast: OURS and TV differ by a known amount in each case; ratio and difference equal the independent computation; intervals equal an independent pure-python bootstrap within tolerance.
- decision cases (expected = actual, all asserted): WIN, LOSS (success), LOSS (rate), OPEN, win only on task 5 -> OPEN, **review_2 counterexample -> OPEN (full panel WIN, panel without task 5 LOSS: no SIM-WIN)**, full LOSS stays LOSS, both panels WIN -> SIM-WIN; refused: missing job, missing unit, extra unit, wrong delay step, wrong checkpoint, TV step outside its own checkpoint's times, TV with BC's delay file, TVX with the released file.
- this run: panel verdicts {st['panel_verdicts']}, verdict {st['verdict']}, rule rows rule_win {st['rule_win']} rule_loss {st['rule_loss']}; per_unit.jsonl rows {len(pu)}; `score.py` output: results/smoke/score.out.
- T(TV0)/T(TV) {st['ratios_moving']['TV0 / TV']}; T(OURS)/T(TV0) {st['ratios_moving']['OURS / TV0']}

## Reference match (TV = released checkpoint, the arm's own checkpoint)
| item | GPU server (arm in the sim) | Pi (board) |
|---|---|---|
| model | released TurboVLA 216M, FP32, turbovla_libero.pth, ONNX {sha('/SSD/dl_imp_vla/q_pi9/turbovla_decision_text.onnx')} | same ONNX file on the Pi, onnxruntime, 4 threads |
| input / output code | tv_io.py, identical to the official evaluator (tv_gpu_check.json: pix / state / action diff {gp['io']['pix_max_diff']}, {gp['io']['state_max_diff']}, {gp['io']['action_max_diff']}; chunk vs official CPU {gp['io']['chunk_vs_official_cpu']:.1e}) | the same tv_io.py |
| agreement with the exported graph | released: max diff {gp['rel']['max_abs_diff_normalised']:.1e} (normalised, {gp['rel']['pairs']} pairs) | -- |
| parity of the Pi's chunk against the GPU server | -- | **{pr['decisions']} real decisions: largest difference {pr['max_abs_diff']:.2e}, mean {pr['mean_abs_diff']:.2e}, gripper signs differing {pr['gripper_sign_differs']} of {pr['gripper_values']}**, repeat difference {pr['repeat_max_diff']:.1e} (results/tv_board_rel.json) |
| time per decision | server ms per decision as the arm's delay is NOT used in sim: the delay is a draw from tv_pi_ms_rel.json | released on the Pi: median {rt['steady']['ms'][0]} ms, 50 ms steps {rt['steady']['steps']}; BC: median {rb['steady']['ms'][0]} ms, {rb['steady']['steps']} |
| precision / stored bytes | FP32, 4 bytes per value (no quantisation; the budget of this experiment is time, not bytes) | FP32 |
Differences between the sim path and the deployed path (named): decision time is injected (draw from the Pi's times), the model runs on a GPU with full FP32 (no autocast); the Pi's text features are the same stored ones; network and queue time are left out for all arms (registered delay rule).
"""
open(S + '/smoke.md', 'w').write(M)
MF = f"""# Manifest (E-0043 stage S, code hash {code})
Launch: `bash experiments/E-0043/code/launch.sh full` (after the lock; `launch.sh {N} --dry 1 --tasks 1,6` for this smoke), then `bash experiments/E-0043/code/finalize.sh full`. Loaded files: results/config.json, units.json, ranges.json, tv_pi_ms.json, tv_pi_ms_rel.json (all hashed into CODE_REV by launch.sh).
Smoke run: `bash experiments/E-0043/code/smoke.sh` (results/smoke/smoke.out).
| registered quantity | computed at | scorer / data | smoke rows |
|---|---|---|---|
| episode time, T = solved / total time per minute | code/analyze.py `load` (q[k]['s'], 'ok') and `rate` | analyze.py reads results of rt_eval_e43.py | results/smoke/per_unit.jsonl metrics success_60s, episode_s |
| R = T(OURS)/T(TV), Dy = Y(OURS) - Y(TV), moving | code/analyze.py `contrast` (X = OURS, Y = TV; ratio = rate(X)/rate(Y), diff = X.ok - Y.ok) via `main` C['OURS / TV | mov'] | 95% two-level bootstrap `Boot`, 20000, seed 20261218 | stage.json contrasts |
| per-panel ordered verdict (LOSS, then WIN, else OPEN) | code/analyze.py `panel` | same | stage.json panel_verdicts |
| rule: SIM-LOSS if full panel LOSS; SIM-WIN only if both panels WIN; else OPEN | code/analyze.py `verdict`, used in `main` (V) | scripts/score.py reads rule_win / rule_loss rows (`unit: rule`) | per_unit.jsonl rows metric rule_win / rule_loss, groups OURS and TV |
| leave-one-task-out | analyze.py `main` loo | same bootstrap | stage.json leave_one_task_out |
| T(TV0)/T(TV), T(OURS)/T(TV0) (no cause sentence) | analyze.py `main` ratios_moving | same | stage.json ratios_moving |
| delay of TV / TVX per decision | code/make_runner.py (patched into rt_eval_e43.py: DDF draw with u = DMR.random()) with --dd_file from code/gen_jobs.py `DF(k)`; allowed steps checked in analyze.py `load` ('delay rule', 'delay file') | tv_pi_ms_rel.json (TV), tv_pi_ms.json (TVX) | result files args.dd_file |
| TV checkpoint | results/config.json board_checkpoint; gen_jobs.py ARM; analyze.py `load` 'checkpoint' (rck) | -- | args.rck |
| units, seeds | code/gen_jobs.py `chunks`, seed = seed_base + 100 task + init0 | results/units.json | analyze.py `load` 'seed' |
"""
open(S + '/manifest.md', 'w').write(MF); print('wrote smoke.md, manifest.md, metrics.json; code hash', code)
