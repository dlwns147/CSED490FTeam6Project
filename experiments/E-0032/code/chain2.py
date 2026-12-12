# E-0032 stage-S chain driver v2 (chain.py is superseded and must not run: wrong end-file names, unfixed Slurm pool.sh). Differences: ssh with ControlPath=none + retries; waits on pool_g09b.end / base_eval.end / slurmf; Slurm via pool_sl.sh --exclude=n40; <=8 clients per 4 GPUs; pull + analyze at the end.
# (original header) E-0032 stage-S chain driver (login node, started with kit bg). Steps: wait collection -> merge pools on gs09 -> recovery plan -> recovery replays (gs09 + Slurm) -> arm sets -> train C,R -> eval C,R.
# Every launched job gets its jobs.jsonl lines (rule 4-6). State: results/chain_state.json; a failed step writes results/chain_FAILED.md and stops.
import subprocess,json,time,os,sys,shlex
P='/login2-data/leesangjun/SJ/POSTECH/dl_imp/project'; E=P+'/experiments/E-0032'; W='/SSD/dl_imp_vla/work/E-0032'; SS='/data-store1/leesangjun/dl_imp_vla/ssd/dl_imp_vla/work/E-0032'
PY='/opt/conda/bin/python'; os.chdir(P)
SSHS0=0
SSH=['ssh','-o','ControlPath=none','-o','ServerAliveInterval=30','-o','ConnectTimeout=20','gs02-gs09']
SSHS=' '.join(SSH)
def log(*a): print(time.strftime('%H:%M:%S'),*a,flush=True)
def jl(d): open(E+'/jobs.jsonl','a').write(json.dumps(d)+'\n')
def g9(cmd,inp=None,check=True): 
    for k in range(5):
        try: r=subprocess.run(SSH+['docker exec -i dlimp bash -c '+shlex.quote(cmd)],input=inp,capture_output=True,text=True,timeout=1800)
        except subprocess.TimeoutExpired: r=None
        if r is not None and (r.returncode!=255): break
        time.sleep(30)
    if r is None: raise RuntimeError('ssh timeout: '+cmd)
    if check and r.returncode: raise RuntimeError(cmd+'\n'+r.stdout[-500:]+r.stderr[-500:])
    return r.stdout.strip()
def fail(msg): open(E+'/results/chain_FAILED.md','w').write(msg+'\n'); log('FAILED',msg); sys.exit(1)
def g9start(rid,gpus,cmd,note):
    jl(dict(run_id=rid,where='gs09 GPUs '+','.join(map(str,gpus)),gpus=len(gpus),gpu_ids=gpus,gpu_type='?',log=f'{W}/{rid}.log',cmd=cmd,code_rev='uncommitted',status='running'))
    pid=g9(f'bash {W}/code/run_det.sh {rid} {cmd}'); jl(dict(run_id=rid,event='submitted',host='gs09',pid=int(pid),note=note+'; end line in work/E-0032/%s.end on gs09'%rid)); return rid
def g9wait(rid,poll=60):
    while True:
        r=g9(f'cat {W}/{rid}.end 2>/dev/null',check=False)
        if r: jl(json.loads(r)); return json.loads(r)['rc']
        time.sleep(poll)
def g9file(f,poll=60):   # wait for a gs09 .end file by its real name; append its line to jobs.jsonl once
    while True:
        r=g9(f'cat {W}/{f} 2>/dev/null',check=False)
        if r:
            d=json.loads(r.splitlines()[-1]); 
            if not any(json.loads(l).get('run_id')==d.get('run_id') and l.find('"status"')>=0 for l in open(E+'/jobs.jsonl')): jl(d)
            return d.get('rc')
        time.sleep(poll)
def slwait(rid):   # slurm jobs append their own end line to jobs.jsonl
    while True:
        for l in open(E+'/jobs.jsonl'):
            d=json.loads(l)
            if d.get('run_id')==rid and d.get('status') in('done','failed'): return d['rc']
        time.sleep(60)
