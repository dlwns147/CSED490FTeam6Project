# E-0059 p7 part 4 (CPU, env_plus, in the image): the per-episode-seeded Pi server copy (pi_policy_server_p7.py) against the repo's server (rt_gate/pi_policy_server.py), both run as servers on this host with stored chip features in place of the Hailo chip (the only edits to the old code: paths, port, the chip stub).
import sys,os,json,time,struct,socket,subprocess,hashlib,numpy as np,torch
R='/NAS/SJ/POSTECH/dl_imp/project/'; C=R+'experiments/E-0059/code/'; P=R+'experiments/E-0059/results/probes/'; W='/SSD/dl_imp_vla/work_e59p7/'; HV='/SSD/dl_imp_vla/handover/part1'; HEAD='t2_ours_para_t_pi_full.pt'
os.makedirs(W,exist_ok=True); sys.path.insert(0,C); import noise_rule as NR
res={}
# --- stored chip features: first K chip-check frames and their stored features (x4dn3 fp32 student reference)
test=np.load(HV+'/test.npy',mmap_mode='r'); tref=np.load(HV+'/x4dn3_test_ref.npy').reshape(-1,49,64); K=40
frames=np.ascontiguousarray(test[:K]); np.savez(W+'fake_npu.npz',frames=frames,feats=tref[:K].astype(np.float32)); res['stored_frames']=[K]+list(frames.shape[1:])
rs=np.load('/SSD/dl_imp_vla/q_pi9_bc/ref.npz'); STATE=rs['state'].astype(np.float32)
# --- the old server as it is, with paths / port / chip stub patched in a copy under the work dir
src=open(R+'rt_gate/pi_policy_server.py').read()
def rep(a,b):
    global src
    assert src.count(a)==1,a; src=src.replace(a,b)
rep("sys.path.insert(0,os.path.expanduser('~/llm_cost/vla_rt')); from common import Block; from npu_client import NPU","sys.path.insert(0,'"+HV+"'); from common import Block\nimport hashlib\nclass NPU:\n    def __init__(s,n=0): z=np.load('"+W+"fake_npu.npz'); s.d={hashlib.sha256(np.ascontiguousarray(fr).tobytes()).hexdigest():ft for fr,ft in zip(z['frames'],z['feats'])}\n    def embed(s,fr): return s.d[hashlib.sha256(np.ascontiguousarray(fr).tobytes()).hexdigest()]")
rep("os.path.expanduser(f'~/llm_cost/vla_rt/{sys.argv[1]}')","'"+HV+"/'+sys.argv[1]"); rep("srv.bind(('127.0.0.1',9912))","srv.bind(('127.0.0.1',int(os.environ['OLD_PORT'])))")
open(W+'old_server_patched.py','w').write(src)
res['old_server_edits']='paths (head file, common.py), port, chip stub (stored features by frame sha256); nothing else'
def wait(p,log):
    for _ in range(240):
        if 'ready' in open(log).read(): return
        if p.poll() is not None: raise RuntimeError(open(log).read()[-2000:])
        time.sleep(0.5)
    raise RuntimeError('server not ready')
def start(kind,port,tag):
    env=dict(os.environ,PI_SERVER_HOURS='0.2'); log=W+f'srv_{tag}.log'
    if kind=='old': env['OLD_PORT']=str(port); cmd=[sys.executable,W+'old_server_patched.py',HEAD]
    else: env.update(P7_VLA_DIR=HV,P7_PORT=str(port),P7_FAKE_NPU=W+'fake_npu.npz',P7_LOG=W+f'srv_{tag}.jsonl'); cmd=[sys.executable,C+'pi_policy_server_p7.py',HEAD]
    if os.path.exists(env.get('P7_LOG','/nonexistent')): os.remove(env['P7_LOG'])
    p=subprocess.Popen(cmd,env=env,stdout=open(log,'w'),stderr=subprocess.STDOUT,cwd='/tmp'); wait(p,log); return p
def conn(port): c=socket.create_connection(('127.0.0.1',port)); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); return c
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: raise ConnectionError('closed')
        b+=d
    return bytes(b)
def req(c,kind,j,tid,seed=0,pos=0,steps=4):
    now=[frames[2*j%K],frames[(2*j+1)%K]]; st=STATE[j%len(STATE)]; st2=np.stack([st,st]); body=b''.join(f.tobytes() for f in now+now)+st2.tobytes()
    msg=(struct.pack('ii',tid,steps) if kind=='old' else struct.pack('<iiqi',tid,steps,seed,pos))+body; t=time.perf_counter(); c.sendall(msg); b=rd(c,448+12+(0 if kind=='old' else 24)); w=1e3*(time.perf_counter()-t)
    return b[:448],np.frombuffer(b[448:460],np.float32).copy(),(struct.unpack('<dIqi',b[460:]) if kind=='new' else None),w
