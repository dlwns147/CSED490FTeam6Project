# E-0039: jobs files for the chains. usage (from experiments/E-0039): python code/gen_jobs39.py
# Chain order: random.Random(20261213).shuffle of [hef_r1,float_r1,hef_r2,float_r2]; scene order: random.Random(20261213).shuffle of the panel scenes (same order in every chain).
# Smoke: 2 scenes (first Backg, first Robot of the panel), chains s_<arm>_r<pair> for both pairs plus reference chains (E-0038 unmodified runner) ref_<arm>_r1.
import json,random
P=json.load(open('manifest/panel.json'))['scenes']
def line(s,r): return f"--policy pi --dauto 0 --suite libero_spatial --v 0 --E 8 --d 2 --mode async --nfe 4 --task {s['task']} --eps 1 --reset-seed {s['pairs'][str(r)]['reset_seed']} --seed {s['pairs'][str(r)]['client_seed']} --init0 {s['init']} --dev cuda:0 --trace 1 --out OUT/{s['family']}_t{s['task']}_i{s['init']}.json"
order=random.Random(20261213); sc=list(P); order.shuffle(sc)
ch=[(a,r) for a in('hef','float') for r in(1,2)]; random.Random(20261213).shuffle(ch)
def w(tag,scenes,r): open(f'code/jobs/{tag}.jobs','w').write('\n'.join(line(s,r) for s in scenes)+'\n')
for a,r in ch: w(f'{a}_r{r}',sc,r)
open('code/jobs/full.chains','w').write(''.join(f'{a}_r{r} {a} full\n' for a,r in ch))
sm=[next(s for s in P if s['family']=='Backg'),next(s for s in P if s['family']=='Robot')]
for a in('hef','float'):
    for r in(1,2): w(f's_{a}_r{r}',sm,r)
    w(f'ref_{a}_r1',sm,1)
sch=[(a,r) for a,r in ch]
open('code/jobs/smoke.chains','w').write(''.join(f's_{a}_r{r} {a} smoke\n' for a,r in sch)+''.join(f'ref_{a}_r1 {a} ref\n' for a in('hef','float')))
json.dump({'chain_order':[f'{a}_r{r}' for a,r in ch],'smoke_scenes':[(s['family'],s['task'],s['init']) for s in sm]},open('code/jobs/order.json','w'))
print(ch,[(s['family'],s['task'],s['init']) for s in sm])
