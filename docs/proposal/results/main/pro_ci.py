# Paired differences in success between policies on the same starts, 95% interval from resampling tasks (suite x kind x task), 20,000 draws. usage: pro_ci.py DIR
import sys,glob,os,json,re,random
D={}
for f in glob.glob(sys.argv[1]+'/*_r?.json'):
    a,s,k,t,r=re.match(r'(\w+?)_(spatial|object|10)_(object|lan|swap)_t(\d)_r(\d)',os.path.basename(f)).groups()
    if k!='swap': D.setdefault(a,{})[(s,k,t,r)]=int(json.load(open(f))['rows'][0]['ok'])
random.seed(20261220)
for a,b in(('ours','turbo'),('ours','smol')):
    if a not in D or b not in D: continue
    for nm,sel in(('all',lambda q:1),('object',lambda q:q[1]=='object'),('lan',lambda q:q[1]=='lan'),('spatial',lambda q:q[0]=='spatial'),('object suite',lambda q:q[0]=='object'),('10',lambda q:q[0]=='10')):
        G={}
        for q in D[a]:
            if q in D[b] and sel(q): G.setdefault(q[:3],[]).append(D[a][q]-D[b][q])
        g=list(G.values()); n=sum(map(len,g)); x=[]
        if not n: continue
        for _ in range(20000 if nm=='all' else 4000):
            w=random.choices(g,k=len(g)); x.append(sum(map(sum,w))/sum(map(len,w)))
        x.sort(); print(f'{a}-{b} {nm:13s} n {n}  {100*sum(map(sum,g))/n:+.1f} pp [{100*x[int(.025*len(x))]:+.1f}, {100*x[int(.975*len(x))]:+.1f}]')
