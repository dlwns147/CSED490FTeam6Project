# E-0038 (c): 10 paired cells (from the development cells), fixed dispatch clock (--dauto 0 --d 2), two noise seeds; jobs files for the 4 chain runs
import json
dev=json.load(open('/SSD/dl_imp_vla/work/E-0038/dev_tasks.json')); cells=[]
for i in (0,1): 
    for f in dev: 
        if len(cells)<10 and (f,dev[f][i]) not in cells and (i==0 or f in ('Robot','Langu','Camer')): cells.append((f,dev[f][i]))
print(cells)
for s in (6201,6302):
    open(f'/SSD/dl_imp_vla/work/E-0038/c_s{s}.jobs','w').write('\n'.join(f"--policy pi --dauto 0 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task {t} --eps 1 --reset-seed 5000 --seed {s} --init0 40 --dev cuda:0 --trace 1 --out OUT/{f}_t{t}.json" for f,t in cells)+'\n')
