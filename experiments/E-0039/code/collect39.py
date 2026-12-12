# E-0039 finalize core. usage (from project root): python experiments/E-0039/code/collect39.py --raw <dir with <tag>/ chain folders> --tags t1,t2,.. --panel <panel json> --res <results dir> [--arms-map ...]
# Reads <raw>/<tag>/<Family>_t<task>_i<init>.json (rows[0]), writes <res>/executions.jsonl, outputs.jsonl, per_unit.jsonl, metrics.json, verdict_record.json (score39.score with the dispatch validity check).
# Chain tag -> (arm, pair): tag ends with <arm>_r<pair> (hef_r1, s_float_r2, ...).
import json,os,sys,argparse,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import score39 as S
import numpy as np
def load_rows(raw,tags,scenes):
    rows=[]; man={}
    for tag in tags:
        m=re.search(r'(hef|float)_r([12])$',tag); arm,pair=m.group(1),int(m.group(2))
        mf=os.path.join(raw,tag,'manifest.txt'); enc=None
        if os.path.exists(mf):
            for l in open(mf):
                if l.startswith('enc '): enc=l.split()[1]
        man[tag]=dict(enc=enc,arm=arm,pair=pair)
        for s in scenes:
            f=os.path.join(raw,tag,f"{s['family']}_t{s['task']}_i{s['init']}.json")
            if not os.path.exists(f): continue
            d=json.load(open(f)); r=d['rows'][0]; tr=r['tr']; last=tr[-1]
            rows.append(dict(family=s['family'],task=s['task'],init=s['init'],base_task=s['base_task'],arm=arm,pair=pair,tag=tag,enc=enc,success=int(bool(r['ok'])),cap=int(bool(r.get('cap'))),
              t=r['t'],t_ok=r['t_ok'],t_lift=r['t_lift'],holds=r['holds'],acts=r['acts'],ninf=r['ninf'],decl=r['decl'],n_dec=len(r['decl']),target=r['target'],first_close=(r['first_close'] or {}).get('t'),
              grip_cmd_last=last[7],held_last=last[9],fingers_last=last[10:12],fin_all=r['fin_all'],rise=r['rise'],poi=r['poi'],seed=d['args']['seed'],reset_seed=d['args']['reset_seed'],init0=d['args']['init0'],d=d['args']['d'],E=d['args']['E'],dauto=d['args']['dauto'],nfe=d['args']['nfe']))
    return rows,man
def finalize(rows,scenes,res,man=None,nb=S.NBOOT):
    os.makedirs(res,exist_ok=True)
    with open(f'{res}/executions.jsonl','w') as f:
        for r in rows: f.write(json.dumps(r)+'\n')
    with open(f'{res}/outputs.jsonl','w') as f:   # per unit and arm: outcome, steps, cap, tick schedule summary, gripper / placement signals (large DECL lists stay in executions.jsonl)
        for r in rows:
            f.write(json.dumps({k:r[k] for k in ('family','task','init','base_task','arm','pair','tag','enc','success','cap','t','t_ok','t_lift','holds','acts','n_dec','first_close','grip_cmd_last','held_last','fingers_last','target','rise','fin_all')})+'\n')
    rec=S.score(rows,scenes,nb=nb,check_dispatch=True); json.dump(rec,open(f'{res}/verdict_record.json','w'),indent=1)
    pu=[]
    if 'V_hat' in rec:
        Y={(r['task'],r['init'],r['arm'],r['pair']):r['success'] for r in rows}
        for s in scenes:
            k=(s['task'],s['init']); D1=Y[k+('hef',1)]-Y[k+('float',1)]; D2=Y[k+('hef',2)]-Y[k+('float',2)]
            by={'family':s['family'],'base_task':s['base_task']}; u=f"{s['family']}_t{s['task']}_i{s['init']}"
            # unit value for V_hat: D1*D2 - mean(D1)*mean(D2), so the group mean over scenes equals V_hat
            pu.append(dict(metric='V_hat',group='hef_minus_float',unit=u,value=D1*D2-rec['mean_D1']*rec['mean_D2'],by=by))
            for a in ('hef','float'): pu.append(dict(metric='success',group=a,unit=u,value=(Y[k+(a,1)]+Y[k+(a,2)])/2,by=by))
    with open(f'{res}/per_unit.jsonl','w') as f:
        for r in pu: f.write(json.dumps(r)+'\n')
    met={k:rec.get(k) for k in ('decision','V_hat','ci95_stratified','ci95_task_cluster_secondary','n_scenes','present_keys','expected_keys','n_missing','n_dispatch_faults','mean_D1','mean_D2','n_both_nonzero','n_both_nonzero_same_sign','n_product_neg','aggregate_hef_minus_float','within_arm_flip_rate','cap_terminations','success')}
    json.dump(met,open(f'{res}/metrics.json','w'),indent=1); return rec
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--raw'); ap.add_argument('--tags'); ap.add_argument('--panel'); ap.add_argument('--res'); ap.add_argument('--nb',type=int,default=S.NBOOT); a=ap.parse_args()
    scenes=json.load(open(a.panel))['scenes']; rows,man=load_rows(a.raw,a.tags.split(','),scenes); rec=finalize(rows,scenes,a.res,man,a.nb)
    print(rec['decision'],rec.get('V_hat'),rec.get('ci95_stratified'),'present',rec['present_keys'],'/',rec['expected_keys'],'faults',rec.get('n_dispatch_faults'))
    wrong=[(r['tag'],r['enc']) for r in rows if r['enc']!=r['arm']]
    if wrong: print('ENC MISMATCH',wrong[:5]); sys.exit(3)
    if str(rec['decision']).startswith('no verdict'): sys.exit(2)
