# E-0038 p1: choose development cells (non-panel tasks of each Plus Spatial family, init 40) and write the jobs file
import json,re,os,collections,random,torch
S='/SSD/dl_imp_vla'; B=f'{S}/bench/libero_plus/libero/libero'
d=json.load(open(f'{B}/benchmark/task_classification.json'))['libero_spatial']
names=json.load(open(f'{S}/rt/g339_names.json'))
Z=torch.load(f'{S}/handover/part1/t2_ours_para_t_pi_full.pt',map_location='cpu',weights_only=False)
print('para_t names==g339 names',Z['names']==names,'T',tuple(Z['T'].shape),'Is',float(Z['Is']),'src',Z['src'])
panel=collections.defaultdict(list)
for l in open(f'{S}/rt/g339.jobs'):
    m=re.search(r'--task (\d+).*pibcallSp_(\w+)_sc',l); panel[m.group(2)].append(int(m.group(1)))
cat={f:collections.Counter(d[t]['category'] for t in v).most_common(1)[0][0] for f,v in panel.items()}
random.seed(38); J=[]; dev={}
for f,c in cat.items():
    pool=list(panel[f])  # the board's text table (g339_names) only holds the panel's 210 instructions + the 40 LIBERO ones: dev cells = panel tasks at dev init 40 (panel cells use init 0)
    if f=='Langu':
        def lang(i):
            p=f"{B}/bddl_files/libero_spatial/{d[i]['name']}.bddl"
            if not os.path.exists(p): return None
            m=re.search(r'\(:language ([^\n]*)\)',open(p).read()); return m.group(1).strip() if m else None
        pool=[i for i in pool if lang(i) in names]; print('Langu non-panel tasks with instruction in names:',len(pool))
        if not pool: pool=list(panel[f]); print('Langu: using panel tasks (their instructions are in the names list) at dev init 40')
    dev[f]=sorted(random.sample(pool,min(6,len(pool)))); print(f,c,len(pool),dev[f])
for fi,(f,ts) in enumerate(dev.items()):  # client --seed = 6100 + family index: it reaches the server in the request (sd = seed*1000003+ep), so a dumped request carries its family
    for t in ts: J.append(f"--policy pi --dauto 1 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task {t} --eps 1 --reset-seed 5000 --seed {6100+fi} --init0 40 --dev cuda:0 --trace 1 --out OUT/{f}_t{t}.json")
open('/SSD/dl_imp_vla/work/E-0038/dev.jobs','w').write('\n'.join(J)+'\n'); json.dump(dev,open('/SSD/dl_imp_vla/work/E-0038/dev_tasks.json','w')); print(len(J))