def slsubmit(rid,gpus,script,args):
    out=subprocess.run(['sbatch','--parsable','--exclude=n40','--mem=160G','--cpus-per-task=16','-p','RTX3090,RTXA5000',f'--gres=gpu:{gpus}','--time=12:00:00','-J','pi_'+rid,'cluster/job.sbatch','bash','-c',
     f's=$(date +%s); echo START $s $(hostname); cd {SS.replace("/data-store1/leesangjun/dl_imp_vla/ssd","/SSD")}; {script}; rc=$?; e=$(date +%s); echo EXIT $rc $e; echo "{{\\"run_id\\": \\"{rid}\\", \\"status\\": \\"$([ $rc = 0 ] && echo done || echo failed)\\", \\"rc\\": $rc, \\"start\\": $s, \\"end\\": $e}}" >> {E.replace("/login2-data/leesangjun","/NAS")}/jobs.jsonl; exit $rc'],capture_output=True,text=True).stdout.strip()
    jl(dict(run_id=rid,where='slurm RTX3090,RTXA5000',gpus=gpus,gpu_ids=[],gpu_type='RTX3090/RTXA5000',log=f'logs/pi_{rid}-{out}.out',cmd=script,code_rev='uncommitted',status='running')); jl(dict(run_id=rid,event='submitted',job_id=out,host='gsai-login-2')); return out
st=json.load(open(E+'/results/chain_state.json')) if os.path.exists(E+'/results/chain_state.json') else {}
def done(k): st[k]=time.time(); json.dump(st,open(E+'/results/chain_state.json','w'))
# 1 wait collection (gs09 pool-g09b, slurm pool-slurmb)
if 'collect' not in st:
    log('wait collection'); r1=g9file('pool_g09b.end'); r2=slwait('E-0032-pool-slurmf'); log('collection rc',r1,r2)
    n=int(g9(f'ls {W}/new/pool/*.json | wc -l',check=False) or 0)+int(subprocess.run(f'ls {SS}/new/pool/*.json | wc -l',shell=True,capture_output=True,text=True).stdout.strip() or 0)
    if n<140: fail(f'collection produced {n}/150 json files (rc {r1},{r2})')
    done('collect')
# 2 merge slurm pool into gs09 and plan recovery
if 'plan' not in st:
    subprocess.run(f'tar cf - -C {SS}/new/pool . | {SSHS} "docker exec -i dlimp tar xf - -C {W}/new/pool"',shell=True,check=True)
    g9(f'mkdir -p {W}/rec_plan; cd {W}; {PY} code/recover_plan.py new/pool rec_plan --tag rec --gpus 0,1,2,3,4,5,6,7 --mod 3 --keep 0,1 --name g09 && {PY} code/recover_plan.py new/pool rec_plan --tag rec --gpus 0,1,2,3 --mod 3 --keep 2 --name slurm')
    os.makedirs(E+'/results/recovery',exist_ok=True)
    for f in ('fails.json','recover_table.md','g09.jobs','slurm.jobs'): open(E+'/results/recovery/'+f,'w').write(g9(f'cat {W}/rec_plan/{f}'))
    open(SS+'/rec_plan.jobs','w').write(open(E+'/results/recovery/slurm.jobs').read()); done('plan')
