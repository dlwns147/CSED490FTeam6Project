# E-0059 p5 part 3 (runs in the gs09 container, talks to the Pi's servers through the tunnel; no Pi file is changed). usage: p5_part3.py ours|rival OUT.json
# ours : (A) the chip's features on the 512 stored chip-check frames against the stored fp32 student reference x4dn3_test_ref.npy (the check the encoder was accepted with);
#        (B) 20 stored raw observations (q_pi9_bc/ref.npz, de-normalised to 256x256 uint8, both cameras): host preprocessing as PiP.fr (bicubic 224, antialias, uint8), the Pi's Hailo encoder (npu_server, port 9911), features against the host's fp32 student
#            (enc_sweep trunk x4dn3 + PCA, as SpP.feat); (C) the Pi server's whole path (pi_policy_server.py, port 9912, fresh server: its noise is default_rng(0), 4 flow steps) against the host's torch head with the same noise, on fp32-student features and on chip features.
# rival: the Pi's onnx decision graph (port 9913) on the 20 first stored inputs of q_pi9_bc/ref.npz against ref['ref'] (the host fp32 graph's chunk), tolerance 1e-3.
import sys,os,json,socket,struct,time,numpy as np,torch
torch.set_num_threads(4); os.environ['MODE']='flow'
mode,OUT=sys.argv[1],sys.argv[2]; S='/SSD/dl_imp_vla'; res=dict(mode=mode)
def conn(port):
    c=socket.create_connection(('127.0.0.1',port)); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); return c
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: raise ConnectionError('closed')
        b+=d
    return bytes(b)
r=np.load(f'{S}/q_pi9_bc/ref.npz')
if mode=='rival':
    c=conn(9913); D=[];ms=[]
    for i in range(20):
        msg=r['pix'][i:i+1].astype(np.float32).tobytes()+r['state'][i].astype(np.float32).tobytes()+r['tt'].astype(np.float32).tobytes()+r['kpm'].astype(np.uint8).tobytes()+r['sam'].astype(np.uint8).tobytes()
        c.sendall(msg); b=rd(c,12*7*4+4); y=np.frombuffer(b[:84*4],np.float32).reshape(12,7); ms.append(float(np.frombuffer(b[84*4:],np.float32)[0])); D.append(np.abs(y-r['ref'][i]))
    c.close(); D=np.stack(D)
    res.update(n=20,max_abs=float(D.max()),mean_abs=float(D.mean()),per_input_max=D.reshape(20,-1).max(1).tolist(),ref_abs_mean=float(np.abs(r['ref'][:20]).mean()),ref_abs_max=float(np.abs(r['ref'][:20]).max()),tol=1e-3,within_tol=int((D.reshape(20,-1).max(1)<=1e-3).sum()),pi_ms=ms,per_dim_max=D.max((0,1)).tolist())
    json.dump(res,open(OUT,'w'),indent=1); print(json.dumps({k:v for k,v in res.items() if k not in('per_input_max','pi_ms')})); sys.exit(0)
# ---------- ours
def cosm(a,b): a=a.reshape(len(a),-1); b=b.reshape(len(b),-1); return (a*b).sum(1)/(np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)+1e-12)
def stats(y,ref):
    d=np.abs(y-ref); cs=cosm(y,ref); return dict(n=len(y),max_abs=float(d.max()),mean_abs=float(d.mean()),cos_mean=float(cs.mean()),cos_min=float(cs.min()),err_over_var=float(((y-ref)**2).mean()/ref.var()),ref_abs_mean=float(np.abs(ref).mean()),ref_abs_max=float(np.abs(ref).max()))
MOCK=bool(os.environ.get('P5_MOCK'))
npc=None if MOCK else conn(9911)
def chip(u8):  # one 224x224x3 uint8 frame -> (49,64) chip features, as npu_client.NPU.embed
    if MOCK: return np.random.default_rng(int(u8.sum())%1000).standard_normal((49,64)).astype(np.float32)
    npc.sendall(np.ascontiguousarray(u8).tobytes()); return np.frombuffer(rd(npc,49*64*4),np.float32).reshape(49,64).copy()
