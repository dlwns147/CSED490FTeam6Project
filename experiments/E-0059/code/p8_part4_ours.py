# E-0059 p8 part 4 (container, tunnel to the Pi's chip server 9911 and policy server 9912): 40 stored requests (the 20 stored observations of q_pi9_bc/ref.npz, twice) through the server that is up (old | new).
# old: header 'ii' (the repo server, noise = default_rng(0) in order); new: header '<iiqi' with seed 0, position k (the p7 per-episode server). Saves chunks and times. new also compares with the host's torch head with the same noise block.
# usage: p8_part4_ours.py old|new OUT.json [NAMES_JSON HEADFILE]
import sys,os,json,socket,struct,time,numpy as np,torch
torch.set_num_threads(4); os.environ['MODE']='flow'; kind,OUT=sys.argv[1],sys.argv[2]; S='/SSD/dl_imp_vla'; W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W); import noise_rule as NR
def conn(port): c=socket.create_connection(('127.0.0.1',port)); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); return c
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: raise ConnectionError('closed')
        b+=d
    return bytes(b)
r=np.load(f'{S}/q_pi9_bc/ref.npz'); mean=np.array([0.485,0.456,0.406],np.float32).reshape(1,3,1,1); std=np.array([0.229,0.224,0.225],np.float32).reshape(1,3,1,1)
raw=r['pix'][:20]*std[None]+mean[None]; u8=np.clip(np.round(raw*255),0,255).astype(np.uint8); x=torch.from_numpy(u8.reshape(40,3,256,256)).float()/255
F8=(torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)*255).round().byte().permute(0,2,3,1).numpy()   # PiP.fr as in p5 part 3
srv=conn(9912); rows=[]; steps=4
for k in range(40):
    j=k%20; now=[F8[2*j],F8[2*j+1]]; st=r['state'][j].astype(np.float32); st2=np.stack([st,st])
    hdr=struct.pack('ii',j,steps) if kind=='old' else struct.pack('<iiqi',j,steps,0,k)
    t1=time.time(); srv.sendall(hdr+b''.join(f.tobytes() for f in now+now)+st2.tobytes()); b=rd(srv,16*7*4+12+(0 if kind=='old' else 24)); wall=1e3*(time.time()-t1)
    ch=np.frombuffer(b[:448],np.float32).reshape(16,7).copy(); tm=np.frombuffer(b[448:460],np.float32).tolist(); ex=None if kind=='old' else dict(zip(('t_arr','khz','seed','pos'),struct.unpack('<dIqi',b[460:])))
    rows.append(dict(k=k,j=j,chunk=ch.tolist(),ms=tm,wall_ms=wall,extra=ex))
srv.close(); res=dict(kind=kind,rows=rows); json.dump(res,open(OUT,'w'))   # chunks are saved before the host comparison
if kind=='new':
    names_f,head_f=sys.argv[3],sys.argv[4]; Z=torch.load(f'{S}/work/E-0059/{head_f}',map_location='cpu',weights_only=False); B=torch.load(f'{S}/ckpt/t2_ours_para_t.pt',map_location='cpu',weights_only=False)
    Is=float(Z['Is']); smean,sstd,amin,amax=[np.asarray(Z[k],np.float32) for k in ('smean','sstd','amin','amax')]; Hh,Ac=16,7
    sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); from train_sp import SpPolicy
    ph=SpPolicy(H=B.get('H',16),w=B.get('w',1024),blocks=B.get('blocks',4),tsa=B.get('tsa',0),state=B.get('state_dim',8)).eval(); ph.load_state_dict(B['sd']); Tt=Z['T'].float()
    names=list(Z['names']); Tn=torch.nn.functional.normalize(Tt[:20],dim=-1) if False else None
    import open_clip
    m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); m.eval(); tok=open_clip.get_tokenizer('RN50')
    with torch.no_grad(): Tn=torch.nn.functional.normalize(m.encode_text(tok(names[:20])).float(),dim=-1)
    # features: the Pi's chip encoder on the same frames (through the chip server) for the host head with chip features
    npc=conn(9911)
    def chip(u): npc.sendall(np.ascontiguousarray(u).tobytes()); return np.frombuffer(rd(npc,49*64*4),np.float32).reshape(49,64).copy()
    Fchip=np.stack([chip(F8[k]) for k in range(40)]); npc.close()
    def host_head(fm,st,j,a0):
        img=torch.from_numpy(np.stack([np.stack(fm[:2]),np.stack(fm[2:])])[None].astype(np.float32)/Is); stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32)); a=torch.from_numpy(a0.reshape(1,Hh,Ac)).clone(); dt=1/steps
        with torch.no_grad():
            for i in range(steps): a=a+dt*ph.vel(img,stn,Tn[j:j+1],a,torch.full((1,),i*dt))
        return a[0].numpy()
    nrm=lambda ch:2*(ch-amin)/(amax-amin)-1; out=[]
    for k in range(40):
        j=k%20; st=r['state'][j].astype(np.float32); st2=np.stack([st,st]); a0=NR.block(0,k); hc=host_head([Fchip[2*j],Fchip[2*j+1]]*2,st2,j,a0); pn=nrm(np.array(rows[k]['chunk'],np.float32))
        out.append(dict(k=k,pi_vs_host_chipfeat_max=float(np.abs(pn-hc).max()),pi_vs_host_chipfeat_mean=float(np.abs(pn-hc).mean()),scale=float(np.abs(hc).mean())))
    res['host']=out; res['host_head_file']=head_f; res['names_equal_old_first250']=None
json.dump(res,open(OUT,'w'))
print(kind,'ok',len(rows),'median wall ms',float(np.median([x['wall_ms'] for x in rows])),'host max',max(x['pi_vs_host_chipfeat_max'] for x in res['host']) if 'host' in res else None)
