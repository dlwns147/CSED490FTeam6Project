# Same starts, our policy on the real Pi against the GPU run with a fixed delay. usage: pro_agree.py PI_DIR GPU_DIR [arm]
import sys,glob,os,json,statistics as S
P,G,a=sys.argv[1],sys.argv[2],(sys.argv[3:] or ['ours'])[0]; R=lambda f:(lambda r:(bool(r['ok']),(r['t_ok'] or 0)/20))(json.load(open(f))['rows'][0])
n=[os.path.basename(f) for f in glob.glob(f'{P}/{a}_*_r?.json') if os.path.exists(f'{G}/{os.path.basename(f)}')]; v={x:(R(f'{P}/{x}'),R(f'{G}/{x}')) for x in n}
for k in('all','object','lan','swap'):
    w=[y for x,y in v.items() if k=='all' or x.rsplit('_',3)[1]==k]
    if not w: continue
    t=[[y[i][1] for y in w if y[i][0]] for i in(0,1)]
    print(f'{a} {k:6s} starts {len(w):3d}  Pi {len(t[0])}  GPU {len(t[1])}  only Pi {sum(y[0][0] and not y[1][0] for y in w)}  only GPU {sum(y[1][0] and not y[0][0] for y in w)}  median s {[round(S.median(x),1) if x else None for x in t]}')
