import torch,torch.nn as nn,math
class Block(nn.Module):
    def __init__(s,w,c):
        super().__init__(); s.n=nn.LayerNorm(w); s.a=nn.Linear(w,w); s.b=nn.Linear(w,w); s.f=nn.Linear(c,2*w)
        nn.init.zeros_(s.f.weight); nn.init.zeros_(s.f.bias)
    def forward(s,x,c):
        g,b=s.f(c).chunk(2,-1); h=s.a(s.n(x))*(1+g)+b; return x+s.b(torch.nn.functional.gelu(h))
class Policy(nn.Module):
    """Global CLIP embeddings + proprioception -> action chunk, FiLM-conditioned on CLIP text. Runs on the CPU in milliseconds."""
    def __init__(s,dim=1024,hist=2,state=8,H=16,A=7,w=1024,blocks=4,mode='l1',views=2):
        super().__init__(); s.hist,s.H,s.A,s.mode=hist,H,A,mode
        s.img=nn.Sequential(nn.Linear(dim,256),nn.LayerNorm(256),nn.GELU())
        s.txt=nn.Sequential(nn.Linear(dim,256),nn.GELU(),nn.Linear(256,256))
        s.state=nn.Sequential(nn.Linear(state*hist,128),nn.GELU())
        inp=256*views*hist+128
        if mode=='flow': inp+=H*A+64
        s.inp=nn.Linear(inp,w); s.b=nn.ModuleList(Block(w,256) for _ in range(blocks)); s.out=nn.Sequential(nn.LayerNorm(w),nn.Linear(w,H*A))
    def core(s,img,st,txt,extra=None):
        # img: B,hist,2,dim  st: B,hist,state  txt: B,dim
        B=img.shape[0]; c=s.txt(txt); x=[s.img(img).reshape(B,-1),s.state(st.reshape(B,-1))]
        if extra is not None: x+=extra
        h=s.inp(torch.cat(x,-1))
        for b in s.b: h=b(h,c)
        return s.out(h).reshape(B,s.H,s.A)
    def forward(s,img,st,txt):
        return s.core(img,st,txt)
    def vel(s,img,st,txt,a,t):
        k=torch.arange(32,device=t.device).float(); e=torch.cat([torch.sin(t[:,None]*2**(k/4)*3),torch.cos(t[:,None]*2**(k/4)*3)],-1)
        return s.core(img,st,txt,[a.reshape(a.shape[0],-1),e])
    @torch.no_grad()
    def act(s,img,st,txt,steps=8):
        if s.mode=='l1': return s(img,st,txt)
        a=torch.randn(img.shape[0],s.H,s.A,device=img.device); dt=1/steps
        for i in range(steps):
            t=torch.full((img.shape[0],),i*dt,device=img.device); a=a+dt*s.vel(img,st,txt,a,t)
        return a
