# p2: repro test jobs (one cell, HEF) and single-client timing jobs (3 cells, each arm)
import json
W='/SSD/dl_imp_vla/work/E-0038'; cells=json.load(open(f'{W}/p2_cells.json'))
f,t,_=cells[0]
L=lambda t,seed,rst,out: f"--policy pi --dauto 0 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task {t} --eps 1 --reset-seed {rst} --seed {seed} --init0 40 --dev cuda:0 --trace 1 --out OUT/{out}.json"
tests=[L(t,7101,5101,'rep_A1'),L(t,7101,5101,'rep_A2'),L(t,7101,5999,'rep_Breset'),L(t,7999,5101,'rep_Cseed')]
open(f'{W}/p2_repro.jobs','w').write('\n'.join(tests)+'\n')
sc=[cells[i] for i in (3,12,21)]
for arm in ('hef','float'): open(f'{W}/p2_single_{arm}.jobs','w').write('\n'.join(L(t,7101,5101,f'{f}_t{t}') for f,t,_ in sc)+'\n')
print('repro cell',f,t,'single',sc)