def kill(p): p.terminate(); p.wait(timeout=20)
# ---------- T1: bit-equality with the old server, same seed 0 and the same stream position
po=start('old',19911,'old'); pn=start('new',19912,'new'); co,cn=conn(19911),conn(19912); NPOS=8; T1=[]
for k in range(NPOS):
    j=k; a,_,_,_=req(co,'old',j,k%20); b,_,x,_=req(cn,'new',j,k%20,seed=0,pos=k); T1.append(dict(pos=k,bit_equal=(a==b),srv_pos=x[3],srv_seed=x[2]))
res['T1_same_seed_same_position_bit_equal']=dict(rows=T1,all=all(r['bit_equal'] for r in T1),note='old server started fresh (generator default_rng(0)); k-th request of the old stream vs new server seed 0 position k; first row = first decision after server start')
# T1b: the old server is order dependent (shown): its chunk for the same request after one earlier request differs from the first
a1,_,_,_=req(co,'old',0,0); first_old=T1[0]; res['T1b_old_server_same_request_again_differs_from_its_first']=bool(a1!=req(cn,'new',0,0,seed=0,pos=0)[0])  # old stream moved on; new server position 0 gives the first block again
c_x=req(cn,'new',0,0,seed=0,pos=0)[0]; res['T1b_new_server_same_request_gives_its_first_chunk_again']=bool(c_x==req(cn,'new',0,0,seed=0,pos=0)[0])
co.close(); cn.close(); kill(po); kill(pn)
# ---------- T2: two episodes in either order, on a server and on a restarted server; interleaved and out of order
s1,s2=NR.cell_seed(13,5),NR.cell_seed(1169,16); res['seeds']=dict(cell_13_5=s1,cell_1169_16=s2,rule='5000*10**6 + task*100 + init')
def run(order,port,tag):
    p=start('new',port,tag); c=conn(port); out={}
    for (s,k) in order: out[(s,k)]=req(c,'new',k+3*(s==s2),(k+(s==s2))%20,seed=s,pos=k)[0]
    c.close(); kill(p); return out
seq=lambda a,b:[(a,k) for k in range(6)]+[(b,k) for k in range(6)]
oA=run(seq(s1,s2),19913,'A'); oB=run(seq(s2,s1),19914,'B'); inter=[(s,k) for k in range(6) for s in (s1,s2)]; oC=run(inter,19915,'C'); oD=run([(s1,3),(s1,0),(s2,2),(s1,2),(s2,0),(s1,1),(s2,5),(s2,1),(s1,5),(s1,4),(s2,3),(s2,4)],19916,'D')
res['T2_two_episodes_either_order']=dict(order_s1_then_s2_vs_s2_then_s1=all(oA[k]==oB[k] for k in oA),interleaved=all(oA[k]==oC[k] for k in oA),out_of_order_positions=all(oA[k]==oD[k] for k in oA),n_chunks=len(oA),distinct_chunks=len({v for v in oA.values()}))
# ---------- T3: noise blocks: distinct, stable, the same on the host head's rule
b0=NR.block(s1,0); st=NR.Stream(); res['T3_noise']=dict(block0_equals_default_rng0_first_block_for_seed0=bool(np.array_equal(NR.block(0,0),np.random.default_rng(0).standard_normal(112).astype(np.float32))),
  block_k_equals_old_stream_k=bool(all(np.array_equal(NR.block(0,k),blk) for k,blk in enumerate([ (lambda r:[r.standard_normal(112).astype(np.float32) for _ in range(8)])(np.random.default_rng(0))][0]))),
  stream_cache_equals_replay=bool(all(np.array_equal(st.block(s1,k),NR.block(s1,k)) for k in range(10))),different_seeds_differ=bool(not np.array_equal(NR.block(s1,0),NR.block(s2,0))),different_positions_differ=bool(not np.array_equal(NR.block(s1,0),NR.block(s1,1))),
  mean_std_of_10000_blocks=[float(np.mean([NR.block(NR.cell_seed(t,0),0) for t in range(2000)])),float(np.std([NR.block(NR.cell_seed(t,0),0) for t in range(2000)]))],unique_seeds_over_210_cells=len({NR.cell_seed(x['task'],x['init']) for x in json.load(open(R+'experiments/E-0059/results/cells_d1.json'))['panel210']}))
# ---------- T4: time added per decision (this host; the Pi's clock and cores are not this host's)
N=20000; rng=np.random.default_rng(0); t=[]
for _ in range(N): a=time.perf_counter(); x=rng.standard_normal(112).astype(np.float32); t.append(time.perf_counter()-a)
old_t=np.array(t)*1e3; st=NR.Stream(); t=[]; KHZ='/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq'
for i in range(N):
    pos=i%36; a=time.perf_counter(); ta=time.time(); 
    try: khz=int(open(KHZ).read())
    except Exception: khz=0
    x=st.block(s1,pos); y=struct.pack('<dIqi',ta,khz,s1,pos); t.append(time.perf_counter()-a)
