# Replays greedy target outputs through exact speculative decoding with cache-sized drafters.
# Costs come from the Pi: one token per step 71 ms, four tokens per step 81 ms (Llama 3.2 1B Q4, 4 threads, short context).
import json,collections,numpy as np,torch,torch.nn as nn,sys,random,time
L=[json.loads(l) for l in open('/SSD/dl_imp_vla/spec_outputs.jsonl')]; random.Random(0).shuffle(L); nt=int(len(L)*.15); te,tr=L[:nt],L[nt:]
print('responses train/test',len(tr),len(te),'tokens',sum(len(x['g']) for x in tr),sum(len(x['g']) for x in te),flush=True)
C1,C4=71.,81.
def replay(draft,theta=None):
    tok=ms=0; hist=[0,0,0,0]; n=0
    for x in te:
        ctx=list(x['p']); g=x['g']; i=0; st=draft.start(ctx) if hasattr(draft,'start') else None
        while i<len(g):
            d,conf=draft(ctx,st)
            if theta is not None and conf<theta: ms+=C1; ctx.append(g[i]); i+=1; tok+=1; continue
            j=0
            while j<min(3,len(d)) and i+j<len(g)-1 and d[j]==g[i+j]: j+=1
            for k in range(j+1): ctx.append(g[i+k])
            i+=j+1; tok+=j+1; ms+=C4; hist[j]+=1; n+=1
    return dict(speedup=C1/(ms/tok),hist=[round(h/max(n,1),3) for h in hist],tok_per_batch=round(sum(k*h for k,h in enumerate(hist))/max(n,1)+1,3),gated_frac=None)
class PLD:
    def __call__(s,ctx,st):
        for n in (3,2):
            pat=ctx[-n:]
            for k in range(len(ctx)-n-1,max(-1,len(ctx)-512),-1):
                if ctx[k:k+n]==pat: return ctx[k+n:k+n+3],(1.0 if n==3 else 0.6)
        return [],0.0
class NGram:
    """Hashed backoff n-gram table of the target's own outputs. Bytes = 8 per entry (key tag + token + confidence)."""
    def __init__(s,cap):
        c=collections.defaultdict(collections.Counter)
        for x in tr:
            q=x['p'][-3:]+x['g']
            for i in range(3,len(q)):
                for n in (1,2,3): c[tuple(q[i-n:i])][q[i]]+=1
        it=sorted(c.items(),key=lambda kv:-sum(kv[1].values()))[:cap]; s.t={k:(v.most_common(1)[0][0],v.most_common(1)[0][1]/sum(v.values())) for k,v in it}; s.bytes=len(s.t)*8; print('ngram entries',len(s.t),'of',len(c),'MB',s.bytes/1e6,flush=True)
    def one(s,ctx):
        for n in (3,2,1):
            r=s.t.get(tuple(ctx[-n:]))
            if r: return r
        return None
    def __call__(s,ctx,st):
        c=list(ctx); d=[]; conf=0.0
        for k in range(3):
            r=s.one(c)
            if not r: break
            if k==0: conf=r[1]
            d.append(r[0]); c.append(r[0])
        return d,conf
class GRU(nn.Module):
    def __init__(s,V,E=64,H=256):
        super().__init__(); s.e=nn.Embedding(V,E); s.g=nn.GRU(E,H,batch_first=True); s.o=nn.Linear(H,E,bias=False); s.b=nn.Parameter(torch.zeros(V))
    def forward(s,x,h=None):
        y,h=s.g(s.e(x),h); return s.o(y)@s.e.weight.T+s.b,h
def train_gru(V=4096,iters=12000,dev='cuda:1'):
    cnt=collections.Counter(t for x in tr for t in x['g']); top=[t for t,_ in cnt.most_common(V-1)]; mp={t:i+1 for i,t in enumerate(top)}; inv={i+1:t for i,t in enumerate(top)}
    enc=lambda a:torch.tensor([mp.get(t,0) for t in a],device=dev)
    seqs=[enc(x['p'][-16:]+x['g']) for x in tr]; ns=[16 if len(x['p'])>=16 else len(x['p']) for x in tr]
    m=GRU(V).to(dev); op=torch.optim.AdamW(m.parameters(),2e-3); sch=torch.optim.lr_scheduler.CosineAnnealingLR(op,iters); t0=time.time()
    for it in range(iters):
        b=[seqs[i] for i in np.random.randint(0,len(seqs),64)]; mx=min(160,max(len(q) for q in b)); X=torch.zeros(64,mx,dtype=torch.long,device=dev); M=torch.zeros(64,mx,dtype=torch.bool,device=dev)
        for i,q in enumerate(b): q=q[:mx]; X[i,:len(q)]=q; M[i,:len(q)]=True
        lo,_=m(X[:,:-1]); l=nn.functional.cross_entropy(lo[M[:,1:]],X[:,1:][M[:,1:]]); op.zero_grad(); l.backward(); op.step(); sch.step()
        if it%3000==0: print('gru',it,round(l.item(),3),round(time.time()-t0),flush=True)
    print('gru params',sum(p.numel() for p in m.parameters()),flush=True); return m.cpu().eval(),mp,inv
class GRUDraft:
    def __init__(s,m,mp,inv): s.m,s.mp,s.inv=m,mp,inv
    @torch.no_grad()
    def __call__(s,ctx,st):
        x=torch.tensor([[s.mp.get(t,0) for t in ctx[-48:]]]); lo,h=s.m(x); d=[];conf=0.
        for k in range(3):
            p=lo[0,-1].softmax(-1); p[0]=0; a=int(p.argmax());
            if k==0: conf=float(p[a])
            d.append(s.inv[a]); lo,h=s.m(torch.tensor([[a]]),h)
        return d,conf
res={}
for nm,dr in [('prompt-lookup',PLD()),('ngram 2MB',NGram(250000)),('ngram 256KB',NGram(32000))]:
    for th in [None,.3,.5,.7,.9]:
        r=replay(dr,th); res[f'{nm} th={th}']=r; print(nm,'theta',th,'speedup',round(r['speedup'],3),'hist',r['hist'],flush=True)
m,mp,inv=train_gru(); g=GRUDraft(m,mp,inv)
for th in [None,.3,.5,.7,.9]:
    r=replay(g,th); res[f'gru th={th}']=r; print('gru','theta',th,'speedup',round(r['speedup'],3),'hist',r['hist'],flush=True)
json.dump(res,open('/SSD/dl_imp_vla/spec_gate.json','w'),indent=1)