test=np.load(f'{S}/handover/part1/test.npy',mmap_mode='r'); tref=np.load(f'{S}/handover/part1/x4dn3_test_ref.npy').reshape(-1,49,64)
t0=time.time(); Y=np.stack([chip(test[i]) for i in range(len(test))]); res['A_chipcheck']=dict(**stats(Y,tref),seconds=time.time()-t0,frames=int(len(test)),ref='handover/part1/x4dn3_test_ref.npy (fp32 student on the same frames)')
# (B)
mean=np.array([0.485,0.456,0.406],np.float32).reshape(1,3,1,1); std=np.array([0.229,0.224,0.225],np.float32).reshape(1,3,1,1)
raw=r['pix'][:20]*std[None]+mean[None]; u8=np.clip(np.round(raw*255),0,255); res['B_raw_roundtrip_max_dev_from_integer']=float(np.abs(raw*255-u8).max()); u8=u8.astype(np.uint8)   # (20,2,3,256,256) stored raw frames (image, image2)
x=torch.from_numpy(u8.reshape(40,3,256,256)).float()/255
f224=torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1); F8=(f224*255).round().byte().permute(0,2,3,1).numpy()   # PiP.fr, (40,224,224,3)
Fchip=np.stack([chip(F8[k]) for k in range(40)])          # (40,49,64)
dev=torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/enc_sweep'); from enc import trunk
tr,size,G,_=trunk('x4dn3',dev); Pz=np.load(f'{S}/feat/x4dn3_pca.npz'); P=torch.tensor(Pz['P'],device=dev); mu=torch.tensor(Pz['mu'],device=dev)
cm=torch.tensor([0.48145466,0.4578275,0.40821073],device=dev).view(1,3,1,1); cs_=torch.tensor([0.26862954,0.26130258,0.27577711],device=dev).view(1,3,1,1)
with torch.no_grad():
    inp=(torch.nn.functional.interpolate(x.to(dev),size=(size,size),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)-cm)/cs_   # SpP.prep
    h=tr(inp).float(); h=h.permute(0,2,3,1).reshape(40,-1,h.shape[1]); Fh=((h-mu)@P).cpu().numpy()                                          # SpP.feat before /Is
    inp2=(f224.to(dev).round() if False else (torch.from_numpy(F8).permute(0,3,1,2).float().to(dev)/255)-cm)/cs_; h2=tr(inp2).float(); h2=h2.permute(0,2,3,1).reshape(40,-1,h2.shape[1]); Fh_u8=((h2-mu)@P).cpu().numpy()
with torch.no_grad():  # D: is the host's fp32 student (as SpP.feat) the stored reference? the 40 first chip-check frames through it, against x4dn3_test_ref.npy
    xt=(torch.from_numpy(np.ascontiguousarray(test[:40])).permute(0,3,1,2).float().to(dev)/255-cm)/cs_; ht=tr(xt).float(); ht=ht.permute(0,2,3,1).reshape(40,-1,ht.shape[1]); Ft=((ht-mu)@P).cpu().numpy()