new_t=np.array(t)*1e3
rep_t=[]
for i in range(2000):
    a=time.perf_counter(); NR.block(s1,35); rep_t.append(time.perf_counter()-a)
res['T4_added_time_per_decision_ms_host']=dict(old_noise_mean=float(old_t.mean()),old_noise_p99=float(np.percentile(old_t,99)),new_mean=float(new_t.mean()),new_p99=float(np.percentile(new_t,99)),added_mean=float(new_t.mean()-old_t.mean()),added_p99_vs_old_p99=float(np.percentile(new_t,99)-np.percentile(old_t,99)),worst_case_replay_position_35_mean=float(np.mean(rep_t)*1e3),cpu_freq_file_exists=os.path.exists(KHZ),n=N)
# whole requests: server-side compute ms (t3-t0, the reply's third field) old vs new, same requests
po=start('old',19921,'old2'); pn=start('new',19922,'new2'); co,cn=conn(19921),conn(19922); Wo=[];Wn=[];Mo=[];Mn=[]
for k in range(120):
    _,mo,_,wo=req(co,'old',k%20,k%20); _,mn,_,wn=req(cn,'new',k%20,k%20,seed=s1,pos=k%36); Wo.append(wo); Wn.append(wn); Mo.append(mo.sum()); Mn.append(mn.sum())
res['T4_roundtrip_ms_host']=dict(old_mean=float(np.mean(Wo[10:])),new_mean=float(np.mean(Wn[10:])),old_server_compute_mean=float(np.mean(Mo[10:])),new_server_compute_mean=float(np.mean(Mn[10:])),diff_roundtrip_mean=float(np.mean(Wn[10:])-np.mean(Wo[10:])),note='order of requests alternates old/new on a shared host; noise in the roundtrip number')
co.close(); cn.close(); kill(po); kill(pn)
# log file check
L=[json.loads(l) for l in open(W+'srv_new2.jsonl')]; res['T4_log_lines']=dict(n=len(L),keys=sorted(L[0]),first=L[0],khz_zero_on_this_host=all(x['khz']==0 for x in L))
# ---------- T5: the host head's noise is the rule's noise; host torch head vs the server's numpy head on the same noise (p5-C style)
sys.path.insert(0,R+'vla_gate'); os.environ['MODE']='flow'; from train_sp import SpPolicy
Z=torch.load(HV+'/'+HEAD,map_location='cpu',weights_only=False); B=torch.load('/SSD/dl_imp_vla/ckpt/t2_ours_para_t.pt',map_location='cpu',weights_only=False)
ph=SpPolicy(H=B.get('H',16),w=B.get('w',1024),blocks=B.get('blocks',4),tsa=B.get('tsa',0),state=B.get('state_dim',8)).eval(); ph.load_state_dict(B['sd']); Is=float(Z['Is']); smean,sstd,amin,amax=[np.asarray(Z[k],np.float32) for k in ('smean','sstd','amin','amax')]
names=list(Z['names']); import open_clip; m,_,_=open_clip.create_model_and_transforms('RN50',pretrained='openai',device='cpu'); m.eval(); tok=open_clip.get_tokenizer('RN50')
with torch.no_grad(): Tn=torch.nn.functional.normalize(m.encode_text(tok(names[:20])).float(),dim=-1)
rows=[]; pi=start('new',19931,'new3'); cp=conn(19931)
for k in range(12):
    j=k; seed=s2; pos=k%5; ch,_,_,_=req(cp,'new',j,j%20,seed=seed,pos=pos)
    fm=[tref[2*j%K,:] ,tref[(2*j+1)%K]]; img=torch.from_numpy(np.stack([np.stack(fm),np.stack(fm)])[None].astype(np.float32)/Is); stn=torch.from_numpy(((np.stack([STATE[j%len(STATE)]]*2)-smean)/sstd)[None].astype(np.float32))
    a=torch.from_numpy(NR.block(seed,pos).reshape(1,16,7)).clone()   # as rt_eval_p7's SpP does
    with torch.no_grad():
        for i in range(4): a=a+0.25*ph.vel(img,stn,Tn[j%20:j%20+1],a,torch.full((1,),i*0.25))
    pn_=2*(np.frombuffer(ch,np.float32).reshape(16,7)-amin)/(amax-amin)-1; rows.append(float(np.abs(pn_-a[0].numpy()).max()))
cp.close(); kill(pi)
res['T5_host_head_with_rule_noise_vs_server_chunk_normalised_max_abs']=dict(max=max(rows),rows=rows,note='fp32 features stored; the host head (t2_ours_para_t.pt, torch Euler) and the board head file; same noise by the rule')
json.dump(res,open(P+'p7/part4.json','w'),indent=1,default=str); print(json.dumps(res,indent=1,default=str)[:6000])
