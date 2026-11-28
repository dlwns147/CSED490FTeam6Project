# P-JD (QUEUE 2026-11-27 12:39): reaction to a sudden target displacement (rt_eval_exp.py --jump), per arm and between two arms.
#   python jump_react.py ARM [ARM2]   (ARM = path prefix under /SSD/dl_imp_vla/rt, e.g. g234/oursSp_jmp)
# Per episode (traced): trigger step tj, direction u, information latency IL = tinfo - tj (first plan from a post-jump frame),
# reaction time RT = first step >= tj with (hand_xy(t) - hand_xy(tj)) . u >= 3 cm (never -> inf, censored), response = RT - IL.
# With ARM2: median RT difference ARM - ARM2 with a cluster bootstrap over (seed, task) cells (inf kept: medians are robust to censoring
# as long as < half the episodes are censored; the share censored is printed). inf is stored as 999 so percentiles stay defined;
# a printed 999 means 'not reached'. RT can be <= IL when the hand was already moving along u: the ghost arm (phantom u) is the null.
import sys,json,glob,collections,numpy as np
R='/SSD/dl_imp_vla/rt/'
def load(pat):
    E=[]
    for f in sorted(glob.glob(R+pat+'_sc*_t*.json')):
        sc,t=f.split('_sc')[-1].split('_t'); k=(int(sc),int(t.split('.')[0]))
        for r in json.load(open(f))['rows']:
            J=r.get('jump') or {}; tj=J.get('t'); rt=il=999.0
            if tj is not None and J.get('u') is not None:
                u=np.array(J['u']); tr={x[0]:x for x in r['tr']}; h0=np.array(tr[tj][4:6])
                for s in range(tj,r['t']):
                    if s in tr and (np.array(tr[s][4:6])-h0)@u>=0.03: rt=s-tj; break
                if J.get('tinfo') is not None: il=J['tinfo']-tj
            fc=r.get('first_close'); phase='ok' if r['ok'] else ('no_close' if fc is None else ('no_lift' if r['t_lift'] is None else 'drop/place'))
            E.append(dict(k=k,ok=r['ok'],trig=tj is not None,moved=bool(J.get('moved')),rt=rt,il=il,resp=rt-il,phase=phase,t_ok=r['t_ok'],
                          ok_after=(r['ok'] and tj is not None)))
    return E
def summ(pat,E):
    rt=np.array([e['rt'] for e in E if e['trig']]); il=np.array([e['il'] for e in E if e['trig']]); rs=np.array([e['resp'] for e in E if e['trig'] and e['rt']<999 and e['il']<999])
    ph=collections.Counter(e['phase'] for e in E); n=len(E)
    print(f"{pat}: n {n}, success {100*np.mean([e['ok'] for e in E]):.1f}, triggered {100*np.mean([e['trig'] for e in E]):.1f}%, moved {100*np.mean([e['moved'] for e in E]):.1f}%")
    if len(rt): print(f"  RT median {np.median(rt):.1f} (p25 {np.percentile(rt,25):.1f}, p75 {np.percentile(rt,75):.1f}), censored {100*np.mean(rt>=999):.1f}%;"
                      f" IL median {np.median(il[il<999]) if (il<999).any() else np.nan:.1f} [min {il[il<999].min() if (il<999).any() else np.nan:.0f}, max {il[il<999].max() if (il<999).any() else np.nan:.0f}];"
                      f" response (RT-IL) median {np.median(rs) if len(rs) else np.nan:.1f}")
    print('  phases:',', '.join(f"{k} {100*v/n:.1f}%" for k,v in sorted(ph.items())))
A=sys.argv[1]; EA=load(A); summ(A,EA)
if len(sys.argv)>2:
    B=sys.argv[2]; EB=load(B); summ(B,EB)
    CA=collections.defaultdict(list); CB=collections.defaultdict(list)
    for e in EA:
        if e['trig']: CA[e['k']].append(e['rt'])
    for e in EB:
        if e['trig']: CB[e['k']].append(e['rt'])
    K=sorted(set(CA)&set(CB)); rng=np.random.default_rng(0)
    d=lambda ks:np.median(sum((CA[k] for k in ks),[]))-np.median(sum((CB[k] for k in ks),[]))
    bs=[d([K[i] for i in rng.integers(0,len(K),len(K))]) for _ in range(5000)]; bs=np.array(bs); bs=bs[np.abs(bs)<500]
    lo,hi=np.percentile(bs,[2.5,97.5]) if len(bs) else (np.nan,np.nan)
    print(f"median RT {A} - {B}: {d(K):+.1f} steps [{lo:+.1f}, {hi:+.1f}] ({len(K)} clusters; {len(bs)} resamples with both medians reached)")
