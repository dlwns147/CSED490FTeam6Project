# Q-Pi39 verdict (QUEUE 2026-12-01 15:57, Codex round 12): board (g339, Pi 5 + Hailo-8L BCall Spatial) on 210 fresh LIBERO-Plus Spatial
# variants; family-stratified bootstrap (30 ids per family, families equally weighted, 20k, seed 20261201) vs. floor 79.76%; paired vs. float (g338).
import json,glob,numpy as np,collections
def load(G,pre):
    R={}
    for f in glob.glob(f'/SSD/dl_imp_vla/rt/{G}/{pre}_*_sc5000_t*.json'):
        fam=f.split('/')[-1].split('_')[1]; vid=int(f.split('_t')[-1].split('.')[0]); d=json.load(open(f)); R[(fam,vid)]=(d['rows'][0],d)
    return R
B,S=load('g339','pibcallSp'),load('g338','simbcallSp'); fams=sorted({k[0] for k in B}); print('board cells',len(B),'sim cells',len(S),'families',{f:sum(k[0]==f for k in B) for f in fams})
rng=np.random.default_rng(20261201)
def fw(R,keys=None):
    by={f:np.array([float(R[k][0]['ok']) for k in sorted(R) if k[0]==f]) for f in fams}
    pt=np.mean([by[f].mean() for f in fams]); bs=[np.mean([by[f][rng.integers(0,len(by[f]),len(by[f]))].mean() for f in fams]) for _ in range(20000)]
    return pt,np.percentile(bs,[2.5,97.5]),by
pb,cb,byb=fw(B); ps,cs,bys=fw(S)
print('BOARD family-weighted %.1f%% [%.1f, %.1f]  | float sim %.1f%% [%.1f, %.1f]'%(100*pb,100*cb[0],100*cb[1],100*ps,100*cs[0],100*cs[1]))
print('verdict:', 'REPLICATED' if cb[0]>0.7976 else 'BELOW TOLERANCE' if cb[1]<0.7976 else 'INCONCLUSIVE')
for f in fams: print('  %-6s board %2d/30  sim %2d/30'%(f,int(byb[f].sum()),int(bys[f].sum())))
K=sorted(set(B)&set(S)); d=np.array([float(B[k][0]['ok'])-float(S[k][0]['ok']) for k in K])
byd={f:np.array([float(B[k][0]['ok'])-float(S[k][0]['ok']) for k in K if k[0]==f]) for f in fams}
bs=[np.mean([byd[f][rng.integers(0,len(byd[f]),len(byd[f]))].mean() for f in fams]) for _ in range(20000)]
print('paired board - sim %.1f points [%.1f, %.1f]; discordant board-only %d, sim-only %d'%(100*np.mean([byd[f].mean() for f in fams]),100*np.percentile(bs,2.5),100*np.percentile(bs,97.5),int((d>0).sum()),int((d<0).sum())))
# beyond success: timing / delay on the board, failure phase
dd=[x for k in B for x in (B[k][0].get('dd') or [])]; print('board delay steps: mean %.3f, share 2-step %.3f'%(np.mean(dd),np.mean(np.array(dd)==2)))
pm=[B[k][1].get('pi_ms') for k in B if B[k][1].get('pi_ms')]; print('pi_ms example keys',list(pm[0].keys()) if pm and isinstance(pm[0],dict) else type(pm[0]) if pm else None)
for R,nm in ((B,'board'),(S,'sim')):
    fl=[R[k][0] for k in R if not R[k][0]['ok']]; nl=sum(r['t_lift'] is None for r in fl)
    print(nm,'failures',len(fl),'no lift',nl,'after lift',len(fl)-nl,'| success median steps',np.median([R[k][0]['t'] for k in R if R[k][0]['ok']]))
