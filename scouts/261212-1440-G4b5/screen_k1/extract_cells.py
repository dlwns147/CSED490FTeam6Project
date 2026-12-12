import json,glob,os,re,sys
def med(x):
    x=sorted(x);return x[len(x)//2]
def p90(x):
    x=sorted(x);return x[int(0.9*(len(x)-1))]
def mean(x): return sum(x)/len(x)
rt="/SSD/sj_dl_imp/dl_imp_vla/rt/"
out={}
for g in sys.argv[1:]:
    files=sorted(glob.glob(rt+g+"/*.json"))
    fm=sorted((os.path.getmtime(f),f) for f in files)
    print(g,len(files))
    # per-file keys
    d=json.load(open(files[0])); print(" rowkeys",[k for k in d['rows'][0] if 'wall' in k or 'time' in k or k in('t','ok','ep')])
    # job durations by mtime diffs
    ds=[(b[0]-a[0],b[1]) for a,b in zip(fm,fm[1:])]
    arr=[x for x,_ in ds]; print(" job dur s (mtime diff) med %.0f p90 %.0f max %.0f n %d"%(med(arr),p90(arr),max(arr),len(arr)))
    arms={}
    for f in files:
        d=json.load(open(f)); a=d['args']
        nm=os.path.basename(f); arm=re.sub(r'_t\d+\.json','',nm)
        for r in d['rows']:
            arms.setdefault(arm,{})[(a['task'],a['init0']+r['ep'])]=(int(bool(r['ok'])),r['t'])
    for arm,c in arms.items():
        print(" ",arm,len(c),"succ %.3f"%mean([v[0] for v in c.values()]),"meanT %.0f"%mean([v[1] for v in c.values()]),"inits",sorted({k[1] for k in c}))

    out[g]={a:{f"{k[0]},{k[1]}":v for k,v in c.items()} for a,c in arms.items()}
open("/dev/stderr","w").write("CELLS"+json.dumps(out))