# 3 recovery replays: gs09 8 GPUs (base eval must be finished) + slurm 4 GPUs
if 'recover' not in st:
    g9file('base_eval.end')
    nrec=sum(1 for _ in open(E+'/results/recovery/g09.jobs'))+sum(1 for _ in open(E+'/results/recovery/slurm.jobs'))
    if nrec==0: fail('no eligible failures: infeasible (zero recovery attempts)')
    g9(f'cp {W}/rec_plan/g09.jobs {W}/rec_g09.jobs')
    a=g9start('E-0032-rec-g09',[0,1,2,3,4,5,6,7],f'bash {W}/code/pool.sh {W}/rec_g09.jobs 0,1,2,3,4,5,6,7 10950 1 16','recovery replays, 2/3 of the eligible failures')
    sj=slsubmit('E-0032-rec-slurm',4,f'bash {W}/pool_sl.sh {W}/rec_plan.jobs 0,1,2,3 10950 1 8','') if os.path.getsize(E+'/results/recovery/slurm.jobs') else None
    r1=g9wait('E-0032-rec-g09'); r2=slwait('E-0032-rec-slurm') if sj else 0; log('recovery rc',r1,r2)
    g9(f'mkdir -p {W}/new/rec'); subprocess.run(f'tar cf - -C {SS}/new/rec . | {SSHS} "docker exec -i dlimp tar xf - -C {W}/new/rec"',shell=True)
    done('recover')
# 4 arm sets
if 'sets' not in st:
    g9(f'cat > {W}/all.jobs',inp=open(E+'/results/all.jobs').read())
    g9(f'cd {W}; {PY} code/build_sets.py new/pool new/rec arms all.jobs')
    open(E+'/results/sets.json','w').write(g9(f'cat {W}/arms/sets.json')); S=json.load(open(E+'/results/sets.json'))
    if S['tasks_with_accepted']<5: fail('infeasible: accepted recovery segments on %d tasks (<5): see results/sets.json'%S['tasks_with_accepted'])
    done('sets')
# 5 train C and R in parallel
if 'train' not in st:
    for arm,gp in (('C',0),('R',1)): g9start(f'E-0032-train-{arm}',[gp],f'bash {W}/code/train_arm.sh {arm} {gp}','8000 iters seed 0')
    r=[g9wait(f'E-0032-train-{a}') for a in 'CR']
    if any(r): fail('training failed rc %s'%r)
    done('train')
# 6 eval C and R on the base-eval cells (same seeds)
if 'eval' not in st:
    for arm,gl in (('C','0,1,2,3'),('R','4,5,6,7')):
        g9(f'cd {W}; {PY} code/gen_jobs.py eval eval_{arm}.jobs --ckpt t2_E32_{arm}.pt --tag {arm} --gpus {gl} --port0 10950')
        g9start(f'E-0032-eval-{arm}',[int(x) for x in gl.split(',')],f'bash {W}/code/pool.sh {W}/eval_{arm}.jobs {gl} 10950 0 8','evaluation of arm '+arm)
    r=[g9wait(f'E-0032-eval-{a}') for a in 'CR']; log('eval rc',r)
    # missing-row rule: re-run each missing cell once with the same seed (base, C, R)
    for arm,gl in (('base','4,5,6,7'),('C','0,1,2,3'),('R','4,5,6,7')):
        src=f'eval_{arm}.jobs' if arm!='base' else 'base.jobs'
        g9(f"cd {W}; : > eval_{arm}_re.jobs; while read l; do o=${{l##*--out }}; [ -s $o ] || echo \"$l\" >> eval_{arm}_re.jobs; done < {src}")
        if g9(f'wc -l < {W}/eval_{arm}_re.jobs')!='0':
            g9start(f'E-0032-eval-{arm}-rerun',[int(x) for x in gl.split(',')],f'bash {W}/code/pool.sh {W}/eval_{arm}_re.jobs {gl} 10950 0 8','missing cells re-run once'); g9wait(f'E-0032-eval-{arm}-rerun')
    done('eval')
if 'pull' not in st:
    r=subprocess.run(['bash',E+'/code/pull_results.sh'],capture_output=True,text=True)
    if r.returncode: fail('pull_results failed: '+r.stderr[-400:])
    r=subprocess.run(['python3',E+'/code/analyze.py',E+'/results/eval'],capture_output=True,text=True,cwd=E)
    open(E+'/results/analyze.out','w').write(r.stdout+r.stderr)
    if r.returncode: fail('analyze failed, see results/analyze.out')
    done('pull')
log('CHAIN DONE')
