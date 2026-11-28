# Staircase and closed-loop figures for the second part of the study.
import re,json,glob,math,numpy as np,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT='/NAS/SJ/POSTECH/dl_imp/project/'; R5=ROOT+'cost_study/raw/results5/'; FIG=ROOT+'cost_study/figures/'
INK,INK2,GRID,SURF='#0b0b0b','#52514e','#e6e5e0','#fcfcfb'; BLUE,ORG,GRAY='#2a78d6','#eb6834','#9a9992'
plt.rcParams.update({'font.size':10.5,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'axes.edgecolor':GRID,'axes.facecolor':SURF,'figure.facecolor':SURF,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':.8,'axes.axisbelow':True,'legend.frameon':False,'axes.titlesize':11.5,'axes.titlelocation':'left'})
def bb(t):
    o={}
    for s in ('.out','.err'):
        for l in open(R5+t+s,errors='ignore'):
            if re.match(r'\|\s+\d+ \|\s+\d+ \|',l):
                c=[x.strip() for x in l.split('|')]; o[int(c[3])]=float(c[7])/int(c[2])*1e3
    return o
a,b=bb('stair_llama32-1b-q4km_t4_r0'),bb('stair_llama32-1b-q4km_t4_norepack_r0'); X=sorted(a)
fig,ax=plt.subplots(figsize=(7,4.2))
ax.plot(X,[b[x] for x in X],color=GRAY,lw=2,marker='o',ms=6,mec=SURF,mew=1,label='Weight packing off')
ax.plot(X,[a[x] for x in X],color=BLUE,lw=2,marker='o',ms=7,mec=SURF,mew=1,label='Weight packing on (default)')
ax.annotate(f'3 tokens: {a[3]:.0f} ms',(3,a[3]),xytext=(-10,12),textcoords='offset points',ha='center',fontsize=9.5)
ax.annotate(f'4 tokens: {a[4]:.0f} ms',(4,a[4]),xytext=(30,-14),textcoords='offset points',ha='center',fontsize=9.5)
ax.annotate(f'1 token: {a[1]:.0f} ms',(1,a[1]),xytext=(8,-20),textcoords='offset points',ha='center',fontsize=9.5)
ax.set_xticks(X);ax.set_ylim(0,None);ax.set_xlabel('Tokens processed per step');ax.set_ylabel('Time per step (ms)');ax.legend(loc='upper left',fontsize=9.5)
ax.set_title('Four tokens per step cost almost the same as one\n',fontweight='bold'); ax.text(0,1.015,'Llama 3.2 1B Q4, 4 threads, Pi 5. Batches of 2 or 3 are slower with packing on',transform=ax.transAxes,color=INK2,fontsize=9.5)
fig.savefig(FIG+'5_weight_read_staircase.png',dpi=170,bbox_inches='tight',facecolor=SURF); plt.close(fig)
def rate(tag): return np.mean([x for f in sorted(glob.glob(ROOT+f'vla_gate/results/{tag}_t*.json')) for x in json.load(open(f))['succ']]),len(glob.glob(ROOT+f'vla_gate/results/{tag}_t*.json'))*10
base=np.mean([json.load(open(f))['overall']['pc_success'] for f in sorted(glob.glob(ROOT+'vla_gate/results/smolvla_spatial_t*.json'))])/100
rows=[('Trained SmolVLA (605M parameters)',base,100,GRAY),('ResNet-50 spatial features, flow head',*rate('spatial_SP_flow'),GRAY),('Global CLIP, flow head (PyTorch)',*rate('spatial_RN50_flow'),GRAY),('Global CLIP, flow head (real Hailo-8L)',*rate('spatial_NPU_flow'),BLUE),('Global CLIP + 4 crops, flow head',*rate('spatial_tiles_flow'),GRAY),('ResNet-50 spatial features, L1 head',*rate('spatial_SP_l1'),GRAY),('Global CLIP, L1 head',*rate('spatial_RN50_l1'),GRAY)]
def wilson(p,n,z=1.96):
    d=1+z*z/n; c=(p+z*z/2/n)/d; h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d; return c-h,c+h
print([(r[0],round(float(r[1]),3),r[2],[round(x,3) for x in wilson(float(r[1]),r[2])]) for r in rows])
print('object',rate('object_RN50_flow'),rate('object_NPU_flow'),rate('object_RN50_l1'),rate('object_SP_l1'),'x1',rate('spatial_SPx1_l1'),rate('spatial_RN50x1_l1'))
fig,ax=plt.subplots(figsize=(8.2,3.8)); y=np.arange(len(rows))[::-1]
for yy,(nm,p,n,c) in zip(y,rows):
    lo,hi=wilson(float(p),n); ax.plot([lo*100,hi*100],[yy,yy],color=c,lw=2,solid_capstyle='round'); ax.scatter([p*100],[yy],s=64,color=c,edgecolor=SURF,zorder=3); ax.text(hi*100+1.5,yy,f'{p*100:.0f}%',va='center',fontsize=9.5)
ax.set_yticks(y);ax.set_yticklabels([r[0] for r in rows],color=INK,fontsize=9.5);ax.set_xlim(0,100);ax.set_xlabel('Task success on LIBERO spatial tasks, 100 episodes (line: 95% interval)');ax.grid(axis='y',visible=False)
ax.set_title('The action head mattered most, then spatial detail, and the real NPU matched PyTorch',fontweight='bold')
fig.savefig(FIG+'6_libero_success.png',dpi=170,bbox_inches='tight',facecolor=SURF); plt.close(fig)
