# E-0016 sets from the pi0.5-driven crossed-bowl bank (dagger_sp_xbowl): rho0 = original instruction at the first 10 resets (init 10-19) +
# counterfactual instruction at the same 10 resets (same-start pairs); rho1 = original instruction at all 20 resets (init 10-29).
# tk is cleared in both arms: the env success flag scores the ORIGINAL bowl, so the takeover-success filter would drop every counterfactual episode.
import glob,os,numpy as np
L='/SSD/dl_imp_vla/turbo_ft'; B=f'{L}/dagger_sp_xbowl'; cnt={'r0':{},'r1':{}}
for d in cnt: os.makedirs(f'{L}/dagger_sp_xbowl_{d}',exist_ok=True)
def save(d,name,z,eps):
    m=np.isin(z['ep'],eps); keys=[k for k in z.files if len(np.asarray(z[k]).shape)>0 and np.asarray(z[k]).shape[0]==len(z['ep'])]
    out={k:(z[k][m] if k in keys else z[k]) for k in z.files}; out['tk']=np.zeros(int(m.sum()),bool); np.savez(f'{L}/dagger_sp_xbowl_{d}/{name}.npz',**out); cnt[d][name]=len(eps)
for f in sorted(glob.glob(f'{B}/orig_t*.npz')):
    t=f.split('_t')[-1].split('.')[0]; z=np.load(f,allow_pickle=True); eps=sorted(np.unique(z['ep']))
    save('r1',f'orig_t{t}',z,eps); save('r0',f'orig_t{t}',z,eps[:10])
    c=np.load(f'{B}/cf_t{t}.npz',allow_pickle=True); save('r0',f'cf_t{t}',c,sorted(np.unique(c['ep'])))
    print('task',t,'desc orig:',str(z['desc'])[:60],'| cf:',str(c['desc'])[:60])
print({d:sum(v.values()) for d,v in cnt.items()},cnt)
