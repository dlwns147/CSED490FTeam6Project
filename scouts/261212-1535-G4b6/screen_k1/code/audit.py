import json,glob,re,numpy as np,math
def load(g):
    o={}
    for f in glob.glob(g+'/*.json'):
        d=json.load(open(f)); m=re.search(r'_(\w{5})_sc(\d+)_t(\d+)',f)
        o[(m.group(1),int(m.group(3)),int(m.group(2)))]=d['rows'][0]
    return o
A=load('g338');B=load('g339');C=load('g380')
ident=lambda a,b: a['tr'][0][:12]==b['tr'][0][:12] and a['poi']==b['poi'] and a['z0']==b['z0']
print('start identical sim vs board g339:',sum(ident(A[(k[0],k[1],5000)],B[k]) for k in B),'/210')
print('start identical g380 vs g339:',sum(ident(B[(k[0],k[1],5000)],v) for k,v in C.items()),'/',len(C))
el={};mt={}
for l in open('el.txt'):
    p=l.split()
    if len(p)==2: el[p[0]]=float(p[1])
for l in open('mt.txt'):
    p=l.split()
    if len(p)==2: mt[p[0]]=int(p[1])
def stats(name,x): x=np.array(x);print(name,len(x),'median %.1f p90 %.1f mean %.1f'%(np.median(x),np.percentile(x,90),x.mean()))
cells60=[k for k in C]
nm=lambda g,k,s: f"{g}/{'sim' if g=='g338' else 'pi'}bcallSp_{k[0]}_sc{s}_t{k[1]}.log"
stats('g338 elapsed all210',[el[nm('g338',k,5000)] for k in B])
stats('g339 elapsed all210',[el[nm('g339',k,5000)] for k in B])
ck=sorted({(k[0],k[1]) for k in C})
stats('g339 elapsed on the 60 L/R cells',[el[nm('g339',k,5000)] for k in ck])
stats('g380 elapsed',[el[nm('g380',k,k[2])] for k in C])
for fam in ['Langu','Robot']:
    stats('g339 '+fam,[el[nm('g339',k,5000)] for k in ck if k[0]==fam]);stats('g380 '+fam,[el[nm('g380',k,k[2])] for k in C if k[0]==fam])
def gaps(g):
    t=sorted(v for k,v in mt.items() if k.startswith(g)); d=np.diff(t); return t,d
for g in ['g339','g380']:
    t,d=gaps(g); print(g,'wall per episode (mtime span/n) %.1f s; gap median %.1f p90 %.1f'%((t[-1]-t[0])/(len(t)-1),np.median(d),np.percentile(d,90)))
# per-cell draws
cells=sorted(B)
draws={}
for k in cells:
    draws[k]={'b':[int(B[k]['ok'])],'f':[int(A[(k[0],k[1],5000)]['ok'])]}
for k,v in C.items(): draws[(k[0],k[1],5000)]['b'].append(int(v['ok'])) if (k[0],k[1],5000) in draws else 0
fam=sorted({k[0] for k in cells})
print('family sim/board g339 succ:',{f:(sum(draws[k]['f'][0] for k in cells if k[0]==f),sum(draws[k]['b'][0] for k in cells if k[0]==f)) for f in fam})
# null variance parameters from the 60 L/R cells with total draws>=4
est=[];est1=[];rows=[]
for k in cells:
    d=draws[k]['b']+draws[k]['f']
    n=len(d);kk=sum(d)
    if k[0] in('Langu','Robot') and n>=4:
        est.append(math.comb(kk,2)*math.comb(n-kk,2)/math.comb(n,4)*4)   # E[(2p(1-p))^2]
        est1.append(2*kk*(n-kk)/(n*(n-1))*1.0)                        # unbiased 2p(1-p)
        rows.append(n)
print('cells with >=4 draws (all-system pooled):',len(est),'mean draws',np.mean(rows))
print('L/R: E[2p(1-p)] = %.3f  E[(2p(1-p))^2] = %.3f'%(np.mean(est1),np.mean(est)))
# discordance g339 vs g338 per family
dis={f:sum(draws[k]['b'][0]!=draws[k]['f'][0] for k in cells if k[0]==f) for f in fam};print('sim-vs-board disagreements by family',dis,sum(dis.values()))
# board-vs-board flips on 60 cells
fl=[(draws[k]['b'][0]!=x) for k in cells for x in draws[k]['b'][1:]]
print('board-board flips (g339 vs g380 draws):',sum(fl),'/',len(fl), '= %.3f'%np.mean(fl))
fl2=[(draws[k]['f'][0]!=x) for k in cells for x in draws[k]['b'][1:]]
print('sim-board flips (g338 vs g380):',sum(fl2),'/',len(fl2),'= %.3f'%np.mean(fl2))
# L/R disagreement g339 vs g338 on those 60
lr=[k for k in cells if k in {(a,b,5000) for a,b in ck}]
print('L/R 60 cells: sim vs g339 disagree',sum(draws[k]['b'][0]!=draws[k]['f'][0] for k in lr))
json.dump({'EsdL':float(np.mean(est1)),'Esd2L':float(np.mean(est)),'lr_n':len(est)},open('par.json','w'))
