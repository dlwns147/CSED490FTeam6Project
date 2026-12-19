# Recounts every success number of the proposal from the raw episode files (raw/<run>/<arm>_..._t<task>.json). python3 docs/proposal/results/summary.py
import json,glob,os,re,collections,statistics as st
D=os.path.dirname(os.path.abspath(__file__))+'/raw/'; A=collections.defaultdict(list); X={}
for f in sorted(glob.glob(D+'*/*.json')):
    g=f.split('/')[-2]; arm=re.sub(r'_rand.*|_sc\d.*','',os.path.basename(f)); d=json.load(open(f))
    if 'rows' not in d: continue
    A[g,arm]+=d['rows']; a=d['args']; X[g,arm]=(a['suite'],a['policy'],a['v'],a['d'],a['E'],a['mode'])
print('run|arm|suite|policy|cm/s|delay|E|mode|success|n|%|median s to success|per min (failure 60 s)')
for k,r in sorted(A.items()):
    ok=[x for x in r if x['ok']]; t=[x['t']*.05 for x in ok]
    print('|'.join(map(str,(*k,*X[k],len(ok),len(r),round(100*len(ok)/len(r),1),round(st.median(t),2) if t else '-',round(60*len(ok)/(sum(t)+60*(len(r)-len(ok))),2) if r else '-'))))
