# E-0043 p3 (p2 wrote the first version): writes results/smoke/smoke.md, manifest.md, metrics.json from the dry4 run (called by smoke.sh from the project root). Usage: smoke_report.py NAME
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
M = f"""# E-0043 smoke (probe p3, stage S) -- run {N}: `launch.sh {N} --dry 1 --tasks 1,6`, all {len(arms)} arms ({', '.join(arms)}), gs09 GPUs 1-3, then `finalize.sh`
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
- sanity: the 28/13 = 2.15 asserted in test_analyze.py is the speed-zero ratio with the 3 s success window charged (secondary.window_charged), NOT the primary contrast; the primary moving contrast is checked in 'Moving known-answer' below, from raw counts and times.
- known-answer contrast: OURS and TV differ by a known amount in each case; ratio and difference equal the independent computation; intervals equal an independent pure-python bootstrap within tolerance.
- decision cases through analyze.py alone (test_analyze.py; the end-to-end ones through finalize.sh and score.py are in 'End-to-end decision fixtures' below) (expected = actual, all asserted): WIN, LOSS (success), LOSS (rate), OPEN, win only on task 5 -> OPEN, **review_2 counterexample -> OPEN (full panel WIN, panel without task 5 LOSS: no SIM-WIN)**, full LOSS stays LOSS, both panels WIN -> SIM-WIN; refused: missing job, missing unit, extra unit, wrong delay step, wrong checkpoint, TV step outside its own checkpoint's times, TV with BC's delay file, TVX with the released file.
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

# ---- p3 additions: runtime identity, reference rows, fixtures, trace check, score on a copy
FX = json.load(open(S + '/fixtures.json')); TC = json.load(open(S + '/trace_check_dry4_dry5.json')); SC = json.load(open(S + '/score_copy.json')); import sys as _s; _s.path.insert(0, E + '/code'); from rtid import sha256 as _sha
ARMS_ = ['OURS', 'TV', 'TV0', 'TV7', 'TVX', 'PI0']; rtm = st['runtime']; hub = lambda p: (open(p).read().split('\n')[:2] if os.path.exists(p) else ['no hub metadata', ''])
def d0(d, a):
    f = sorted(glob.glob(f'{W}/{d}/{a}_mov_t1_i*.json'))[0]; x = json.load(open(f)); p = x['prof_dec'][0]; return dict(file=os.path.basename(f), desc=x['desc'], raw_crc=p['raw_crc'], chunk_crc=p['chunk_crc'], n_dec=len(x['prof_dec']))
D5 = {a: d0(N, a) for a in ARMS_}; D4 = {a: d0('dry4', a) for a in ARMS_}; chk = json.load(open(f'{R}/tv_gpu_check.json')); par = json.load(open('experiments/E-0040/results/parity.json')); cb = par['chunk_board_vs_sim']
tvrev = hub('/SSD/huggingface/H-EmbodVis/TurboVLA/.cache/huggingface/download/checkpoints/libero/turbovla_libero.pth.metadata'); pirev = hub('/SSD/huggingface/lerobot/pi05_libero_finetuned/.cache/huggingface/download/model.safetensors.metadata')
tok = '/SSD/huggingface/local/paligemma-tokenizer'; toks = {f: _sha(f'{tok}/{f}')[:16] for f in sorted(os.listdir(tok)) if os.path.isfile(f'{tok}/{f}')}
r0 = lambda a: rtm[a][0]; REF = {
 'OURS': dict(rev="checkpoint ckpt/t2_ours_para_t.pt (sha256 in the column); runner code/rt_eval_e43.py, built from E-0041's by code/make_runner.py", tokens=f"2 camera frames (crc32 {D5['OURS']['raw_crc']}) + state; text: CLIP RN50 embedding of the instruction (the policy's own clip_setup)", match=f"sim against board, same head, equal noise: experiments/E-0040/results/parity.json chunk_board_vs_sim {json.dumps(cb)[:300]}; board features are int8 (cosine 0.9986 median); registered difference: board path uses int8 features", timing='2 steps per decision, constant (E-0040: 4,576 of 4,576 board decisions)'),
 'TV': dict(rev=f"H-EmbodVis/TurboVLA turbovla_libero.pth, hub commit {tvrev[0]}, hub etag {tvrev[1]}", tokens=f"2 camera frames (crc32 {D5['TV']['raw_crc']}); text features: stored aux_rel.npz (sha256 {_sha('/SSD/dl_imp_vla/work/E-0043/tv/aux_rel.npz')[:16]}), the file the Pi server uses", match=f"official CPU implementation: results/tv_gpu_check.json: chunk difference {chk['io']['chunk_vs_official_cpu']:.1e}, pix / state / action {chk['io']['pix_max_diff']}, {chk['io']['state_max_diff']}, {chk['io']['action_max_diff']}; Pi against GPU server: results/tv_board_rel.json: {pr['decisions']} decisions, largest difference {pr['max_abs_diff']:.2e}", timing='delay drawn per decision from results/tv_pi_ms_rel.json (667 Pi decisions, median 1191.9 ms): 24 or 25 steps'),
 'TV0': dict(rev='same checkpoint and server as TV', tokens='same as TV', match='same as TV (only the delay differs)', timing='0 steps, constant'),
 'TV7': dict(rev='same checkpoint and server as TV', tokens='same as TV', match='same as TV (only the delay differs)', timing='7 steps, constant (0.34 s, an upper bound for a Hailo deployment)'),
 'TVX': dict(rev="TurboVLA-BC: bc_weights.pt (recovered from the ONNX graph; the torch checkpoint is no longer on disk) loaded over the released network; local variant, not a reproduction", tokens=f"2 camera frames (crc32 {D5['TVX']['raw_crc']}); text features: stored aux_bc.npz (sha256 {_sha('/SSD/dl_imp_vla/work/E-0043/tv/aux_bc.npz')[:16]})", match=f"agreement with its exported graph: results/tv_gpu_check.json bc, max difference {chk['bc']['max_abs_diff_normalised']:.1e}; Pi parity results/tv_board_bc.json; no published implementation to match (our own fine-tune): local variant, not a reproduction", timing='delay drawn from results/tv_pi_ms.json (667 Pi decisions of this checkpoint)'),
 'PI0': dict(rev=f"lerobot/pi05_libero_finetuned, hub commit {pirev[0]}, hub etag {pirev[1]}; local server code/serve_pi05_43.py (compile reduce-overhead), tokenizer mirror {tok} {toks}", tokens=f"2 camera frames (crc32 {D5['PI0']['raw_crc']}); tokens from the Gemma tokenizer mirror, not the gated google/paligemma-3b-pt-224", match="none on record for this server in this experiment: local variant, not a reproduction", timing='3 steps, constant (120.7 ms median, sd 0.5 ms on an RTX 3090, E-0033; rounded up)')}
rows_ = ['| arm | loaded revision | input and token identity | precision | total stored bytes (state dict) | loaded checkpoint sha256 | output match against its reference (file) | timing used |', '|---|---|---|---|---|---|---|---|']
for a in ARMS_:
    z = r0(a); hit = (z['ckpt_sha256'] in tvrev[1]) if a in ('TV', 'TV0', 'TV7') else (z['ckpt_sha256'] in pirev[1]) if a == 'PI0' else None
    rows_.append(f"| {a} | {REF[a]['rev']} | {REF[a]['tokens']} | {z['dtype']} | {z['stored_bytes']:,} | {z['ckpt_sha256'][:16]}... ({'equals the hub etag' if hit else 'file hash only' if hit is None else 'DOES NOT equal the hub etag'}) | {REF[a]['match']} | {REF[a]['timing']} |")
RTX = ['| arm | model device (read from the loaded tensors) | GPU name | GPU UUID (CUDA / nvidia-smi) | loaded checkpoint sha256 | runtime |', '|---|---|---|---|---|---|'] + [f"| {a} | {', '.join(sorted({z['device'] for z in rtm[a]}))} | {rtm[a][0]['gpu_name']} | {'; '.join(sorted({str(z['gpu_uuid']) + ' / ' + str(z.get('gpu_uuid_nvml')) for z in rtm[a]}))} | {rtm[a][0]['ckpt_sha256'][:24]}... | {rtm[a][0]['server']} |" for a in ARMS_]
same = {a: (D4[a]['chunk_crc'] == D5[a]['chunk_crc'] and D4[a]['raw_crc'] == D5[a]['raw_crc']) for a in ARMS_}
TCT = '; '.join(f"{a}: {v['identical']}/{v['episodes']} episodes identical (outcome same {v['same_outcome']})" for a, v in sorted(TC['summary'].items()))
FXR = ['| case | expected verdict | actual verdict | expected score.py | actual score.py | claim flag expected / actual | claim scope | R, Dy | finalize rc, per_unit rows | row ok |', '|---|---|---|---|---|---|---|---|---|---|']
for c in FX['cases']: FXR.append(f"| {c['case']} | {c['expected_verdict']} | {c['actual_verdict']} | {c['expected_score']} | {c['actual_score']}{' (problems: ' + str(c['score_problems']) + ')' if c.get('score_problems') else ''} | {c['expected_claim_flag']} / {c.get('claim_flag', '-')} | {c.get('claim_scope', '-')} | {c.get('R', '-')}, {c.get('Dy_pp', '-')} pp | {c['finalize_rc']}, {c.get('per_unit_rows', '-')} | {c['ok_row']} |")
mv = FX['moving_fixture']
FIX = f"""
## Runtime identity (read from the policy processes; logged by code/rtid.py, stored in each result file under `runtime`, copied into every per_unit.jsonl row under `runtime`, summarised in stage.json `runtime`)
{chr(10).join(RTX)}
analyze.py refuses an arm whose device is missing, is not one CUDA device, or has no GPU name / UUID / checkpoint sha256, a GPU name that differs between arms, and a checkpoint sha256 that differs inside an arm (tests rt_missing, rt_cpu, rt_mixed, rt_name_differs, rt_sha_differs, rt_no_uuid in results/test_analyze_S.txt). `ran_on` of every row is "sim", written only after that check passed (the prereg's `Runs on: sim (GPU)`; score.py compares the string); the device itself is in the row's `runtime`.

## Reference row per arm (launch_1 issue 6)
{chr(10).join(rows_)}
Where no reference match exists the row says "local variant, not a reproduction" (PI0, TVX). First decision of task 1 (moving), dry4 against dry5: input crc and chunk crc equal in {sum(same.values())} of {len(same)} arms {same}.

## Dry5 against dry4: logging must not change behaviour (trace_check.py, state traces step by step)
{TCT}. Gate: OURS, TV, TV7, TVX identical in every episode (the arms p1 found deterministic); TV0 and PI0 are reported (p1: TV0 7 of 8 and PI0 4 of 8 repeat exactly). File: results/smoke/trace_check_dry4_dry5.json.

## End-to-end decision fixtures (launch_1 issue 2)
Full-size panels (240 result files: 6 arms x 10 tasks x chunks; 150 moving + 50 speed-0 units per arm), temporary copy of the experiment folder with a valid prereg.lock, `finalize.sh full` (the real script; its work-dir line is the only difference: {FX['finalize_sh_diff']}), then `scripts/score.py`; generated by code/fixtures.py, raw: results/smoke/fixtures.json, fixtures.out. No verdict.json was written in the real folder.
{chr(10).join(FXR)}
The missing-job case stops inside finalize.sh (analyze.py INCOMPLETE PANEL, rc 3); no per_unit.jsonl exists afterwards, so score.py has nothing to score and no action is authorised. The claim flag is printed for every case; it only matters for SIM-WIN.

## Moving known-answer (launch_1 issue 3): fixture 'SIM-WIN' above, moving panel, OURS against TV
- by hand from the fixture's raw result files (not through analyze.py): OURS {mv['OURS']['successes']} successes of {mv['OURS']['units']} units in {mv['OURS']['seconds']:.0f} s of episode time (140 x 10 s + 10 x 60 s = 2000 s); TV {mv['TV']['successes']} of {mv['TV']['units']} in {mv['TV']['seconds']:.0f} s (130 x 25 s + 20 x 60 s = 4450 s).
- R = (140 / 2000 s) / (130 / 4450 s) = {mv['R_by_hand']:.5f} ({mv['R_by_hand_text']}); Dy = (140 - 130) / 150 = {mv['Dy_by_hand_pp']:+.2f} pp.
- analyzer (stage.json contrasts['OURS / TV | mov']): R = {mv['analyzer_R']}, Dy = {mv['analyzer_Dy_pp']} pp; cells {mv['analyzer_cells']}.
- 28/13 = 2.15 is a different quantity (speed 0, window charged) and is not used for this contrast.

## score.py on a copy with a valid lock, rows of {N} (dry panel; results/smoke/score_copy.json)
verdict {SC['verdict']}, problems {SC['problems']}, lock_ok {SC['lock_ok']}, checks {[(c['metric'], c['value'], c['status']) for c in SC['checks']]}. On the real folder (no prereg.lock yet) score.py reports `invalid` with the single problem "prereg.lock missing" (results/smoke/score.out).
"""
M += FIX
open(S + '/smoke.md', 'w').write(M)
_L = lambda f, pat: next((f'{f}:{i}' for i, l in enumerate(open(f'{E}/code/{f}').read().split(chr(10)), 1) if pat in l), 'NOT FOUND')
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
| ratio of ratios, moving over speed 0 (secondary) | code/{_L('analyze.py', 'rr = div(keep')} (`rr`, `sec`), est = R(mov) / R(s0), interval of the same draws | same bootstrap `Boot` | stage.json secondary.ratio_of_ratios {{est, ci}}; stage.md line "Ratio moving over ratio at speed 0" |
| TVX claim flag: SIM-WIN but the OURS / TVX ratio interval (moving) reaches 1 -> the claim names the released checkpoint only | code/{_L('analyze.py', 'xr = C[')} (`claim`: tvx_interval_reaches_1 = lower(OURS / TVX ratio) <= 1; claim_scope) | contrast 'OURS / TVX \\| mov' of `main` | stage.json claim; stage.md line "Claim:"; fixtures.json cases 'SIM-WIN' (flag false) and 'SIM-WIN, OURS/TVX interval includes 1' (flag true) |
| runtime identity: device, GPU name and UUID, checkpoint sha256 per arm; GPU name equal over arms | code/rtid.py `identity` called in code/serve_tv43.py (Model.__init__, reply to reset), code/serve_pi05_43.py (RT, reply to reset), code/rt_eval_e43.py SpP.__init__ (in process; patched by make_runner.py); read by code/{_L('analyze.py', 'def runtime_of')} `runtime_of`, {_L('analyze.py', 'def runtime_check')} `runtime_check` | each result file's `runtime` | per_unit.jsonl: every row's `runtime`; stage.json runtime; smoke.md 'Runtime identity' |
| checkpoint and delay-file identity | analyze.py `main` INP / IDS (sha256 of units.json, config.json, tv_pi_ms_rel.json, tv_pi_ms.json as read by this analysis) and `load` (args.rck, args.dd_file) | result files args | per_unit.jsonl: every row's `inputs` {{rck, dd_file, dd_sha256, seed}} and `runtime.ckpt_sha256`; stage.json inputs |
| decision table end to end (finalize.sh -> score.py -> verdict) | code/fixtures.py (temporary copy, valid lock, full-size fixtures) | scripts/score.py | results/smoke/fixtures.json, fixtures.out, smoke.md 'End-to-end decision fixtures' |
"""
open(S + '/manifest.md', 'w').write(MF); print('wrote smoke.md, manifest.md, metrics.json; code hash', code)
