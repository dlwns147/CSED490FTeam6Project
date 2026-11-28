# Executable launch checklist (LOOP.md §3): checks a job list, smokes it through the batch's own xargs wrapper, and only then launches.
#   python launch.py NAME [--base OTHER.jobs] [--smoke N] [--after FILE.done] [--P 48] [--note "Q19: ..."] [--dry]
# NAME.jobs must exist in /SSD/dl_imp_vla/rt. Writes NAME.sh, NAME.preflight (the check log), starts NAME.sh with nohup, prints a `date` stamp.
import sys,os,shlex,json,glob,subprocess,argparse,random
RT='/SSD/dl_imp_vla/rt'; SCENE={1000:0,2000:5,3000:10,4000:15}
WRAP='RUN=\'/SSD/dl_imp_vla/rt_run.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1\''
a=argparse.ArgumentParser(); a.add_argument('name'); a.add_argument('--base'); a.add_argument('--smoke',type=int,default=1); a.add_argument('--after',default='')
a.add_argument('--P',type=int,default=48); a.add_argument('--note',default=''); a.add_argument('--dry',action='store_true'); a.add_argument('--exp',action='store_true'); a.add_argument('--priority',default=''); A=a.parse_args()
if A.exp: WRAP=WRAP.replace('rt_run.sh','rt_run_exp.sh')  # --exp: run rt_eval_exp.py (experimental flags)
os.chdir(RT); LOG=[]; bad=[]
def say(*s): m=' '.join(str(x) for x in s); print(m,flush=True); LOG.append(m)
def parse(line):  # argparse semantics: the last value of a flag wins
    t=shlex.split(line); d={}; i=0
    while i<len(t):
        if t[i].startswith('--'):
            v=t[i+1] if i+1<len(t) and not t[i+1].startswith('--') else True; d[t[i][2:]]=v; i+=2 if v is not True else 1
        else: i+=1
    return d,t
L=[l.strip() for l in open(f'{A.name}.jobs') if l.strip()]; say('jobs',len(L))
# 1. structure: --out last, scene table, output dirs, unique outputs
outs=set()
for k,l in enumerate(L):
    d,t=parse(l)
    if t[-2]!='--out': bad.append(f'line {k+1}: --out is not the last argument (log name breaks)')
    sd=int(d.get('seed',0)); i0=int(d.get('init0',0))
    if sd in SCENE and 'vset' not in d and i0!=SCENE[sd]: bad.append(f'line {k+1}: scene seed {sd} with --init0 {i0} (table says {SCENE[sd]})')
    if d['out'] in outs: bad.append(f'line {k+1}: duplicate output {d["out"]}')
    if d.get('mode','async')=='async' and int(d.get('d',0))>=int(d.get('H',16)) and d.get('policy','global') in ('sp','global'): bad.append(f'line {k+1}: async with delay {d.get("d")} >= plan horizon 16 executes nothing (g90, g124)')
    outs.add(d['out']); os.makedirs(os.path.dirname(d['out']),exist_ok=True)
    if 'rec' in d: os.makedirs(os.path.dirname(d['rec']),exist_ok=True)
say('structure:', 'OK' if not bad else f'{len(bad)} problems')
# 1b. automated checks (LOOP §4c.7): remote-policy servers must be listening (unless the batch waits on --after); GPU jobs spread per policy type
import socket,collections
ports=sorted({int(parse(l)[0]['rport']) for l in L if parse(l)[0].get('policy')=='remote'})
down=[p_ for p_ in ports if socket.socket().connect_ex(('127.0.0.1',p_))!=0]
if down and not A.after: bad.append(f'remote-policy servers not listening on ports {down}')
elif down: say('warning: servers down now on',down,'(batch waits on',A.after,'- make sure they are up by then)')
spread=collections.Counter((parse(l)[0].get('policy'),parse(l)[0].get('dev')) for l in L if str(parse(l)[0].get('dev','cpu')).startswith('cuda'))
for pol in {k[0] for k in spread}:
    c={k[1]:v for k,v in spread.items() if k[0]==pol}
    if len(c)==1 and sum(c.values())>8: bad.append(f'all {sum(c.values())} {pol} jobs on one device {list(c)[0]}')
