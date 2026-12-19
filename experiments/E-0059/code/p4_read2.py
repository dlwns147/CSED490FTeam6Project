# E-0059 p4 part 2 reader: 2a (reset repeats of 1807 / 1811 and fresh envs) and 2b (settled scene of all 280 cells in our stack and in the release env). run from the project root; needs results/probes/p4/part2a.json, settle_*.json
import json,glob,collections,numpy as np
E='experiments/E-0059/'; P=E+'results/probes/'; D=P+'p4/'; out=[]; pr=lambda *a: out.append(' '.join(str(x) for x in a))
pr('## Part 2a — second reset and fresh environments')
try:
    j=json.load(open(D+'part2a.json')); pr(f'- MuJoCo {j["mujoco"]}; reset path of LiberoEnv (reset, set_init_state, 10 no-op steps), seed 5000; A = one env, 4 resets in a row; B = 5 fresh envs, one reset each')
    for k,r in j['cells'].items():
        mx=lambda L:[round(max(d.values()),5) for d in L]
        pr(f'- cell {k} ({r["name"]}): A, resets 2-4 against reset 1: max object-position difference after set_init_state (before the waits) {mx(r["A_p0_vs_first"])}, after the 10 waits {mx(r["A_p1_vs_first"])}; B, fresh envs 2-5 against fresh env 1: before waits {mx(r["B_p0_vs_first"])}, after waits {mx(r["B_p1_vs_first"])}; max |qpos| difference after waits A {[round(x,5) for x in r["A_qpos1_maxdiff_vs_first"]]}, B {[round(x,5) for x in r["B_qpos1_maxdiff_vs_first"]]}; fresh env 1 vs first env of A (after waits) {round(max(r["A_first_vs_B_first_p1"].values()),5)}')
        w=[(o,round(v,4)) for o,v in sorted(r['A_p1_vs_first'][0].items(),key=lambda x:-x[1]) if v>1e-6]; pr(f'    - objects that differ on the second reset (position, m): {w}; joints with a qpos difference: {[(a,round(b,4)) for a,b in r["A_qpos1_diff_joints"]][:8]}')
except Exception as e: pr('part2a missing',e)
pr('\n## Part 2b — objects away from the release environment\'s settled pose, all 280 cells (no policy)')
def load(k):
    U={}
    for f in sorted(glob.glob(D+f'settle_{k}_*.json')): j=json.load(open(f)); U.update(j['units']); mj=j['mujoco']
    return U,mj
Uo,mo=load('ours'); Ur,mr=load('rel'); cells=json.load(open(E+'results/cells_d1.json')); lst={}
for l in ('panel210','dev70'):
    for x in cells[l]: lst[(x['task'],x['init'])]=(l,x)
pr(f'- stacks: ours MuJoCo {mo}, release MuJoCo {mr}; cells settled: ours {len(Uo)}, release {len(Ur)} of {len(lst)}')
rows=[]
for (t,i),(l,x) in sorted(lst.items()):
    k=f'{t}:{i}'
    if k not in Uo or k not in Ur: continue
    a,b=Uo[k]['p1'],Ur[k]['p1']; d={o:100*float(np.linalg.norm(np.array(a[o][:3])-np.array(b[o][:3]))) for o in a if o in b}; d0={o:100*float(np.linalg.norm(np.array(Uo[k]['p0'][o][:3])-np.array(Ur[k]['p0'][o][:3]))) for o in a if o in b}
    rows.append(dict(task=t,init=i,list=l,family=x['family'],base=x['base'],d=d,d0=d0,keys_equal=set(a)==set(b),maxd=max(d.values()),maxd0=max(d0.values()),obj=max(d,key=d.get)))
pr(f'- object sets equal in both stacks: {sum(r["keys_equal"] for r in rows)} of {len(rows)}; before the waits (init state written): max position difference over cells {max(r["maxd0"] for r in rows):.3f} cm')
for l in ('panel210','dev70'):
    R=[r for r in rows if r['list']==l]; bad=[r for r in R if r['maxd']>1.0]
    pr(f'- {l}: {len(R)} cells compared; cells with an object more than 1 cm from the release pose: {len(bad)}')
    pr('    by family: '+', '.join(f'{f} {sum(r["family"]==f for r in bad)}/{sum(r["family"]==f for r in R)}' for f in sorted({r["family"] for r in R})))
    pr('    by base task: '+', '.join(f'{b} {sum(r["base"]==b for r in bad)}/{sum(r["base"]==b for r in R)}' for b in sorted({r["base"] for r in R})))
    c=collections.Counter(r['obj'] for r in bad); pr(f'    object moved most: {dict(c)}; max distance cm: min {min([r["maxd"] for r in bad] or [0]):.2f}, median {np.median([r["maxd"] for r in bad] or [0]):.2f}, max {max([r["maxd"] for r in bad] or [0]):.2f}')
    pr('    cells: '+', '.join(f'{r["task"]}:{r["init"]} ({r["obj"].replace("akita_black_","").replace("glazed_rim_porcelain_","")} {r["maxd"]:.1f})' for r in bad))
    pr(f'    cells whose largest distance is between 0.5 and 1 cm: {sum(0.5<r["maxd"]<=1.0 for r in R)}; below 0.5 cm: {sum(r["maxd"]<=0.5 for r in R)}')
json.dump(rows,open(D+'part2b_rows.json','w'))
open(P+'p4_part2_tables.md','w').write('\n'.join(out)); print('\n'.join(out))
