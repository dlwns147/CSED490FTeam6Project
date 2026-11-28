# Builds the cost-study figures and summary tables from raw/results (round 1) and raw/results2 (round 2).
import sys,json,re,csv,statistics as st
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/cost_study/analysis')
from load import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT='/NAS/SJ/POSTECH/dl_imp/project/cost_study'; FIG=ROOT+'/figures/'; R1=RAW+'/results'; R2=RAW+'/results2'
INK,INK2,GRID,SURF='#0b0b0b','#52514e','#e6e5e0','#fcfcfb'
BLUE,ORG,AQUA,GRAY='#2a78d6','#eb6834','#1baf7a','#9a9992'
plt.rcParams.update({'font.size':10.5,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'axes.edgecolor':GRID,'axes.facecolor':SURF,'figure.facecolor':SURF,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':.8,'axes.axisbelow':True,'legend.frameon':False,'axes.titlesize':11.5,'axes.titlelocation':'left'})
def save(fig,n): fig.savefig(FIG+n,dpi=170,bbox_inches='tight',facecolor=SURF); plt.close(fig)
NAMES={'qwen3-0.6b-q4km':'Qwen3 0.6B Q4','llama32-1b-q4km':'Llama 3.2 1B Q4','llama32-1b-q8':'Llama 3.2 1B Q8','lfm2-1.2b-q4km':'LFM2 1.2B Q4','llama32-3b-q4km':'Llama 3.2 3B Q4','llama31-8b-q4km':'Llama 3.1 8B Q4'}
SIZE={k:os.path.getsize(f) if False else v for k,(f,v) in {}.items()}
BYTES={'qwen3-0.6b-q4km':396705472,'llama32-1b-q4km':807694464,'llama32-1b-q8':1321083008,'lfm2-1.2b-q4km':730893248,'llama32-3b-q4km':2019377696,'llama31-8b-q4km':4920739232}
# ---------- real generation, 4 threads, 2048 context
def real(tag):
    e=open(f'{R2}/{tag}.err',errors='ignore').read(); m=json.load(open(f'{R2}/{tag}.meta.json'))
    load_ms=float(re.search(r'load time =\s*([\d.]+)',e)[1]); pe=re.search(r'prompt eval time =\s*([\d.]+) ms.*?([\d.]+) tokens per second',e); ev=re.search(r'[^t] eval time =\s*([\d.]+) ms.*?([\d.]+) tokens per second',e)
    a=m['end']-float(ev[1])/1e3; w=window(rows(tag,R2),a,m['end'])
    return dict(load=load_ms/1e3,pp=float(pe[2]),tg=float(ev[2]),rss=m['maxrss_kB']/1024,W=w['W'],J=w['W']/float(ev[2]))
T=[]
for m in NAMES:
    c,h=real('real_cold_'+m),real('real_warm_'+m); tg=(c['tg']+h['tg'])/2
    T.append(dict(model=NAMES[m],GB=BYTES[m]/1e9,tg=tg,tgxGB=tg*BYTES[m]/1e9,cold=c['load'],warm=h['load'],rssGB=h['rss']/1024,W=h['W'],J=h['W']/h['tg'],pp=h['pp']))
print('MODEL TABLE');[print({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()}) for r in T]
csv.DictWriter(f:=open(ROOT+'/analysis/model_cost.csv','w'),T[0].keys()).writeheader() or csv.DictWriter(f,T[0].keys()).writerows(T); f.close()
k=st.mean(r['tgxGB'] for r in T); print('mean GB/s',k,min(r['tgxGB'] for r in T),max(r['tgxGB'] for r in T))
# Fig 1
fig,ax=plt.subplots(figsize=(6.6,4.2)); xs=[.3,6]
ax.plot(xs,[k/x for x in xs],color=GRAY,lw=1.5,ls=(0,(4,3)),zorder=1)
ax.scatter([r['GB'] for r in T],[r['tg'] for r in T],s=64,color=BLUE,edgecolor=SURF,linewidth=1.5,zorder=3)
off={'Qwen3 0.6B Q4':(8,4),'Llama 3.2 1B Q4':(9,3),'Llama 3.2 1B Q8':(9,3),'LFM2 1.2B Q4':(-8,-14),'Llama 3.2 3B Q4':(9,3),'Llama 3.1 8B Q4':(-9,8)}
for r in T:
    o=off[r['model']]; ax.annotate(f"{r['model']}  {r['tg']:.1f}",(r['GB'],r['tg']),xytext=o,textcoords='offset points',fontsize=9.5,ha='right' if o[0]<0 else 'left')
ax.annotate(f"{k:.1f} GB/s ÷ file size",(.62,k/.62),xytext=(6,10),textcoords='offset points',color=INK2,fontsize=9.5)
ax.set_xscale('log');ax.set_yscale('log');ax.set_xlim(.3,8);ax.set_ylim(1.5,45)
ax.set_xticks([.5,1,2,5]);ax.set_xticklabels(['0.5','1','2','5']);ax.set_yticks([2,5,10,20,40]);ax.set_yticklabels(['2','5','10','20','40']);ax.minorticks_off()
ax.set_xlabel('Model file size (GB)');ax.set_ylabel('Generation speed (tokens/s)')
ax.set_title('Generation speed is about 11.6 GB/s divided by file size\n',fontweight='bold')
ax.text(0,1.015,'4 threads at 2.4 GHz, 2048-token context, mean of cold and warm runs',transform=ax.transAxes,color=INK2,fontsize=9.5)
save(fig,'1_generation_vs_size.png')
# Fig 2 grid
F=[1500000,1800000,2100000,2400000]; G={}
for kd in ['tg','pp']:
    for f_ in F:
        for t in [1,2,3,4]:
            b=bench(f'grid_{f_}_t{t}_{kd}',R2); G[kd,f_,t]=b
with open(ROOT+'/analysis/grid.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('kind GHz threads tok_s W core_W J_per_token Tmax_C'.split())
    for (kd,f_,t),b in G.items(): w.writerow([kd,f_/1e6,t,round(b['ts'],2),round(b['W'],2),round(b['core'],2),round(b['J'],3),b['Tmax']])
col={1:GRAY,2:BLUE,3:AQUA,4:ORG}
fig,axs=plt.subplots(1,2,figsize=(10.4,4.3))
for ax,kd,ttl in [(axs[0],'tg','Generation: 2 threads beat the default'),(axs[1],'pp','Prompts: 4 threads are fastest and cheapest')]:
    for t in [1,2,3,4]:
        x=[G[kd,f_,t]['ts'] for f_ in F]; y=[G[kd,f_,t]['J'] for f_ in F]
        ax.plot(x,y,color=col[t],lw=2,marker='o',ms=6,mec=SURF,mew=1,label=f'{t} thread'+('s' if t>1 else ''))
    ax.set_xlabel('Speed (tokens/s)');ax.set_ylabel('Energy (J/token)');ax.set_title(ttl,fontweight='bold');ax.set_ylim(bottom=0)
a=axs[0]
def note(ax,kd,f_,t,s,xy):
    b=G[kd,f_,t]; ax.annotate(s,(b['ts'],b['J']),xytext=xy,textcoords='offset points',fontsize=9,color=INK,arrowprops=dict(arrowstyle='-',color=INK2,lw=.7),ha='center')
note(a,'tg',2400000,4,'Default\n4 threads, 2.4 GHz',(-30,22));note(a,'tg',2400000,2,'2 threads, 2.4 GHz',(-22,-48));note(a,'tg',1500000,2,'2 threads, 1.5 GHz',(4,-30))
a.set_xlim(5.5,16.5);a.set_ylim(0,.68)
b=axs[1];note(b,'pp',2400000,4,'4 threads, 2.4 GHz',(-20,28));note(b,'pp',1500000,4,'4 threads, 1.5 GHz',(10,-26));b.set_ylim(0,.24);b.set_xlim(10,95)
axs[1].legend(loc='upper right',ncol=2,fontsize=9.5)
fig.suptitle('Lower right is fast and cheap. Each line steps through 1.5, 1.8, 2.1 and 2.4 GHz, generally left to right',x=.01,ha='left',fontsize=11,color=INK2,y=1.0)
fig.text(.01,-.03,'Llama 3.2 1B Q4. Energy is the power reported by the Pi\'s PMIC during inference, including about 2 W idle; it excludes converter losses.',fontsize=9,color=INK2)
fig.tight_layout();save(fig,'2_threads_frequency_energy.png')
# Fig 3 depth
fig,ax=plt.subplots(figsize=(6.6,4.2)); ds=[0,2048,4096]; DP={}
for m,c,nm in [('llama32-1b-q4km',BLUE,'Llama 3.2 1B (16 attention layers)'),('lfm2-1.2b-q4km',ORG,'LFM2 1.2B (6 attention layers)')]:
    for t,ls in [(4,'-'),(2,(0,(3,2)))]:
        y=[bench(f'dt_{m}_d{d}_t{t}',R2)['ts'] for d in ds]; DP[m,t]=y
        ax.plot(ds,y,color=c,lw=2,ls=ls,marker='o',ms=6,mec=SURF,mew=1,label=f'{nm}, {t} threads')
print('DEPTH',{str(k):[round(x,2) for x in v] for k,v in DP.items()})
for m,t in DP:
    ms=[1000/x for x in DP[m,t]]; print(m,t,'slope us/tok',round((ms[1]-ms[0])/2.048,1),round((ms[2]-ms[1])/2.048,1))
ax.set_ylim(0,19);ax.set_yticks([0,5,10,15]);ax.set_xticks(ds);ax.set_xlabel('Tokens already in context');ax.set_ylabel('Generation speed (tokens/s)')
ax.set_title('Long context slows generation in proportion to attention layers\n',fontweight='bold')
ax.text(0,1.015,'2 threads are faster only with an empty context; 4 threads are faster from 2048 tokens',transform=ax.transAxes,color=INK2,fontsize=9.5)
ax.legend(loc='lower left',fontsize=9);save(fig,'3_context_depth.png')
# Fig 4 CPU vs NPU vision
V=[('MobileNetV2','mobilenet_v2','mobilenet_v2_1.0',R2),('ViT-Tiny','vit_tiny','vit_tiny',R1),('ResNet-50','resnet50','resnet_v1_50',R1),('ViT-Small','vit_small','vit_small',R1),('ViT-Base','vit_base','vit_base',R1)]
VT=[]
for nm,c,h,rd in V:
    j=json.load(open(f'{R2}/cpuvis_{c}.json')); w=window(rows(f'cpuvis_{c}',R2),j['infer_start'],j['infer_end'])
    s=open(f'{rd}/npu_{h}_auto.out',errors='ignore').read(); fps=float(re.findall(r'FPS: ([\d.]+)',s)[-1]); hw=st.mean(x['total_W'] for x in rows(f'npu_{h}_auto',rd)); mt=json.load(open(f'{rd}/npu_{h}_auto.meta.json'))
    macs=j['macs']/2  # results predate the fix: ONNX export ran the hooks a second time
    VT.append(dict(model=nm,params_M=j['params']/1e6,GMAC=macs/1e9,cpu_fps=j['fps'],npu_fps=fps,ratio=fps/j['fps'],cpu_W=w['W'],cpu_J=w['W']/j['fps'],npu_host_W=hw,npu_J_15=(hw+1.5)/fps,npu_J_5=(hw+5)/fps,J_ratio_15=(w['W']/j['fps'])/((hw+1.5)/fps),J_ratio_5=(w['W']/j['fps'])/((hw+5)/fps),cpu_GMACs=macs/1e9*j['fps'],npu_GMACs=macs/1e9*fps,host_busy=mt['cpu_busy_frac'],Tmax_cpu=w['Tmax']))
print('VISION');[print({k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items()}) for r in VT]
csv.DictWriter(f:=open(ROOT+'/analysis/vision_cpu_npu.csv','w'),VT[0].keys()).writeheader() or csv.DictWriter(f,VT[0].keys()).writerows(VT); f.close()
fig,axs=plt.subplots(1,2,figsize=(10.4,4.0)); x=range(len(VT))
a=axs[0]
for i,r in zip(x,VT):
    a.plot([i,i],[r['cpu_fps'],r['npu_fps']],color=GRID,lw=2,zorder=1)
    a.annotate(f"{r['ratio']:.1f}×",(i,(r['cpu_fps']*r['npu_fps'])**.5),xytext=(8,0),textcoords='offset points',fontsize=9.5,va='center')
a.scatter(x,[r['cpu_fps'] for r in VT],s=64,color=BLUE,edgecolor=SURF,zorder=3,label='CPU, 4 threads');a.scatter(x,[r['npu_fps'] for r in VT],s=64,color=ORG,edgecolor=SURF,zorder=3,label='NPU')
a.set_yscale('log');a.set_ylabel('Frames per second');a.set_title('The NPU is 2 to 26 times faster',fontweight='bold');a.legend(loc='upper right',fontsize=9.5)
a.set_yticks([1,10,100,1000]);a.set_yticklabels(['1','10','100','1000']);a.minorticks_off()
b=axs[1]
for i,r in zip(x,VT):
    b.plot([i,i],[r['npu_J_15'],r['npu_J_5']],color=ORG,lw=2,zorder=2,solid_capstyle='round')
b.scatter(x,[r['cpu_J'] for r in VT],s=64,color=BLUE,edgecolor=SURF,zorder=3,label='CPU, measured')
b.scatter(x,[r['npu_J_15'] for r in VT],s=64,color=ORG,edgecolor=SURF,zorder=3,label='NPU, host measured + chip at 1.5 W')
b.scatter(x,[r['npu_J_5'] for r in VT],s=46,marker='s',color=ORG,edgecolor=SURF,zorder=3,label='NPU, host measured + chip at 5 W')
b.set_yscale('log');b.set_ylabel('Energy (J/frame)');b.set_title('The NPU uses less energy, even at an assumed 5 W',fontweight='bold');b.legend(loc='upper left',fontsize=9)
b.set_yticks([.001,.01,.1,1,10]);b.set_yticklabels(['0.001','0.01','0.1','1','10']);b.minorticks_off();b.set_ylim(.001,40)
for ax in axs: ax.set_xticks(list(x));ax.set_xticklabels([r['model'] for r in VT],fontsize=9.5);ax.grid(axis='x',visible=False);ax.set_xlim(-.5,len(VT)-.3)
fig.tight_layout();save(fig,'4_vision_cpu_vs_npu.png')
# Threads on other models
print('THREADS peak');
for m in ['qwen3-0.6b-q4km','lfm2-1.2b-q4km','llama32-3b-q4km']:
    y=[bench(f'thr_{m}_t{t}_tg',R2) for t in [1,2,3,4]]; print(m,[round(b['ts'],2) for b in y],[round(b['J'],3) for b in y],'t2 x GB',round(y[1]['ts']*BYTES[m]/1e9,2),'t2 vs t4 speed',round(y[1]['ts']/y[3]['ts']-1,3),'energy',round(y[1]['J']/y[3]['J']-1,3))
d,e=G['tg',2400000,2],G['tg',2400000,4]; print('1B t2/t4',d['ts']/e['ts']-1,d['J']/e['J']-1); d=G['tg',1500000,2];print('1B 1.5t2 vs default',d['ts']/e['ts']-1,d['J']/e['J']-1); d=G['tg',1800000,2];print('1.8t2',d['ts']/e['ts']-1,d['J']/e['J']-1)
d,e=G['pp',1500000,4],G['pp',2400000,4];print('pp 1.5t4 vs 2.4t4',d['ts']/e['ts']-1,d['J']/e['J']-1)
print('t1 per GHz',[round(G['tg',f_,1]['ts']/(f_/1e6),2) for f_ in F])
