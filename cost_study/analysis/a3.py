import re,glob,os,json,csv,sys,statistics as st
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/cost_study/analysis')
from load import rows,window
B='/NAS/SJ/POSTECH/dl_imp/project/cost_study/raw/'
R4=B+'results4/';R3=B+'results3/'
print('STAIRCASE: B: ms/step (reads, ms/read)')
for f in sorted(glob.glob(R4+'stair_*.power.csv')):
    t=os.path.basename(f)[:-10]; rs={}
    for s in ('.out','.err'):
        for l in open(R4+t+s,errors='ignore'):
            if re.match(r'\|\s+8 \|',l):
                c=[x.strip() for x in l.split('|')]; rs[int(c[3])]=float(c[7])/32*1e3
    print(t,' '.join(f"{b}:{m:.0f}" for b,m in sorted(rs.items())))
print('PER READ (r1)')
print('VLM')
Q={}
for f in sorted(glob.glob(R3+'vlm_*.power.csv')):
    t=os.path.basename(f)[:-10]; w=rows(os.path.basename(f)[:-10],R3); m=dict(status=0,maxrss_kB=0,end=w[-1]['t'],start=w[0]['t']); e=open(R3+t+'.err',errors='ignore').read(); o=open(R3+t+'.out',errors='ignore').read()
    enc=[float(x) for x in re.findall(r'image slice encoded in (\d+) ms',e)]; dec=[float(x) for x in re.findall(r'image decoded \(batch \d+/\d+\) in (\d+) ms',e)]
    nt=re.search(r'n_tokens_batch|n_batch',e)
    ev=re.search(r'[^t] eval time =\s*([\d.]+) ms /\s*(\d+) runs.*?([\d.]+) tokens per second',e); pe=re.search(r'prompt eval time =\s*([\d.]+) ms /\s*(\d+) tokens',e)
    ld=re.search(r'load time =\s*([\d.]+)',e)
    p=re.match(r'vlm_(.+)_t(\d)_i(\d)',t); Q.setdefault((p[1],int(p[2])),[]).append(dict(status=m['status'],slices=len(enc),enc=sum(enc),dec=sum(dec),tg=float(ev[3]) if ev else None,ptok=int(pe[2]) if pe else None,pms=float(pe[1]) if pe else None,load=float(ld[1]) if ld else None,rss=m['maxrss_kB']/1024,dur=m['end']-m['start'],i=int(p[3]),o=o[:150].replace('\n',' ')))
for k,v in Q.items():
    print(k,'status',{x['status'] for x in v})
    for x in v: print('  ',{a:(round(b,1) if isinstance(b,float) else b) for a,b in x.items() if a!='o'})
    if k[1]==4: print('   OUT:',v[0]['o'])
