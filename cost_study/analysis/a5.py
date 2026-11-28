import re,glob,os,json,csv,sys,statistics as st
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/cost_study/analysis')
from load import rows,window
R='/NAS/SJ/POSTECH/dl_imp/project/cost_study/raw/results5/'
print('STATUS fail',[os.path.basename(f) for f in glob.glob(R+'*.meta.json') if json.load(open(f))['status']])
def bb(t):
    o={}
    for s in ('.out','.err'):
        for l in open(R+t+s,errors='ignore'):
            if re.match(r'\|\s+\d+ \|\s+\d+ \|',l):
                c=[x.strip() for x in l.split('|')]; o[int(c[3])]=(float(c[7])/int(c[2])*1e3,float(c[8]),float(c[5])*1e3 if c[5] else 0)
    return o
for f in sorted(glob.glob(R+'stair_*.meta.json')):
    t=os.path.basename(f)[:-10]; o=bb(t); m=json.load(open(f))
    print(t,' '.join(f"{b}:{v[0]:.0f}" for b,v in sorted(o.items())),'| ms/read',' '.join(f"{v[0]/(b//4+b%4):.0f}" for b,v in sorted(o.items())))
for f in sorted(glob.glob(R+'depth_*.meta.json')):
    t=os.path.basename(f)[:-10]; print(t,{b:[round(x,1) for x in v] for b,v in bb(t).items()})
for h in ['clip_resnet_50','clip_resnet_50x4','clip_vit_b_16']:
    s=open(R+f'fps_{h}.out',errors='ignore').read(); w=rows(f'fps_{h}',R); m=json.load(open(R+f'fps_{h}.meta.json'))
    print(h,re.findall(r'FPS: ([\d.]+)',s)[-1:],'hostW',round(st.mean(x['total_W'] for x in w),2),'busy',round(m['cpu_busy_frac'],3))
print('VLM model res t: slices encode_ms decode_ms prompt_tok tg rss W')
Q={}
for f in sorted(glob.glob(R+'vlm_*.meta.json')):
    t=os.path.basename(f)[:-10]; m=json.load(open(f)); e=open(R+t+'.err',errors='ignore').read(); o=open(R+t+'.out',errors='ignore').read()
    enc=[float(x) for x in re.findall(r'batch encoding done in (\d+) ms',e)]
    dec=[float(x) for x in re.findall(r'decod\w* .*?done in (\d+) ms|image decoded.*?in (\d+) ms',e) for x in x if x]
    ev=re.search(r'[^t] eval time =\s*([\d.]+) ms /\s*(\d+) runs.*?([\d.]+) tokens per second',e); pe=re.search(r'prompt eval time =\s*([\d.]+) ms /\s*(\d+) tokens',e); ld=re.search(r'load time =\s*([\d.]+)',e); tot=re.search(r'total time =\s*([\d.]+)',e)
    p=re.match(r'vlm_(.+)_(512|native)_t(\d)_i(\d)',t)
    Q.setdefault((p[1],p[2],int(p[3])),[]).append(dict(sl=len(enc),enc=sum(enc),pe=float(pe[1]) if pe else None,ptok=int(pe[2]) if pe else None,tg=float(ev[3]) if ev else None,evn=int(ev[2]) if ev else None,load=float(ld[1]) if ld else None,total=float(tot[1]) if tot else None,rss=m['maxrss_kB']/1024,dur=m['end']-m['start'],o=o[:230].replace('\n',' ')))
for k,v in Q.items():
    f=lambda a:round(st.mean(x[a] for x in v if x[a] is not None),1) if any(x[a] is not None for x in v) else None
    print(k,{a:f(a) for a in ['sl','enc','pe','ptok','tg','load','total','rss','dur']})
    if k[1]=='512' and k[2]==4: print('   OUT',v[0]['o']); print('   OUT',v[1]['o'])
