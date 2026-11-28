# C27: Holm correction over the README lead's headline family (fixed here, 2026-11-22, before computing): every ours-vs-VLA
# comparison quoted in lead items 2-3. p-values from the cluster-bootstrap CI (normal approximation: se = CI width / 3.92).
# Exclusion rule per comparison = the one the lead quotes.
import sys,io,contextlib,numpy as np
from scipy.stats import norm
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/rt_gate/analysis'); import compare
FAM=[('SmolVLA zero-latency, 5 cm/s (pooled 8 seeds)','g69/_tri_v5_s?,g94/ours_tri_v5_s?','g67/policysmolvlad0modesyncE1_tri_v5_s0,g96/smol_tri_v5','per_arm'),
     ('SmolVLA zero-latency, 10 cm/s (pooled 8 seeds)','g69/_rand_v10_s?,g94/ours_rand_v10_s?','g67/policysmolvlad0modesyncE1_rand_v10_s0,g96/smol_rand_v10','per_arm'),
     ('MINERVA d2, 5 cm/s (pooled)','g69/_tri_v5_s?,g94/ours_tri_v5_s?','g88/d2_tri_v5,g94/minerva_tri_v5','per_arm'),
     ('MINERVA d2, 10 cm/s (pooled)','g69/_rand_v10_s?,g94/ours_rand_v10_s?','g88/d2_rand_v10,g94/minerva_rand_v10','per_arm'),
     ('TurboVLA CPU-only d24, 10 cm/s (original seeds, old stats)','g69/_rand_v10_s?','g90s/pi_sync_rand_v10','per_arm'),
     ('TurboVLA ~0.35 s, release belt, 10 cm/s (pre-registered: no exclusion)','g117p/ours_grel_rand_v10_s?','g117p/turbo7_grel_rand_v10','none'),
     ('TurboVLA ~0.35 s, 5 cm/s standard belt (pooled)','g69/_tri_v5_s?,g94/ours_tri_v5_s?','g107/st2_sync7_tri_v5','per_arm')]
rows=[]
for name,a,b,rule in FAM:
    with contextlib.redirect_stdout(io.StringIO()): o=compare.main(a,b,nb=3000)[rule]
    se=(o['hi']-o['lo'])/3.92; p=2*norm.sf(abs(o['diff'])/se); rows.append([name,o['diff'],o['lo'],o['hi'],p])
m=len(rows); order=np.argsort([r[4] for r in rows]); adj=[0]*m; run=0
for rank,i in enumerate(order): run=max(run,min(1,(m-rank)*rows[i][4])); adj[i]=run
print(f'Holm over {m} headline comparisons (ours - X, points):')
for r,ad in zip(rows,adj): print(f"  {r[0]:72s} {r[1]:+6.1f} [{r[2]:+6.1f}, {r[3]:+6.1f}]  p {r[4]:.4f}  Holm p {ad:.4f}  {'SIG' if ad<0.05 else 'n.s.'}")
