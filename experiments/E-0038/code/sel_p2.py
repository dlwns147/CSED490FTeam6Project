# p2: 30 dev cells: panel tasks at dev init 40, balanced over 7 families (4,4,4,4,4,5,5), each of the 10 base tasks 3 times; writes cells + 4 jobs files
import json,re,collections,random
S='/SSD/dl_imp_vla'; B=f'{S}/bench/libero_plus/libero/libero'; W=f'{S}/work/E-0038'
d=json.load(open(f'{B}/benchmark/task_classification.json'))['libero_spatial']
names=set(json.load(open(f'{S}/rt/g339_names.json')))
panel=collections.defaultdict(list)
for l in open(f'{S}/rt/g339.jobs'):
    m=re.search(r'--task (\d+).*pibcallSp_(\w+)_sc',l); panel[m.group(2)].append(int(m.group(1)))
base=lambda t: re.match(r'pick_up_the_black_bowl_(.*?)_and_place_it_on_the_plate',d[t]['name']).group(1)
bases=sorted({base(t) for v in panel.values() for t in v}); print(len(bases),bases)
fams=sorted(panel); quota={f:(5 if f in('Robot','Senso') else 4) for f in fams}
random.seed(3802); cnt=collections.Counter(); cells=[]
for f in fams:
    pool=list(panel[f]); random.shuffle(pool); pick=[]
    for _ in range(quota[f]):
        pool.sort(key=lambda t:(cnt[base(t)]+random.random()*0.1)); t=pool.pop(0); pick.append(t); cnt[base(t)]+=1
    cells+= [(f,t,base(t)) for t in sorted(pick)]
print(len(cells),cnt)
json.dump(cells,open(f'{W}/p2_cells.json','w'))
# pairs: pair r has client seed and reset seed of its own
SEED={1:7101,2:7202}; RST={1:5101,2:5202}
def line(f,t,r): return f"--policy pi --dauto 0 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task {t} --eps 1 --reset-seed {RST[r]} --seed {SEED[r]} --init0 40 --dev cuda:0 --trace 1 --out OUT/{f}_t{t}.json"
rng=random.Random(20261213); chains=[('hef',1),('hef',2),('float',1),('float',2)]; rng.shuffle(chains); print('chain order',chains)
for arm,r in chains:
    cs=list(cells); rng.shuffle(cs)
    open(f'{W}/p2_{arm}_p{r}.jobs','w').write('\n'.join(line(f,t,r) for f,t,_ in cs)+'\n')
json.dump(chains,open(f'{W}/p2_order.json','w'))
