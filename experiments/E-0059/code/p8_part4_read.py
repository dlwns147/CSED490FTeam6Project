# E-0059 p8 part 4 reader: results/probes/p8/out (chain 1: old-server requests, ours c15 / c95 with harness v1, rival c15 / c95, part 3 rival) and out2 (chain 2: new-server requests + host comparison, ours c15 with harness v2). Run from the project root.
import json,os,math,hashlib,sys,numpy as np,collections
sys.path.insert(0,'experiments/E-0059/code'); import noise_rule as NR
P='experiments/E-0059/results/probes/p8/'; O1=P+'out/'; O2=P+'out2/'; L=[]; pr=lambda *a: L.append(' '.join(str(x) for x in a)); res={}
def ld(f): return json.load(open(f)) if os.path.exists(f) else None
pre=open(O1+'pi_preflight.txt').read(); pr('## Pi before: nothing running'); pr('- preflight (chain 1): uptime/load, processes matching hailo-venv / npu_server / pi_policy / pi_turbovla / python: '+('none listed' if 'hailo-venv' not in pre.split('\n',2)[1]+pre.split('\n',2)[2][:200] else 'SOMETHING LISTED'),'; load line:',pre.split('\n')[0].strip()[-40:])
bef=open(O1+'pi_list_before.txt').read().split('\n'); aft=open(O1+'pi_list_after.txt').read().split('\n'); import difflib
dif=[l for l in difflib.unified_diff(bef,aft,lineterm='',n=0) if l[:1] in '+-' and l[:3] not in('+++','---') and ' .\n' not in l+'\n' and not l.rstrip().endswith(' ..') and not l.rstrip().endswith(' .')]
pr('- listing of ~/llm_cost, vla_rt, hefs before vs after chain 1 (sizes, mtimes), lines that differ apart from the two directory entries `.` and `..`:',dif if dif else 'none')
def lstdiff(a,b): 
    A=[l for l in open(a).read().split('\n') if not (l.rstrip().endswith(' .') or l.rstrip().endswith(' ..'))]; B=[l for l in open(b).read().split('\n') if not (l.rstrip().endswith(' .') or l.rstrip().endswith(' ..'))]
    return [l for l in difflib.unified_diff(A,B,lineterm='',n=0) if l[:1] in '+-' and l[:3] not in('+++','---')]
pr('- same for chain 2 (new-server requests + ours c15 with harness v2):',lstdiff(O2+'pi_list_before.txt',O2+'pi_list_after.txt')); pr('- and the whole session, chain 1 before -> chain 2 after:',lstdiff(O1+'pi_list_before.txt',O2+'pi_list_after.txt'),'(hailort.log is the chip runtime\'s own log in ~/llm_cost; it grows whenever the chip server runs and is not ours to delete)')
for nm in ('pi_state_before','pi_state_after_old','pi_state_before_eps','pi_state_after_ours_c15','pi_state_after_ours_c95','pi_state_before_riv','pi_state_after_riv_c15','pi_state_after_riv_c95'):
    t=open(O1+nm+'.txt').read().split('\n'); pr(f'- Pi state {nm}: governor {t[0].split()[1]}, cur kHz cpu0 {t[0].split()[3]} (min {t[0].split()[5]} max {t[0].split()[7]}), {t[4]}, {t[5]}, {t[6]}')
# --- hashes
exp={'t2_ours_para_t_pi_full_530.pt':'45a3bad9a6df0b69a36825f4c273a9af93e36d914264ebe435877514460d2747','pi_policy_server_p7.py':hashlib.sha256(open('experiments/E-0059/code/pi_policy_server_p7.py','rb').read()).hexdigest(),'noise_rule.py':hashlib.sha256(open('experiments/E-0059/code/noise_rule.py','rb').read()).hexdigest()}
pr('\n## What the chain loaded (sha256 on the Pi against the local file)')
ph={l.split()[1].split('/')[-1]:l.split()[0] for l in open(O1+'pi_new_hashes.txt') if len(l.split())==2}
for k,v in exp.items(): pr(f'- {k}: Pi {ph.get(k,"?")[:16]}, local {v[:16]}, equal: {ph.get(k)==v}')
pl=open(O1+'pi_loaded_ours.txt').read(); pr('- running processes at the ours stage:',[l for l in pl.split('\n') if l.startswith('PID')]); pr('- chip file x4dn3.hef',[l.split()[0][:16] for l in pl.split('\n') if 'x4dn3.hef' in l],'(p5 preflight: e68560fc…); npu_server.py',[l.split()[0][:16] for l in pl.split('\n') if l.endswith('npu_server.py')])
pr('- rival stage:',[l[:150] for l in open(O1+'pi_loaded_rival.txt').read().split('\n') if l.strip()])
# --- ours episodes
def ep(path):
    r=json.load(open(path))['rows'][0]; return r
