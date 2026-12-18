import numpy as np,json
P=json.load(open('experiments/E-0039/manifest/panel.json'))['scenes']; N=len(P); base=[s['base_task'] for s in P]
def gen_noise(rng):  # base outcome per scene (rate .7), each execution flips w.p. .05 independently, same in both arms: V=0
    b=rng.random(N)<.7; return {(a,p):b^(rng.random(N)<.05) for a in('hef','float') for p in(1,2)}, 0.0
def gen_shift(rng):  # every scene p_float=.9, p_hef=.7: constant d=-.2, V=0
    return {(a,p):rng.random(N)<(.9 if a=='float' else .7) for a in('hef','float') for p in(1,2)}, 0.0
def gen_diffuse(rng):  # d_i=+-sqrt(.08) balanced within each base task (V=.08 exactly), p_float=.5 +- so p_hef in [0.217,0.783]
    d=np.zeros(N)
    for g in set(base):
        ix=[i for i in range(N) if base[i]==g]; s=np.array([1,-1]*(len(ix)//2+1))[:len(ix)]; rng.shuffle(s); d[ix]=s*np.sqrt(.08)
    pf=.5; ph=pf+d; return {(a,p):rng.random(N)<(pf if a=='float' else ph) for a in('hef','float') for p in(1,2)}, float(np.var(d))
def gen_conc(rng):  # 17 deterministic flips in one task (9 HEF-only successes, 8 float-only), all other scenes deterministic equal outcome 1
    g=sorted(set(base))[0]; ix=[i for i in range(N) if base[i]==g]; assert len(ix)>=17
    yh=np.ones(N,bool); yf=np.ones(N,bool)
    for j,i in enumerate(ix[:17]):
        if j<9: yh[i]=True; yf[i]=False
        else: yh[i]=False; yf[i]=True
    d=yh.astype(float)-yf; return {(a,p):(yh if a=='hef' else yf) for a in('hef','float') for p in(1,2)}, float(np.var(d))
def gen_zero(rng): return {(a,p):np.ones(N,bool) for a in('hef','float') for p in(1,2)}, 0.0
