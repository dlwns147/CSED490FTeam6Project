# E-0059 p9 part 4 DRY RUN ONLY: writes a fabricated harness-format episode file (no simulator, no policy, no Pi) so the chain's collection, block check and analyzer can be tested. Rows are labelled stub=true.
# usage: p9_dry_episode.py ARM TASK INIT OUT.json STUB_SRV.jsonl ATTEMPT   (env DRY_BLOCK; DRY_FAIL="block:attempt[:kind]" breaks one ours episode of that block attempt: kind abort (default) | seed | hash)
import sys,json,os,hashlib
arm,task,init,out,srv,att=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5],int(sys.argv[6]); B=int(os.environ.get('DRY_BLOCK','0'))
M=json.load(open('experiments/E-0059/results/panel210_manifest.json'))['cells'][f'{task}:{init}']; E=8 if arm=='ours' else 12; d=2 if arm=='ours' else 24
h=int(hashlib.sha256(f'{task}:{init}'.encode()).hexdigest()[:6],16); ok=(h%5!=0) if arm=='ours' else (h%3!=0); t_ok=(60+h%200) if arm=='ours' else (250+h%500)
ticks=t_ok if ok else 282; acts=int(ticks*(0.97 if arm=='ours' else 0.4)) if ok else 280; acts=min(acts,280); nd=-(-acts//E); seed=5000*10**6+task*100+init
fail=os.environ.get('DRY_FAIL','').split(':'); broken=len(fail)>=2 and int(fail[0])==B and int(fail[1])==att and arm=='ours' and task==int(os.environ.get('DRY_FAIL_TASK') or task)
kind=fail[2] if len(fail)>2 else 'abort'; sha0=M['pix_sha']
if broken and kind=='hash': sha0='0'*64
dec=[dict(t=i*E,wall=1.8e9+i*(4.2 if arm=='ours' else 8.0)) for i in range(nd)]
x7=[[1.8e9+i*4.2,1500000,seed+(1 if broken and kind=='seed' and i==2 else 0),i] for i in range(nd)] if arm=='ours' else None
row=dict(ok=bool(ok),t_ok=(ticks if ok else None),t=ticks,acts=acts,holds=ticks-acts,dd=[1]*nd,p8=dict(tag='stub',t_first_success=(ticks if ok else None),acts_at_success=(acts if ok else None),holds_at_success=ticks-acts,hold_terminal=False,env_step_at_success=(ticks if ok else None),ticks=ticks,acts=acts,aborted=bool(broken and kind=='abort'),env_steps_before_loop=0),
    p7=dict(pic_hash={'0':sha0},decisions=dec,srv=[dict(x7=x) for x in x7] if x7 else None,episode_wall_s=60.0),stub=True)
json.dump(dict(args=dict(task=task,init0=init,seed=5000,stub=True),rows=[row]),open(out,'w'))
if arm=='ours':
    with open(srv,'a') as f:
        for i in range(nd): f.write(json.dumps(dict(seed=seed,pos=i,stub=True))+'\n')
print('dry episode',arm,task,init,'ok' if ok else 'cap','ticks',ticks)
