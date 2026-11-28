# Figures for README.md: time per decision on the Pi, and the project pipeline.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
O='/NAS/SJ/POSTECH/dl_imp/project/figures/'
INK,MUTE='#222','#666'; BLUE,LBLUE,ORANGE='#0072B2','#56B4E9','#E69F00'
# 1) time per decision
rows=[('SmolVLA, 605M params, Pi CPU',30.3,ORANGE,'vision 9.2 s + language/action 21.1 s'),
      ('Ours, 8 flow steps, NPU + CPU',0.074,BLUE,'NPU 39 ms + action head 35 ms'),
      ('Ours, 4 flow steps, NPU + CPU',0.060,LBLUE,'NPU 39 ms + action head 21 ms')]
fig,ax=plt.subplots(figsize=(9,2.6))
for i,(n,t,c,b) in enumerate(rows):
    ax.barh(i,t,color=c,height=.55); lab=f"{t:.1f} s" if t>1 else f"{t*1000:.0f} ms"
    ax.text(t*1.15,i,f"{lab}: {b}\na 5 cm/s object travels {t*5/100:.1f} m meanwhile" if t>1 else f"{lab}: {b}\na 5 cm/s object travels {t*50:.1f} mm meanwhile",va='center',fontsize=8.5,color=INK)
ax.axvline(0.05,color=MUTE,ls=':',lw=1); ax.text(0.052,-0.42,'one control step (50 ms)',fontsize=7.5,color=MUTE)
ax.set_xscale('log'); ax.set_xlim(0.02,30000); ax.set_ylim(2.5,-0.6); ax.set_yticks(range(3)); ax.set_yticklabels([r[0] for r in rows],fontsize=9); 
ax.set_xlabel('Time per decision on the Raspberry Pi 5 (log scale, measured)'); [ax.spines[s].set_visible(False) for s in ('top','right')]
ax.set_xticks([.05,1,30.3]); ax.set_xticklabels(['50 ms','1 s','30 s']); ax.minorticks_off()
plt.tight_layout(); plt.savefig(O+'time_per_decision.png',dpi=140); plt.close()
# 2) pipeline: one encoder goes left to right; colour = owner
fig,ax=plt.subplots(figsize=(11,2.9)); ax.axis('off'); ax.set_xlim(0,11); ax.set_ylim(0,3)
st=[('1. Compile','encoder → Hailo-8L\n(Dataflow Compiler 3.x)',BLUE),('2. Measure','chip latency, power,\nmatch to PyTorch',BLUE),
    ('3. Train','head on its features;\nfine-tune on moving\nobjects at board delay',ORANGE),('4. Test (sim)','0 / 5 / 10 cm/s,\nstrict lift, random belt',ORANGE),('5. Confirm','live loop on the Pi\nwith the real chip',BLUE)]
for i,(h,b,c) in enumerate(st):
    x=0.15+i*2.18; ax.add_patch(FancyBboxPatch((x,0.75),1.9,1.6,boxstyle='round,pad=0.02,rounding_size=0.12',fc='white',ec=c,lw=2))
    ax.text(x+0.95,2.05,h,ha='center',fontsize=10,weight='bold',color=c); ax.text(x+0.95,1.45,b,ha='center',va='center',fontsize=8,color=INK)
    if i<4: ax.annotate('',(x+2.15,1.55),(x+1.93,1.55),arrowprops=dict(arrowstyle='->',color=MUTE,lw=1.4))
ax.text(0.15,0.3,'■ Part 1, teammate (3090 + Pi): hardware',color=BLUE,fontsize=9); ax.text(5.6,0.3,'■ Part 2, GS11: learning and simulation',color=ORANGE,fontsize=9)
ax.text(5.5,2.75,'Every encoder goes through all five steps → one point on the headline figure',ha='center',fontsize=9.5,color=INK)
plt.savefig(O+'pipeline.png',dpi=140,bbox_inches='tight'); plt.close()
