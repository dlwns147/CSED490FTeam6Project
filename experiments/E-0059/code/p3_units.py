# E-0059 p3 part 3 (runs on gs11, read-only): the (task, init, episode) units recorded in the job-output files of the training dirs of our head (t2_ours_para_t) and of the adapted TurboVLA, from the files themselves.
import json,glob,os,collections,sys
B='/SSD/dl_imp_vla/turbo_ft/'; out={}
for dname in ('dagger_sp_para','dagger_bcall_Sp','dagger_r1','dagger_r2','raw_bcall_Sp','dagger_sp_canon'):
    fs=sorted(glob.glob(B+dname+'/*.json')); ext=collections.Counter(os.path.splitext(f)[1] for f in os.listdir(B+dname)); units=[]; args0=None
    for f in fs:
        try: d=json.load(open(f))
        except Exception as e: units.append(dict(file=os.path.basename(f),err=str(e))); continue
        a=d['args']; args0=args0 or a
        for r in d['rows']: units.append(dict(file=os.path.basename(f),task=a['task'],init0=a['init0'],eps=a['eps'],ep=r['ep'],init=a['init0']+r['ep'],seed=a['seed'],ckpt=a['ckpt'],ok=bool(r['ok']),takeover=r.get('takeover'),v=r.get('v'),t=r['t'],mtime=int(os.path.getmtime(f))))
    out[dname]=dict(ext=dict(ext),n_json=len(fs),units=units,args_keys={k:args0.get(k) for k in ('policy','ckpt','eps','init0','seed','belt','vset','label_rport','takeover','rec_raw','rec_raw_vmax','grel','E','d','mode','suite','paraphrase','desc_base','desc_from_bddl')} if args0 else None)
json.dump(out,sys.stdout)
for k,v in out.items(): print(k,v['ext'],v['n_json'],len(v['units']),v['args_keys'],file=sys.stderr)
