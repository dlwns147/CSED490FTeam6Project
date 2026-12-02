# P-DOSE (QUEUE 2026-12-02): rho = 1 set from the reset-pinned bank g354 (slot-consistent cells 0A, 1B at all 10 resets; 100/100/0/0),
# the control that separates "decision-frame dose" from "decorrelation" for the early-weighted heads.
import glob,os,sys,numpy as np
B=sys.argv[1] if len(sys.argv)>1 else '/SSD/dl_imp_vla/turbo_ft/dagger_obj_xexp2'; O=sys.argv[2] if len(sys.argv)>2 else '/SSD/dl_imp_vla/turbo_ft/dagger_obj_r1x2'; os.makedirs(O,exist_ok=True); cnt={}
for f in sorted(glob.glob(f'{B}/x*_t*.npz')):
    cell='s'+os.path.basename(f)[1:3]; t=int(f.split('_t')[1].split('.')[0])
    if cell not in ('s0A','s1B'): continue
    z=np.load(f); e=z['ep']; idx=np.arange(len(e)); last=np.array([idx[e==x].max() for x in e]); lbl=z['act'][np.minimum(idx[:,None]+np.arange(16),last[:,None])].astype(np.float32)
    cnt[cell]=cnt.get(cell,0)+len(np.unique(e))
    np.savez(f'{O}/{cell}_t{t}.npz',**({'tg':z['tg']} if 'tg' in z.files else {}),lbl=lbl,F=z['F'],st=z['st'],act=z['act'],ep=e,ok=z['ok'],task=z['task'],desc=z['desc'],tk=np.zeros(len(e),bool))
print(cnt)