def eprow(tag,path,task):
    r=ep(path); p=r['p8']; dd=r['dd']; pr(f'- {tag}: ok {r["ok"]}, ticks {r["t"]}, acts {r["acts"]}, holds {r["holds"]}, decisions {r["ninf"]}, first-success tick {p["t_first_success"]}, hold_terminal {p["hold_terminal"]}, score14 {p["score14"]}, score280 {p["score280"]}, hit cap {p["hit_action_cap"]}, aborted {p["aborted"]}, waits before loop {p["env_steps_before_loop"]}, env step at success {p["env_step_at_success"]}, pre-reset flag {p["pre_reset_flag"]}, harness {p["tag"]}; delays (ticks): {dict(sorted(collections.Counter(dd).items()))}; episode wall {r["p7"]["episode_wall_s"]:.1f} s')
    return r
pr('\n## Episodes on the Pi (every picture drawn, used cells 15 and 95)')
E={}
for tag,f,t in (('ours c15 (chain 1, harness v1)',O1+'ours_c15.json',15),('ours c95 (chain 1, v1)',O1+'ours_c95.json',95),('ours c15 (chain 2, harness v2)',O2+'ours_c15.json',15),('rival c15 (chain 1, v1)',O1+'riv_c15.json',15),('rival c95 (chain 1, v1)',O1+'riv_c95.json',95)):
    if os.path.exists(f): E[tag]=(eprow(tag,f,t),t)
# --- seeds, positions, clock, arrivals, delays (ours)
pr('\n## Ours: seed, position, clock frequency, arrival log, delays')
srv1=[json.loads(l) for l in open(O1+'srv_p8.jsonl')]
def audit(tag,r,task,srvlog):
    s=r['p7']['srv']; seed=NR.cell_seed(task,0,5000); n=len(s)
    ok_seed=all(x['x7'][2]==seed for x in s); ok_pos=[x['x7'][3] for x in s]==list(range(n)); khz=[x['x7'][1] for x in s]
    mono=all(s[i]['x7'][0]<s[i+1]['x7'][0] for i in range(n-1)); inside=all(x['t_send']<=x['x7'][0]<=x['t_recv'] for x in s)   # same host clock? (Pi vs container clocks differ: report separately)
    pm=r['p5']['pi_ms']; dd=r['dd']; calc=[max(1,math.ceil((m[0]+m[2])/50)) for m in pm]; calc2=[max(1,math.ceil(m[3]/50)) for m in pm]
    pr(f'- {tag}: decisions {n}; echoed seed equals cell seed {seed}: {ok_seed}; positions are 0..{n-1} in order: {ok_pos}; arrival times strictly increasing: {mono}; clock kHz per decision {dict(collections.Counter(khz))}')
    ca=collections.defaultdict(list)
    for k,m,d in zip(khz,pm,dd): ca[k].append((m[0]+m[2],d))
    for k,v in sorted(ca.items()): pr(f'  - at {k//1000} MHz: n {len(v)}, encode-now + head mean {np.mean([a for a,_ in v]):.1f} ms, share of 2-tick delays {np.mean([b==2 for _,b in v]):.2f}')
    pr(f'  - delay recorded = ceil((encode-now + head)/50 ms) in {sum(a==b for a,b in zip(dd,calc))} of {n}; = ceil(wall plan()/50) in {sum(a==b for a,b in zip(dd,calc2))} of {n}')
    return dict(n=n,seed=ok_seed,pos=ok_pos,mono=mono,khz=dict(collections.Counter(khz)))
for tag in E:
    if tag.startswith('ours c15 (chain 1') : res[tag]=audit(tag,E[tag][0],15,srv1)
    if tag.startswith('ours c95'): res[tag]=audit(tag,E[tag][0],95,srv1)
    if tag.startswith('ours c15 (chain 2'): res[tag]=audit(tag,E[tag][0],15,None)
nsrv=len(srv1); pr(f'- Pi server log (chain 1, new server): {nsrv} lines = 40 stored requests (part 4) + decisions of the two episodes ({sum(len(E[t][0]["p7"]["srv"]) for t in E if t.startswith("ours") and "chain 1" in t or t.startswith("ours c95"))}); seeds in the log {dict(collections.Counter(x["seed"] for x in srv1))}; log arrival times increasing {all(srv1[i]["t_arrival"]<srv1[i+1]["t_arrival"] for i in range(nsrv-1))}')
# archived delays for the same cells (recorded g379)
arch=json.load(open('experiments/E-0059/results/probes/inputs/p3_ext_g359_g379.json'))
for t in (15,95):
    a=arch[f'g379:{t}']['dd']; pr(f'- recorded board run g379 cell {t}: delays {dict(sorted(collections.Counter(a).items()))}, ticks {arch[f"g379:{t}"]["t"]}, ok {arch[f"g379:{t}"]["ok"]}')