nrun=int(subprocess.run(['bash','-c','pgrep -fc "rt_eval(_exp)?\\.py"'],capture_output=True,text=True).stdout.strip() or 0); budget=os.cpu_count()-4
if A.priority: say('PRIORITY launch over the CPU budget:',A.priority)
elif not A.after and nrun+A.P>budget: bad.append(f'CPU budget (LOOP 4d.1): {nrun} simulation jobs running + P {A.P} > {budget}; lower --P or chain with --after')
say(f'CPU budget: {nrun} running + P {A.P} vs. {budget}', '(chained, checked at start only)' if A.after else '')
say('servers / GPU spread:', 'OK' if not [b for b in bad if 'servers' in b or 'device' in b] else 'problems')
# 2. diff the first job against its baseline line (same task, scene seed, belt, speed)
if A.base:
    d0,_=parse(L[0]); key=lambda d:(d.get('task'),d.get('seed'),d.get('belt'),d.get('v'),d.get('suite','libero_spatial'))
    B=[parse(l)[0] for l in open(A.base) if l.strip()]; m=[b for b in B if key(b)==key(d0)]
    if not m: say('baseline: no line with the same task/scene/belt/speed in',A.base)
    else:
        b=m[0]; diff={k:(d0.get(k),b.get(k)) for k in set(d0)|set(b) if d0.get(k)!=b.get(k) and k not in ('out','dev','rec')}
        say('differs from baseline:',diff)
# 3. smoke N jobs spread over the list, 1 episode each, through the same wrapper, all at once
if A.smoke>0 and not bad:
    random.seed(0); pick=sorted(random.sample(range(len(L)),min(A.smoke,len(L)))); SD=f'{RT}/{A.name}_smoke'; os.makedirs(SD,exist_ok=True); S=[]
    for k in pick:
        d,t=parse(L[k]); o=os.path.basename(d['out']); l=L[k].replace(d['out'],f'{SD}/{o}')
        if 'rec' in d: l=l.replace(d['rec'],f'{SD}/'+os.path.basename(d['rec']))
        if 'eps' in d: l=l.replace(f'--eps {d["eps"]}','--eps 1')
        S.append((l,f'{SD}/{o}'))
    open(f'{A.name}_smoke.jobs','w').write('\n'.join(l for l,_ in S)+'\n')
    say(f'smoke: {len(S)} jobs at once ...')
    subprocess.run(['bash','-c',f'{WRAP}; xargs -P {len(S)} -L 1 sh -c "$RUN" _ < {A.name}_smoke.jobs'])
    for l,o in S:
        lg=o[:-4]+'log'; tb=os.path.exists(lg) and 'Traceback' in open(lg,errors='ignore').read()
        if tb or not os.path.exists(o): bad.append(f'smoke failed: {o} ({"Traceback" if tb else "no JSON"}; see {lg})'); continue
        J=json.load(open(o)); ar=J.get('args',{}); want,_=parse(l)
        mism={k:(v,ar.get(k)) for k,v in want.items() if k in ar and k not in ('out','eps','rec') and str(ar.get(k))!=str(v) and not (isinstance(ar.get(k),(int,float)) and float(ar.get(k))==float(v))}
        if mism: bad.append(f'smoke {os.path.basename(o)}: JSON args differ {mism}')
        if all(r.get('acts',1)==0 for r in J.get('rows',[])): bad.append(f'smoke {os.path.basename(o)}: no action was ever executed (acts = 0): the policy never planned (2026-11-22 04:41 incident)')
    say('smoke:', 'OK' if not [b for b in bad if b.startswith('smoke')] else 'FAILED')
for b in bad: say('  -',b)
stamp=subprocess.check_output(['date','-u','+%Y-%m-%d %H:%M UTC']).decode().strip()
open(f'{A.name}.preflight','w').write(f'{stamp}\n'+'\n'.join(LOG)+'\n')
if bad: say('NOT LAUNCHED'); sys.exit(1)
sh=['#!/bin/bash',f'# {A.note or A.name} (written by launch.py {stamp})',f'cd {RT}']
if A.after: sh.append(f'until [ -f {A.after} ]; do sleep 60; done')
if not A.priority: sh.append(f'until [ $(pgrep -fc "rt_eval(_exp)?\\.py") -le {max(budget-A.P,0)} ]; do sleep 60; done  # budget wait (LOOP 4d.1): start only when running jobs + P fit the CPU budget')
sh+=[WRAP,f'xargs -P {A.P} -L 1 sh -c "$RUN" _ < {A.name}.jobs',f'date > {A.name}.done']
SHF=f'{A.name}.dry.sh' if A.dry else f'{A.name}.sh'  # --dry never rewrites a launched NAME.sh (bash reads a running script by offset)
open(SHF,'w').write('\n'.join(sh)+'\n'); os.chmod(SHF,0o755)
if A.dry: say('dry run: not launched', stamp); sys.exit(0)
if os.path.exists(f'{A.name}.done'): os.remove(f'{A.name}.done')
subprocess.Popen(['nohup',f'./{A.name}.sh'],stdout=open(f'{A.name}.out','w'),stderr=subprocess.STDOUT,start_new_session=True)
say('LAUNCHED', A.name, 'at', stamp, f'(after {A.after})' if A.after else '')
