# Per-episode time breakdown from E31_PROF jsons. usage: prof_table.py DIR_with_jsons [out.md]
import json,glob,sys,numpy as np
rows=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    d=json.load(open(f)); P=d['prof']; D=d['prof_dec'] or []; r=d['rows'][0]
    srv=np.array([x['srv'] for x in D]) if D and D[0]['srv'] else None
    rows.append(dict(cell=f.split('sc5101_')[-1][:-5],ok=r['ok'],steps=r['t'],ndec=len(D),
      start=P['t_args']-P['t_proc'],build=P['t_env']-P['t_args'],policy_init=P['t_ready']-P['t_env'],reset=P['reset'],
      loop=P['t_loop1']-P['t_loop0'],sim_step=P['step'],pre=P['pre'],plan=P['plan'],
      enc=sum(x['enc_ms'] for x in D)/1e3,rtt=sum(x['rtt_ms'] for x in D)/1e3,npu_now=sum(x['npu_now'] for x in D)/1e3,npu_prev=sum(x['npu_prev'] for x in D)/1e3,head=sum(x['head'] for x in D)/1e3,
      srv_total=(srv[:,2].sum()/1e3 if srv is not None else float('nan')),
      tail=P['t_end']-P['t_loop1'],total=P['t_end']-P['t_proc']))
for r in rows: r['loop_other']=r['loop']-r['sim_step']-r['pre']-r['plan']; r['net_other']=r['rtt']-r['npu_now']-r['npu_prev']-r['head']
K=['start','build','policy_init','reset','loop','sim_step','pre','plan','enc','rtt','npu_now','npu_prev','head','net_other','loop_other','tail','total']
L=['| cell | ok | steps | decisions |'+'|'.join(K)+'|','|'+'---|'*(len(K)+4)]
for r in rows: L.append(f"| {r['cell']} | {r['ok']} | {r['steps']} | {r['ndec']} |"+'|'.join(f"{r[k]:.1f}" for k in K)+'|')
m={k:np.mean([r[k] for r in rows]) for k in K}; L.append('| **mean** | | | |'+'|'.join(f"{m[k]:.1f}" for k in K)+'|')
L.append('\nseconds per episode (one episode per process). start=process start to args parsed (python+torch+mujoco import); build=lerobot import+env make; policy_init=P ctor+socket; reset=env.reset; loop=episode loop; sim_step=env.step (physics+render); pre=preprocess of the 2 obs for the plan; plan=P.plan call = enc (client resize/bytes) + rtt (send, Pi compute, reply); rtt = npu_now+npu_prev+head (Pi, as reported) + net_other; loop_other=rest of the loop (python bookkeeping, trace); tail=json write.')
open(sys.argv[2] if len(sys.argv)>2 else '/dev/stdout','w').write('\n'.join(L)+'\n'); json.dump(rows,open((sys.argv[2] if len(sys.argv)>2 else '/dev/null').replace('.md','.json'),'w')) if len(sys.argv)>2 else None
