# One job generator (extra args come after the defaults, so they override them; --out stays last for the log name)
# for rt_eval batches (queue rule): scene seeds always map to their init states.
#   python gen_jobs.py NAME 'ckpts' 'cells' 'scenes' 'extra args' [--tag-fmt]   -> /SSD/dl_imp_vla/rt/NAME.jobs
#   e.g. gen_jobs.py g63 si2_x4dn3.pt,si2_x4dn3_s1.pt,si2_x4dn3_s2.pt rand:10,tri:0 1000,2000,3000,4000 '--d 0'
import sys,os
SCENE={1000:0,2000:5,3000:10,4000:15}   # scene seed -> --init0 (the convention since g40)
name,cks,cells,scenes,extra=sys.argv[1:6]; tag=extra.replace('--','').replace(' ','')
D=f'/SSD/dl_imp_vla/rt/{name}'; os.makedirs(D,exist_ok=True); J=[]
for si,ck in enumerate(cks.split(',')):
    for c in cells.split(','):
        belt,v=c.split(':')
        for sc in map(int,scenes.split(',')):
            for t in range(10):
                J.append(f'--policy sp --ckpt {ck} --belt {belt} --v {v} --E 8 --d 2 --mode async --nfe 4 --rel 0.03 --task {t} --eps 5 --seed {sc} --init0 {SCENE[sc]} {extra} --dev cuda:{len(J)%4} --out {D}/{tag}_{belt}_v{v}_s{si}_sc{sc}_t{t}.json')
open(f'{D}.jobs','w').write('\n'.join(J)+'\n'); print(len(J),'jobs ->',f'{D}.jobs')