res['D_host_fp32_student_vs_stored_ref']=stats(Ft,tref[:40])
res['B_chip_vs_fp32student']=stats(Fchip,Fh); res['B_chip_vs_fp32student_on_uint8_input']=stats(Fchip,Fh_u8); res['B_fp32_float_input_vs_uint8_input']=stats(Fh_u8,Fh); res['B_chip_vs_fp32_per_camera']={cam:stats(Fchip[cam::2],Fh[cam::2]) for cam in (0,1)}
res['B_note']='20 observations = ref.npz[0:20] (the rival\'s stored inputs, de-normalised); frames (image, image2); features are before the /Is of the head; size '+str(size)
# (C)
Z=torch.load(f'{S}/handover/part1/t2_ours_para_t_pi_full.pt',map_location='cpu',weights_only=False); B=torch.load(f'{S}/ckpt/t2_ours_para_t.pt',map_location='cpu',weights_only=False)
Is=float(Z['Is']); smean,sstd,amin,amax=[np.asarray(Z[k],np.float32) for k in ('smean','sstd','amin','amax')]; Hh,Ac=16,7; steps=4
sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/vla_gate'); from train_sp import SpPolicy
ph=SpPolicy(H=B.get('H',16),w=B.get('w',1024),blocks=B.get('blocks',4),tsa=B.get('tsa',0),state=B.get('state_dim',8)).eval(); ph.load_state_dict(B['sd'])
names=list(Z['names']); Tt=Z['T'].float()
import open_clip
m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); m.eval(); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): Tn=torch.nn.functional.normalize(m.encode_text(tok(names[:20])).float(),dim=-1)
def host_head(fm,st,j,a0):   # fm (4,49,64): now cams, prev cams; torch fp32 Euler flow; chunk in normalised flow units
    img=torch.from_numpy(np.stack([np.stack(fm[:2]),np.stack(fm[2:])])[None].astype(np.float32)/Is); stn=torch.from_numpy(((st-smean)/sstd)[None].astype(np.float32)); a=torch.from_numpy(a0.reshape(1,Hh,Ac)).clone(); dt=1/steps
    with torch.no_grad():
        for i in range(steps): a=a+dt*ph.vel(img,stn,Tn[j:j+1],a,torch.full((1,),i*dt))
    return a[0].numpy()
srv=None if MOCK else conn(9912); rng=np.random.default_rng(0); rows=[]; nrm=lambda ch:2*(ch-amin)/(amax-amin)-1
for j in range(20):
    now=[F8[2*j],F8[2*j+1]]; st=r['state'][j].astype(np.float32); st2=np.stack([st,st])
    msg=struct.pack('ii',j,steps)+b''.join(f.tobytes() for f in now+now)+st2.tobytes(); t1=time.time()
    if MOCK: b=np.zeros(16*7+3,np.float32).tobytes()
    else: srv.sendall(msg); b=rd(srv,16*7*4+12)
    wall=1e3*(time.time()-t1)
    pich=np.frombuffer(b[:448],np.float32).reshape(16,7); tm=np.frombuffer(b[448:],np.float32); a0=rng.standard_normal(Hh*Ac).astype(np.float32)
    hf=host_head([Fh[2*j],Fh[2*j+1]]*2,st2,j,a0); hc=host_head([Fchip[2*j],Fchip[2*j+1]]*2,st2,j,a0); pn=nrm(pich)
    rows.append(dict(j=j,name=names[j],pi_vs_host_fp32feat_max=float(np.abs(pn-hf).max()),pi_vs_host_fp32feat_mean=float(np.abs(pn-hf).mean()),pi_vs_host_chipfeat_max=float(np.abs(pn-hc).max()),host_chip_vs_fp32feat_max=float(np.abs(hc-hf).max()),chunk_scale_mean_abs=float(np.abs(hf).mean()),first_action_dev_env=float(np.abs(pich[0]-((hf[0]+1)/2*(amax-amin)+amin)[0]).max()),pi_ms=[float(v) for v in tm],wall_ms=wall))
res['C_rows']=rows; k=lambda key:[x[key] for x in rows]
res['C']=dict(steps=steps,pi_vs_host_fp32feat_max=max(k('pi_vs_host_fp32feat_max')),pi_vs_host_fp32feat_mean_of_means=float(np.mean(k('pi_vs_host_fp32feat_mean'))),pi_vs_host_chipfeat_max=max(k('pi_vs_host_chipfeat_max')),chunk_scale_mean_abs=float(np.mean(k('chunk_scale_mean_abs'))),pi_ms_mean=np.mean(k('pi_ms'),0).tolist(),wall_ms_mean=float(np.mean(k('wall_ms'))),units='normalised flow units (a in [-1,1]); noise = default_rng(0) draws in request order on a freshly started server; host head = torch fp32 with t2_ours_para_t.pt (weights equal to the board file, p4)')
json.dump(res,open(OUT,'w'),indent=1,default=str); print(json.dumps({k_:v for k_,v in res.items() if k_!='C_rows'},default=str)[:3000])
