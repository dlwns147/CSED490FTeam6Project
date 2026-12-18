import pandas as pd
df=pd.read_csv('experiments/E-0042/results/probes/p1_rows.csv')
w=df[df.rel_within10==True]
rows=[]
for k,x in df.groupby('task'):
    ww=x[x.rel_within10==True]
    rows.append((k,len(x),int(x.t_rel.notna().sum()),len(ww),int(ww.post_strict.sum()),int(ww.post_2.sum()),int(x.elig_strict.sum()),int(x.elig_two.sum()),int(x.ok.sum())))
print('task|n|first lifted releases|(a) within 10 ticks of reversal|(b) strict post-rev req|(b) >=2 ticks|(c) elig strict|(c) elig 2-tick|success')
for r in rows: print('|'.join(map(str,r)))
print(w.groupby('ok').agg(n=('ep','size'),b=('post_strict','mean')))
print(w.off_support_at_rel.value_counts().to_dict()); o=w[w.off_support_at_rel==True]; print('offsupport (b) strict',o.post_strict.mean(),len(o))
print(pd.crosstab(w.gap,w.post_strict))
print('release rate by ok',df.groupby('ok').t_rel.apply(lambda s:s.notna().mean()).to_dict())
print('median reversals toward carried while held',df.n_rev_toward_held.median())
