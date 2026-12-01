# P-CONF data prep (QUEUE 2026-12-01): split the expert bank (g348, one npz per task x cell, 10 resets) into per-dose datasets.
# labels = the expert's executed next-16 actions (clamped at the episode end); text = the episode's recorded instruction.
import glob,json,os,numpy as np
B='/SSD/dl_imp_vla/turbo_ft/dagger_obj_xexp'; OUT='/SSD/dl_imp_vla/turbo_ft'
DOSE={'r1':{'s0A':8,'s1B':8,'s0B':0,'s1A':0},'r05':{'s0A':6,'s1B':6,'s0B':2,'s1A':2},'r0':{'s0A':4,'s1B':4,'s0B':4,'s1A':4}}
rep={}
for d in DOSE: os.makedirs(f'{OUT}/dagger_obj_conf_{d}',exist_ok=True)
for f in sorted(glob.glob(f'{B}/x*_t*.npz')):
    cell='s'+os.path.basename(f)[1:3]; t=int(f.split('_t')[1].split('.')[0]); z=np.load(f); rows=json.load(open(f[:-4]+'.json'))['rows']
    e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e]); H=16
    lbl=z['act'][np.minimum(idx[:,None]+np.arange(H),last[:,None])].astype(np.float32)
    named=lambda r:(r['xinst']['A'] if r['xinst']['instr']=='A' else r['xinst']['B'])
    fid=[r['xinst']['first_lift']==named(r) for r in rows]; rep[(t,cell)]=sum(fid)
    eps=sorted(np.unique(e))
    for d,cnts in DOSE.items():
        sel=eps[:cnts[cell]]
        if not sel: continue
        m=np.isin(e,sel)
        np.savez(f'{OUT}/dagger_obj_conf_{d}/{cell}_t{t}.npz',lbl=lbl[m],F=z['F'][m],st=z['st'][m],act=z['act'][m],ep=e[m],ok=z['ok'],task=z['task'],desc=z['desc'],tk=np.zeros(int(m.sum()),bool))
print('named first-lift fidelity per (task, cell) out of 10:',{f'{k[0]}{k[1]}':v for k,v in sorted(rep.items())})
for d in DOSE:
    fs=glob.glob(f'{OUT}/dagger_obj_conf_{d}/*.npz'); n=sum(len(np.unique(np.load(x)['ep'])) for x in fs); cells={c:sum(len(np.unique(np.load(x)['ep'])) for x in fs if os.path.basename(x).startswith(c)) for c in ('s0A','s1B','s0B','s1A')}
    print(d,'episodes',n,'per cell',cells)
