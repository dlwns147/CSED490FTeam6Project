# E-0059 p7 part 2: read the 420 fresh-process resets (results/probes/p7/reset_a: one per cell and arm, MuJoCo 3.8.1, ten waits, seed 5000), write results/panel210_manifest.json and the summary.
import json,os,sys,hashlib,numpy as np,collections
E='experiments/E-0059/results/'; P=E+'probes/'; D=P+'p7/reset_a/'; c=json.load(open(E+'cells_d1.json'))['panel210']; sha=lambda b:hashlib.sha256(b).hexdigest()
L=json.load(open(P+'inputs/langs.json')); p3=({(r['task'],r['init']):r for r in map(json.loads,open(P+'p3/reset_all.jsonl'))}); p4=json.load(open(P+'p4/part2b_rows.json')); p4=({(r['task'],r['init']):r for r in p4 if r['list']=='panel210'})
settle={}
for f in ('settle_ours_0.json','settle_ours_1.json'): settle.update(json.load(open(P+'p4/'+f))['units'])
NAMES=set(json.load(open(P+'p7/names530.json'))) if os.path.exists(P+'p7/names530.json') else set()
man={}; miss=[]; rows=[]
for x in c:
    t,i=x['task'],x['init']; R={}
    for a in ('ours','rival'):
        f=D+f'{a}_t{t}_i{i}.json'
        if not os.path.exists(f): miss.append((a,t,i)); continue
        R[a]=json.load(open(f))
    if len(R)<2: continue
    o,r=R['ours']['state'],R['rival']['state']
    eq=dict(qpos=o['qpos_sha']==r['qpos_sha'],qvel=o['qvel_sha']==r['qvel_sha'],robot_arm=o['arm']==r['arm'],gripper=o['gripper']==r['gripper'],objects=o['objects']==r['objects'],pictures=R['ours']['pix_sha']==R['rival']['pix_sha'],desc=R['ours']['desc']==R['rival']['desc'],seed=R['ours']['seed']==R['rival']['seed']==5000,init_state_id=R['ours']['init_state_id']==R['rival']['init_state_id'])
    state_sha=sha(json.dumps([o['qpos_sha'],o['qvel_sha'],o['objects'],o['arm'],o['gripper']],sort_keys=True).encode())
    FIX={'wooden_cabinet_1','flat_stove_1'}; vec=np.concatenate([np.array(o['arm']+o['gripper'],float)]+[np.array(v[:3],float) for k,v in sorted(o['objects'].items()) if k not in FIX]); p3v=p3.get((t,i)); p3match=(sha(np.round(vec,6).tobytes())[:16]==p3v['vec_sha']) if p3v else None
    s4=settle.get(f'{t}:{i}'); d4=None
    dobj={}
    if s4: dobj={k:float(np.abs(np.array(v[:3])-np.array(s4['p1'][k][:3])).max()) for k,v in o['objects'].items() if k in s4['p1']}; d4=max(dobj.values())
    r4=p4.get((t,i)); shift=(r4['maxd']/100.0 if r4 else None)   # p4 stores cm
    desc=R['ours']['desc']; man[f'{t}:{i}']=dict(task=t,init=i,family=x['family'],base=x['base'],slot=x['slot'],state_sha=state_sha,qpos_sha=o['qpos_sha'],qvel_sha=o['qvel_sha'],pix_sha=R['ours']['pix_sha'],desc=desc,desc_equals_langs_json=desc==L[str(t)],desc_in_530_table=(desc in NAMES) if NAMES else None,
        equal_between_arms=eq,all_equal=all(eq.values()),max_abs_qvel=o['max_abs_qvel'],n_objects=len(o['objects']),objects=sorted(o['objects']),max_shift_vs_release_stack_m=shift,shifted_over_1cm=bool(shift is not None and shift>0.01),shifted_object=(r4['obj'] if r4 and shift>0.01 else None),
        flags=dict(on_the_ramekin=x['base']=='on_the_ramekin',p4_listed_shifted=bool(shift is not None and shift>0.01),objects_family=x['family']=='Objec'),p3_reset_all_vec_sha_equal=p3match,vs_p4_settle_ours_max_obj_pos_diff_m=d4,vs_p4_settle_worst_object=(max(dobj,key=dobj.get) if dobj else None),init_state_id_after_reset=R['ours']['init_state_id'],reset_s=dict(ours=R['ours']['reset_s'],rival=R['rival']['reset_s']),mujoco=R['ours']['mujoco'])
