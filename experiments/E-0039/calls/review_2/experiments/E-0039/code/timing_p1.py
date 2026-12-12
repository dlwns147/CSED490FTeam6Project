# E-0039 p1 timing check from E-0038 p2 raw traces (read-only). usage: python timing_p1.py > results/probes/p1_timing.md
import json,numpy as np
R='experiments/E-0038/results/raw/p2/out'; E_,D_=8,2
cases=['Objec_t1947','Robot_t432','Senso_t1463','Backg_t15','Camer_t'+__import__('sys').argv[1] if len(__import__('sys').argv)>1 else 'Backg_t15']
def load(arm,p,c):
    d=json.load(open(f'{R}/p2m_{arm}_p{p}/{c}.json')); return d,d['rows'][0],np.load(f'{R}/p2m_{arm}_p{p}/{c}.act.npy')
print('| case | arm | pair | ok | t(steps) | cap(282) | decisions ninf | holds | acts | acts/decision | inferred request ticks (first 4 ... last) | inferred applied ticks (first 3) | grip close cmd first t | grip open after close (t) | t_lift | first_close t | t_ok | seeds client/reset |')
print('|'+'---|'*18)
sched={}
for c in cases:
    for p in (1,2):
        for arm in ('hef','float'):
            d,r,A=load(arm,p,c); tr=np.array(r['tr']); g=tr[:,7]; cl=np.where(g>0)[0]; fc=int(tr[cl[0],0]) if len(cl) else None
            op=None
            if len(cl):
                after=np.where((g<=0)&(np.arange(len(g))>cl[0]))[0]; op=int(tr[after[0],0]) if len(after) else None
            n=r['ninf']; req=[i*(E_) for i in range(n)]; app=[q+D_ for q in req]
            sched[(c,p,arm)]=(r['t'],r['ninf'],r['holds'],r['acts'])
            print(f"| {c} | {arm} | {p} | {r['ok']} | {r['t']} | {r['t']>=282 and not r['ok']} | {n} | {r['holds']} | {r['acts']} | {r['acts']/n:.2f} | {req[:4]}..{req[-1]} | {app[:3]} | {fc} | {op} | {r['t_lift']} | {r['first_close']['t'] if r.get('first_close') else None} | {r['t_ok']} | {d['args']['seed']}/{d['args']['reset_seed']} |")
print('\nHEF vs float, same seed: first decision chunk (16x7 actions) and trace divergence')
print('| case | pair | max abs diff first chunk (first 8 steps, 7 dims) | first step the action trace differs | steps hef/float | decisions hef/float |')
print('|---|---|---|---|---|---|')
for c in cases:
    for p in (1,2):
        dh,rh,Ah=load('hef',p,c); df,rf,Af=load('float',p,c); th=np.array(rh['tr']); tf=np.array(rf['tr']); m=min(len(th),len(tf)); diff=np.where(np.abs(th[:m,12:15]-tf[:m,12:15]).max(1)>0)[0]
        print(f"| {c} | {p} | {np.abs(Ah[0,:8]-Af[0,:8]).max():.4f} | {int(diff[0]) if len(diff) else 'none'} | {rh['t']}/{rf['t']} | {rh['ninf']}/{rf['ninf']} |")
print('\nschedule check: applied-action tick schedule (decisions, holds) HEF vs float, same case and pair')
bad=[]
for (c,p,arm),v in sched.items():
    if arm=='hef':
        f=sched[(c,p,'float')]
        # schedule depends only on step count: ninf=ceil(t/8), holds=2 unless early end
        print(f"- {c} pair {p}: hef (t,ninf,holds,acts)={v}, float={f}; ninf==ceil((t-d)/E): hef {v[1]==-(-(v[0]-2)//8)}, float {f[1]==-(-(f[0]-2)//8)}; holds==2 both: {v[2]==2 and f[2]==2}")
