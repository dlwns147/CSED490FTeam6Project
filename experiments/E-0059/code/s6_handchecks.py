# E-0059 p1 step 6: hand checks (identity mark, a paired cell, interval code with known answers) + the planned intervals applied to the real E-0029 pairs
import ast,json,re,numpy as np,itertools,math
S='/login-scratch/claude-9112/s/112756390373/scratchpad/'; L=[]
def pr(*a): L.append(' '.join(str(x) for x in a)); print(L[-1])
# 1. identity mark: task 984 (Language, base between_the_plate_and_the_ramekin)
marks=json.load(open(S+'rec/marks.json')); pr('## 1 identity mark, task 984'); pr('marks(984,0):',marks.get('984_0'))
j=[l for l in open(S+'jobs/g375.jobs') if '--task 984 ' in l][0]; pr('by hand, g375.jobs line:',re.search(r'--task 984.*?--init0 0',j).group(0),'| --rec',re.search(r'--rec (\S+)',j).group(1))
t=json.load(open(S+'jobs/turbo_ft/bcall_text_para.json')); pr('bcall_text_para dagger_sp_para has key 984:','984' in t['dagger_sp_para'],'; g339 panel contains 984:',any('--task 984 ' in l for l in open(S+'jobs/g339.jobs')))
pr('marks(15,0):',marks.get('15_0'),'| marks(15,1):',marks.get('15_1','none'),'(task 15 is a g339 panel Background variant: eval at init 0, dev at 40, E-0049 at its fresh init; hand: g339.jobs has --task 15 --init0 0 --eps 1)')
# 2. paired cell: task 167 (E-0029 audit: new lifted at 57 and failed; BCall lifted at 56, succeeded at 90)
pt=json.load(open(S+'rec/g379.json')); bc=json.load(open(S+'rec/ref_g339.json'))
for d,n in ((pt,'ours g379'),(bc,'BCall ref_g339')):
    k=[k for k,v in d.items() if v['task']==167][0]; pr('## 2 paired cell task 167',n,d[k]['rows'][0])
pr('audit text: new lifted at step 57, failed after 280 actions; BCall lifted at 56, succeeded at 90 (t_ok counts ticks incl. 2 holds in the record)')
# 3. interval code: take the production function out of s4_precision.py by ast and run it on cases with known answers
src=open('experiments/E-0059/code/s4_precision.py').read(); tree=ast.parse(src)
fn=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='interval'][0]
ns=dict(np=np,rng=np.random.default_rng(20261201)); exec(compile(ast.Module([fn],[]),'s4','exec'),ns); interval=ns['interval']
def case(good_b,nb=200000,good_f=None):
    d=np.zeros((1,7,10,3)); d[:,:,:good_b,:]=1.0   # +1 on every cell of the first good_b base tasks (all families)
    pt,ib,iff=interval(d.reshape(1,210),nb,2.5,97.5); return float(pt[0]),ib[:,0],iff[:,0]
pr('## 3 interval code, cases with known answers (200000 draws)')
pr('a) all cells +1: expect point 1, base [1,1], family [1,1]:',case(10))
pr('b) 6 of 10 base tasks +1 (every family): expect point 0.6; base cluster means 6 ones, 4 zeros: exact 2.5% quantile of Binomial(10,0.6)/10 follows')
cdf=0;q=None
for k in range(11):
    cdf+=math.comb(10,k)*0.6**k*0.4**(10-k)
    if cdf>=0.025: q=k/10;break
cdf=0
for k in range(11):
    cdf+=math.comb(10,k)*0.6**k*0.4**(10-k)
    if cdf>=0.975: qu=k/10;break
pr('   exact lower',q,'exact upper',qu)
pt,ib,iff=case(6); pr('   code: point',pt,'base interval',ib,'| family clusters all equal 0.6 -> expect family [0.6,0.6]:',iff)
pr('c) 2 of 10 base tasks +1: expect lower bound 0 (P(no good cluster)=0.9^10=%.3f > 0.025)'%(0.9**10),'code:',case(2)[1])
# 4. the planned intervals on the real E-0029 pairs: ours (board) minus BCall (board), 210 cells, equal-family weights not applied here (cell mean); 20000 draws, seed 20261201
P=json.load(open(S+'rec/pairs.json')); tasks=P['tasks']; d=np.array([P['PT'][str(t)] if str(t) in P['PT'] else P['PT'][t] for t in tasks])-np.array([P['BC'][str(t)] if str(t) in P['BC'] else P['BC'][t] for t in tasks]); 
fam=np.array([P['fam'][str(t)] if str(t) in P['fam'] else P['fam'][t] for t in tasks]); base=np.array([P['base'][str(t)] if str(t) in P['base'] else P['base'][t] for t in tasks])
rng=np.random.default_rng(20261201)
def cl(lbl,nb=20000):
    u=sorted(set(lbl)); idx=[np.where(lbl==x)[0] for x in u]; s=np.array([d[i].sum() for i in idx]); n=np.array([len(i) for i in idx])
    ch=rng.integers(0,len(u),size=(nb,len(u))); est=s[ch].sum(1)/n[ch].sum(1); return np.percentile(est,[2.5,97.5])
pr('## 4 E-0029 pairs (ours - BCall board): point',d.mean(),'(+20 / -5 of 210); resample base tasks once',cl(base),'; resample families once',cl(fam),'(E-0029 audit: equal-family stratified bootstrap [+2.86,+11.43] points)')
open('experiments/E-0059/results/probes/p1_handchecks.md','w').write('\n'.join(L)+'\n')
