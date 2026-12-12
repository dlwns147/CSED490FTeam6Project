# E-0020 figures (<=3, reproducible from results JSON). The engine draws the prediction-vs-result chart from metrics.json itself, so these are
# the extra understanding figures: (1) student first-action switch rate at the first moving replan vs the ExpertP positive control, per layout,
# with the 0.5 majority line; (2) directional hit rates (name A->object A, name B->object B) and the toward-slot rate; (3) reset vs first-moving
# switch, paired. usage: python fig_nameprobe.py <outdir>
import sys,os,json,numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT=sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0020/results'
R=json.load(open(f'{OUT}/nameprobe_results.json')); L=R['layouts']
EG=json.load(open(f'{OUT}/expert_gate.json'))['res']['layouts'] if os.path.exists(f'{OUT}/expert_gate.json') else {}
FIG=f'{OUT}/figures'; os.makedirs(FIG,exist_ok=True)
lays=['decorrelated_layout0','decorrelated_layout1']; labs=['layout 0 (cell s0B)','layout 1 (cell s1A)']
def pt_ci(d):  # d = [pt,[lo,hi],n] or None
    if not d: return (np.nan,0,0)
    return (d[0],d[0]-d[1][0],d[1][1]-d[0])
yml=[]

# Fig 1: student moving-replan switch vs expert, per layout
fig,ax=plt.subplots(figsize=(6.2,4))
x=np.arange(len(lays)); w=0.36
sv=[pt_ci(L[l]['switch_fraction_1act']) for l in lays]
ax.bar(x-w/2,[s[0] for s in sv],w,yerr=[[s[1] for s in sv],[s[2] for s in sv]],capsize=4,color='#d1495b',label='UNP student (first moving replan)')
if EG:
    ev=[pt_ci(EG[l]['paired_switch']) for l in lays]
    ax.bar(x+w/2,[e[0] for e in ev],w,yerr=[[e[1] for e in ev],[e[2] for e in ev]],capsize=4,color='#2e86ab',label='ExpertP (pi0.5) positive control')
ax.axhline(0.5,ls='--',c='k',lw=1); ax.text(1.4,0.51,'majority (0.5)',fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(labs); ax.set_ylabel('first-action switch fraction'); ax.set_ylim(0,1.05)
ax.set_title('Does the object name steer the first moving command?\n(both prompts direct their own object; 4 noise draws, 95% CI, task bootstrap)',fontsize=9)
ax.legend(fontsize=8,loc='upper right'); fig.tight_layout(); fig.savefig(f'{FIG}/switch_vs_expert.png',dpi=110); plt.close(fig)
yml.append(dict(file='figures/switch_vs_expert.png',title='First-action name switch at the first moving replan: UNP student vs pi0.5 expert',
                caption='Fraction of eligible restored moving states where the head, re-queried under each object name, directs its first executable action (the action after the common queued prefix) toward that object under both names. Mean over 4 fixed flow-noise draws; 95%% CI by task-cluster bootstrap. Dashed line = 0.5 majority threshold. Expert = pi0.5 queried at the same states (positive control).',
                how_to_read='If the student bar is below 0.5 while the expert bar is high, the name does not steer the first moving command even though a single action can be name-directed.',claim='C-0025'))

# Fig 2: directional hit rates + toward-slot
fig,ax=plt.subplots(figsize=(6.2,4))
hA=[L[l]['hitA'] or np.nan for l in lays]; hB=[L[l]['hitB'] or np.nan for l in lays]
ax.bar(x-w/2,hA,w,color='#6a994e',label='name A query -> object A')
ax.bar(x+w/2,hB,w,color='#bc6c25',label='name B query -> object B')
ax.axhline(0.5,ls='--',c='k',lw=1)
ax.set_xticks(x); ax.set_xticklabels(labs); ax.set_ylabel('single-name hit rate'); ax.set_ylim(0,1.05)
ax.set_title('Directional first-action hit rate by prompted name\n(a switch needs both; asymmetry shows slot- vs name-following)',fontsize=9)
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig(f'{FIG}/directional_hits.png',dpi=110); plt.close(fig)
yml.append(dict(file='figures/directional_hits.png',title='Directional first-action hit rate by prompted name, per layout',
                caption='Rate at which the head directs its first executable action toward object A when prompted with name A (green) and toward object B when prompted with name B (orange). On a crossed cell one of these objects sits at the trained slot; a head that follows the slot rather than the name hits for one prompt and misses for the other, so the switch (both) stays low.',
                how_to_read='Large gap between the two bars = the head follows the same object regardless of the name (slot-following); both high = genuine name control.',claim='C-0025'))

# Fig 3: reset vs first-moving switch (paired difference)
fig,ax=plt.subplots(figsize=(6.2,4))
dm=[pt_ci(L[l]['moving_minus_reset_switch']) for l in lays]
ax.bar(x,[d[0] for d in dm],0.5,yerr=[[d[1] for d in dm],[d[2] for d in dm]],capsize=4,color='#5f0f40')
ax.axhline(0,ls='-',c='k',lw=0.8)
ax.set_xticks(x); ax.set_xticklabels(labs); ax.set_ylabel('switch(first moving) - switch(reset), paired')
ax.set_title('Does name-steering of the first action weaken once the arm is moving?\n(paired within episode; negative = weaker at the moving replan)',fontsize=9)
fig.tight_layout(); fig.savefig(f'{FIG}/reset_vs_moving.png',dpi=110); plt.close(fig)
yml.append(dict(file='figures/reset_vs_moving.png',title='First-action switch: first moving replan minus reset decision (paired)',
                caption='Within-episode paired difference between the switch outcome at the first eligible moving replan and at the reset decision of the same episode, averaged over 4 noise draws, per layout; 95%% CI by task-cluster bootstrap.',
                how_to_read='A difference below zero with an upper bound below zero means the name steers the first action less once the arm has started moving than it does at reset.',claim='C-0025'))

import yaml as _y
open(f'{OUT}/figures.yaml','w').write(_y.safe_dump(yml,sort_keys=False,allow_unicode=True))
for f in ['switch_vs_expert.png','directional_hits.png','reset_vs_moving.png']:
    p=f'{FIG}/{f}'; print(f, (str(os.path.getsize(p))+' bytes') if os.path.exists(p) else 'MISSING')
print('wrote',f'{OUT}/figures.yaml')
