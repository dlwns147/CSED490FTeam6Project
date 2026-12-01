# P-CONF-2 data (QUEUE 2026-12-01, Codex round 20): expert-only fine-tuning sets from the g348 bank.
# rho=1: per task both slot-consistent cells (s0A, s1B) at all 10 resets (100/100/0/0); rho=0: slot-consistent at 5 resets and crossed
# (s0B, s1A) at the other 5, counterbalanced across tasks (even tasks: resets 0-4 consistent; odd: 5-9) -> 50/50/50/50; 200 episodes each.
import glob,json,os,numpy as np
B='/SSD/dl_imp_vla/turbo_ft/dagger_obj_xexp'; OUT='/SSD/dl_imp_vla/turbo_ft'
for d in ('r1','r0'): os.makedirs(f'{OUT}/dagger_obj_conf2_{d}',exist_ok=True)
cnt={'r1':{},'r0':{}}
for f in sorted(glob.glob(f'{B}/x*_t*.npz')):
    cell='s'+os.path.basename(f)[1:3]; t=int(f.split('_t')[1].split('.')[0]); z=np.load(f)
    e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e]); lbl=z['act'][np.minimum(idx[:,None]+np.arange(16),last[:,None])].astype(np.float32)
    eps=sorted(np.unique(e)); first,second=eps[:5],eps[5:]; cons=cell in ('s0A','s1B'); ev=(t%2==0)
    sel={'r1':eps if cons else [], 'r0':((first if ev else second) if cons else (second if ev else first))}
    for d,sl in sel.items():
        if not len(sl): continue
        m=np.isin(e,sl); cnt[d][cell]=cnt[d].get(cell,0)+len(sl)
        np.savez(f'{OUT}/dagger_obj_conf2_{d}/{cell}_t{t}.npz',lbl=lbl[m],F=z['F'][m],st=z['st'][m],act=z['act'][m],ep=e[m],ok=z['ok'],task=z['task'],desc=z['desc'],tk=np.zeros(int(m.sum()),bool))
print(cnt)
