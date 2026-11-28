"""Load cost-study results. Power is averaged over the active window only:
the last sum(samples_ns) seconds of a llama-bench run, which skips model load and warmup."""
import json,csv,os,re,statistics as st
RAW='/NAS/SJ/POSTECH/dl_imp/project/cost_study/raw'
R=os.environ.get('RES',RAW+'/results2')
def rows(tag,r=None):
    p=f'{r or R}/{tag}.power.csv'
    if not os.path.exists(p): return []
    return [{k:(int(v,16) if k=='throttled' else float(v)) for k,v in x.items()} for x in csv.DictReader(open(p))]
def window(rw,a,b):
    w=[x for x in rw if a<=x['t']<=b]
    if not w: return {}
    f=lambda k:[x[k] for x in w]
    return dict(W=st.mean(f('total_W')),core=st.mean(f('core_W')),ddr=st.mean(f('ddr_W')),sys3=st.mean(f('sys3v3_W')),Tmax=max(f('temp_C')),mhz=st.median(f('arm_MHz')),mhzmin=min(f('arm_MHz')),soft=sum(1 for x in w if x['throttled']&8)/len(w),cap=sum(1 for x in w if x['throttled']&2)/len(w),n=len(w))
def bench(tag,r=None):
    r=r or R; p=f'{r}/{tag}.out'
    if not os.path.exists(p): return None
    L=[json.loads(l) for l in open(p) if l.strip().startswith('{')]
    if not L: return None
    d=L[-1]; m=json.load(open(f'{r}/{tag}.meta.json'))
    active=sum(d['samples_ns'])/1e9
    o=dict(ts=d['avg_ts'],sd=d['stddev_ts'],params=d['model_n_params'],size=d['model_size'],rss=m['maxrss_kB']/1024,status=m['status'],busy=m['cpu_busy_frac'],dur=m['end']-m['start'],active=active,samples=d['samples_ts'],n_prompt=d['n_prompt'],n_gen=d['n_gen'])
    w=window(rows(tag,r),m['end']-active,m['end']); o.update(w)
    if w: o['J']=w['W']/d['avg_ts']; o['Jnet']=(w['W']-IDLE)/d['avg_ts']
    return o
IDLE=2.0  # round-1 idle total_W on the same rails