for t in (15,95):
    a=arch[f'g359:{t}']; pr(f'- recorded board run g359 (rival) cell {t}: ok {a["ok"]}, t_ok {a["t_ok"]}, ticks {a["t"]}, delays {dict(sorted(collections.Counter(a["dd"]).items()))}')
# --- old vs new server on the same stored requests
old=ld(O1+'part4_old.json'); new=ld(O2+'part4_new.json'); pr('\n## Old server against the new one on the same 40 stored requests (real chip)')
if old and new:
    eq=[bool(np.array_equal(np.array(a['chunk'],np.float32),np.array(b['chunk'],np.float32))) for a,b in zip(old['rows'],new['rows'])]; md=[float(np.abs(np.array(a['chunk'])-np.array(b['chunk'])).max()) for a,b in zip(old['rows'],new['rows'])]
    pr(f'- chunks bit-equal old vs new: {sum(eq)} of 40 (seed 0, position k = the old server\'s k-th block); largest abs difference {max(md):.3g}')
    for nm,ix in (('encode now',0),('encode previous',1),('head',2)):
        a=[x['ms'][ix] for x in old['rows']]; b=[x['ms'][ix] for x in new['rows']]; pr(f'- {nm} ms: old median {np.median(a):.2f} (mean {np.mean(a):.2f}), new median {np.median(b):.2f} (mean {np.mean(b):.2f}); paired difference median {np.median(np.array(b)-np.array(a)):.2f}')
    a=[x['ms'][0]+x['ms'][2] for x in old['rows']]; b=[x['ms'][0]+x['ms'][2] for x in new['rows']]; pr(f'- encode-now + head (the delay is ceil of this / 50): old {np.mean(a):.2f} ms, new {np.mean(b):.2f}; paired difference mean {np.mean(np.array(b)-np.array(a)):.2f} (sd {np.std(np.array(b)-np.array(a)):.2f}); share over 50 ms: old {np.mean(np.array(a)>50):.2f}, new {np.mean(np.array(b)>50):.2f}')
    a=[x['wall_ms'] for x in old['rows']]; b=[x['wall_ms'] for x in new['rows']]; pr(f'- wall time per request at the client (through the tunnel): old median {np.median(a):.1f} ms, new {np.median(b):.1f}; new clock kHz {dict(collections.Counter(x["extra"]["khz"] for x in new["rows"]))}')
    h=new.get('host'); 
    if h: pr(f'- new server chunk against the host torch head with the same noise block and the chip features (normalised units, chunk scale {np.mean([x["scale"] for x in h]):.3f}): max abs {max(x["pi_vs_host_chipfeat_max"] for x in h):.2e}, mean of means {np.mean([x["pi_vs_host_chipfeat_mean"] for x in h]):.2e} (p5 part 3, old server, fp32 features: see p5)')
    res['old_new']=dict(bit_equal=sum(eq),max_diff=max(md))
else: pr('- (chain 2 output not available)')
# --- rival
pr('\n## Rival on the Pi'); d=ld(O1+'part3_rival.json'); pr(f'- Pi onnx decision graph on the 20 stored inputs against the host fp32 graph: max abs {d["max_abs"]:.2e}, mean {d["mean_abs"]:.2e}, within 1e-3: {d["within_tol"]} of {d["n"]} (chunk scale {d["ref_abs_mean"]:.3f}); Pi onnx ms mean {np.mean(d["pi_ms"]):.0f}')
for t in (15,95):
    r=ep(O1+f'riv_c{t}.json'); pm=r['p5']['pi_ms'] if r['p5'].get('pi_ms') else None; pr(f'- rival c{t}: delays {dict(sorted(collections.Counter(r["dd"]).items()))}; Pi ms mean {np.mean([x if not isinstance(x,list) else x[0] for x in pm]):.0f}' if pm else f'- rival c{t}: delays {dict(sorted(collections.Counter(r["dd"]).items()))}')
tm=[l.split() for l in open(O1+'times.txt')]; pr('\n## Time: episodes (seconds, wall incl. start-up) '+str({l[0]:round(float(l[3])-float(l[2]),1) for l in tm})); mk=[l.split() for l in open(O1+'marks.txt')]; pr(f'- chain 1 wall {float(mk[-1][1])-float(mk[0][1]):.0f} s from mark {mk[0][0]} to {mk[-1][0]}')
open(P+'part4.md','w').write('\n'.join(L)); json.dump(res,open(P+'part4.json','w'),default=str,indent=1); print('\n'.join(L))