M=list(man.values()); S=dict(cells_with_both_resets=len(M),missing=miss[:6],n_missing=len(miss),all_equal_between_arms=sum(m['all_equal'] for m in M),
  by_component={k:sum(m['equal_between_arms'][k] for m in M) for k in ('qpos','qvel','robot_arm','gripper','objects','pictures','desc','seed','init_state_id')},
  mujoco=sorted({m['mujoco'] for m in M}),p3_vec_sha_equal=sum(bool(m['p3_reset_all_vec_sha_equal']) for m in M),p3_vec_sha_compared=sum(m['p3_reset_all_vec_sha_equal'] is not None for m in M),
  vs_p4_settle_max_obj_pos_diff_m=dict(max=max(m['vs_p4_settle_ours_max_obj_pos_diff_m'] or 0 for m in M),n_over_1e_4=sum((m['vs_p4_settle_ours_max_obj_pos_diff_m'] or 0)>1e-4 for m in M)),
  vs_p4_settle_over_1e_4_by_object=dict(collections.Counter(m['vs_p4_settle_worst_object'] for m in M if (m['vs_p4_settle_ours_max_obj_pos_diff_m'] or 0)>1e-4)),vs_p4_settle_over_1e_4_cells=sorted(f"{m['task']}:{m['init']} {m['vs_p4_settle_worst_object']} {1000*m['vs_p4_settle_ours_max_obj_pos_diff_m']:.1f} mm" for m in M if (m['vs_p4_settle_ours_max_obj_pos_diff_m'] or 0)>1e-4),shifted_over_1cm=dict(n=sum(m['shifted_over_1cm'] for m in M),cells=sorted(f"{m['task']}:{m['init']}" for m in M if m['shifted_over_1cm']),on_the_ramekin_cells=sum(m['flags']['on_the_ramekin'] for m in M),ramekin_all_listed=all(m['shifted_over_1cm'] for m in M if m['flags']['on_the_ramekin']),other_listed=[f"{m['task']}:{m['init']} {m['shifted_object']} {100*m['max_shift_vs_release_stack_m']:.2f} cm" for m in M if m['shifted_over_1cm'] and not m['flags']['on_the_ramekin']]),
  desc_equals_langs_json=sum(m['desc_equals_langs_json'] for m in M),desc_in_530_table=sum(bool(m['desc_in_530_table']) for m in M),distinct_state_sha=len({m['state_sha'] for m in M}),max_abs_qvel_over_cells=max(m['max_abs_qvel'] for m in M),
  by_family={f:dict(n=sum(m['family']==f for m in M),equal=sum(m['family']==f and m['all_equal'] for m in M)) for f in sorted({m['family'] for m in M})},reset_s=dict(mean=float(np.mean([m['reset_s']['ours'] for m in M])),max=float(max(m['reset_s']['ours'] for m in M))))
json.dump(dict(summary=S,cells=man,cells_file_sha256=hashlib.sha256(open(E+'cells_d1.json','rb').read()).hexdigest(),note='state_sha = sha256 of (qpos sha, qvel sha, every object pose, arm joints, gripper joints) of the settled start; each cell reset in a fresh process once with each arm\'s runner arguments (rt_eval_p7.py --reset_only 1)'),open(E+'panel210_manifest.json','w'),indent=1)
print(json.dumps(S,indent=1))
