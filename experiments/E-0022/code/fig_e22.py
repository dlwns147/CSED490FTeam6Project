# E-0022 figures (<=3), drawn from the raw capture via score_e22's loaders/scorers so they are reproducible.
# usage: python fig_e22.py <capdir> <figdir>
import sys,os,collections,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import score_e22 as S
CAP=sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0022/results/cap'
FIG=sys.argv[2] if len(sys.argv)>2 else 'experiments/E-0022/results/figures'
os.makedirs(FIG,exist_ok=True); S.CAP=CAP
eps=S.load(); learner=[r for r in eps if r['src']=='learner']; expert=[r for r in eps if r['src']=='expert']
S.nn_distances(learner,expert)
def bt(rows):
    d=collections.defaultdict(list)
    for r in rows: d[r['task']].append(float(np.mean(S.switch_per_seed(r))))
    return d
def exp_bt(rows,idx):
    d=collections.defaultdict(list)
    for r in rows: d[r['task']].append(S.expert_switch(r)[idx])
    return d
def ptci(rows):
    c=S.ci(bt(rows)); return (0,[0,0]) if c is None else (c[0],c[1])

# Fig 1: student switch fraction by source (learner vs matched held-out expert)
keys=sorted(set((r['task'],r['layout']) for r in learner)&set((r['task'],r['layout']) for r in expert))
lo={};hi={}
for k in keys:
    la=[r['ang'] for r in learner if (r['task'],r['layout'])==k]; ea=[r['ang'] for r in expert if (r['task'],r['layout'])==k]
    if la and ea: lo[k]=max(min(la),min(ea)); hi[k]=min(max(la),max(ea))
mat=lambda rows:[r for r in rows if (r['task'],r['layout']) in lo and lo[(r['task'],r['layout'])]-1e-9<=r['ang']<=hi[(r['task'],r['layout'])]+1e-9]
grp=[('learner\n(visited)',learner),('held-out\nexpert',expert),('learner\n(matched)',mat(learner)),('expert\n(matched)',mat(expert))]
fig,ax=plt.subplots(figsize=(5.2,3.4))
xs=range(len(grp)); pts=[ptci(g[1]) for g in grp]
ax.bar(xs,[p[0] for p in pts],color=['#4C72B0','#C44E52','#4C72B0','#C44E52'],alpha=.85)
for i,(p) in enumerate(pts): ax.plot([i,i],p[1],color='k',lw=1.3); ax.text(i,p[0]+0.02,'n=%d'%len(grp[i][1]),ha='center',fontsize=8)
ax.set_xticks(list(xs)); ax.set_xticklabels([g[0] for g in grp],fontsize=8); ax.set_ylabel('student first-action switch fraction')
ax.set_ylim(0,1); ax.axhline(0,color='grey',lw=.5); ax.set_title('Student steering by state source (bars = mean, whisker = 95% task-cluster CI)',fontsize=8)
fig.tight_layout(); fig.savefig(f'{FIG}/switch_by_source.png',dpi=130); plt.close(fig)

# Fig 2: near vs far learner states (coverage gradient)
Ln=[r for r in learner if r.get('near')==1]; Lf=[r for r in learner if r.get('near')==0]
fig,ax=plt.subplots(figsize=(4.4,3.4))
pn,pf=ptci(Ln),ptci(Lf); ax.bar([0,1],[pn[0],pf[0]],color=['#55A868','#8172B2'],alpha=.85)
ax.plot([0,0],pn[1],color='k',lw=1.3); ax.plot([1,1],pf[1],color='k',lw=1.3)
ax.text(0,pn[0]+0.02,'n=%d'%len(Ln),ha='center',fontsize=8); ax.text(1,pf[0]+0.02,'n=%d'%len(Lf),ha='center',fontsize=8)
ax.set_xticks([0,1]); ax.set_xticklabels(['near expert\n(NN <= median)','far from expert\n(NN > median)'],fontsize=8)
ax.set_ylabel('student first-action switch fraction'); ax.set_ylim(0,1); ax.set_title('Coverage gradient on learner states',fontsize=9)
fig.tight_layout(); fig.savefig(f'{FIG}/switch_vs_coverage.png',dpi=130); plt.close(fig)

# Fig 3: ExpertP dual-name label validity on expert vs learner states, per layout
fig,ax=plt.subplots(figsize=(5.2,3.4)); w=0.35; lays=sorted({r['layout'] for r in learner}|{r['layout'] for r in expert})
for j,(lbl,rows,col) in enumerate([('expert states',expert,'#C44E52'),('learner states',learner,'#4C72B0')]):
    vals=[];
    for lay in lays:
        rr=[r for r in rows if r['layout']==lay]; c=S.ci(exp_bt(rr,2)); vals.append(0 if c is None else c[0])
    ax.bar([i+j*w for i in range(len(lays))],vals,width=w,label=lbl,color=col,alpha=.85)
ax.set_xticks([i+w/2 for i in range(len(lays))]); ax.set_xticklabels(['layout %s'%l for l in lays]); ax.set_ylim(0,1)
ax.set_ylabel('ExpertP paired-heading switch rate'); ax.legend(fontsize=8); ax.set_title('ExpertP label validity by state source (C-0023)',fontsize=9)
fig.tight_layout(); fig.savefig(f'{FIG}/expertp_validity.png',dpi=130); plt.close(fig)
print('wrote figures to',FIG)
