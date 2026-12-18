# E-0043: builds rt_eval_e43.py from E-0041's rt_eval_e41.py (string patches). Run from this folder: python3 make_runner.py. Stage, success check, control loop and our head's noise keys are untouched. Changes:
#  --policy pi (ours): raw 256x256 frames go to the board, which resizes them itself (pi_policy_server43.py). Decision time = server total - previous-frame resize - previous-frame encoding
#    (= resize + encoder + head + pre / post on the Pi, measured in this decision; no constant, no network, no queue). --resize_ms is not used.
#  --policy remote (TurboVLA on the Pi or a GPU, pi0.5): the server's own time per decision (preparation + network + output step); --pace, a 60 s timeout, a decision key and a log of every decision (prof_dec) as for ours.
#  both: checksum of the two current frames and of the returned chunk per decision, to match the board's own logs; --delay_rule: steps = max(1, ceil(ms / 50)) with --dauto 1 for every decision (unchanged code).
#  --dd_file F (stage S, TurboVLA): the delay of every decision is a seeded draw from its decision times measured on the Pi (one uniform draw u per decision, the same in both checkpoints' arms; time = ms[int(u * len(ms))] of that checkpoint's own file).
#  --stay: once 1200 steps have passed and no window is running the episode stops (a window must start within the 60 s), instead of idling to --wallcap.
src = open('rt_eval_e41.py').read()
def rep(o, n, c=1):
    global src; assert src.count(o) == c, (o[:80], src.count(o)); src = src.replace(o, n)
rep("assert os.environ.get('E31_SEED')=='1' and A.resize_ms>0", "assert os.environ.get('E31_SEED')=='1' and A.resize_ms==0")
rep("x=torch.nn.functional.interpolate(im_,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1); return (x*255).round().byte().permute(0,2,3,1).numpy()[0].tobytes()", "return (im_.clamp(0,1)*255).round().byte().permute(0,2,3,1).numpy()[0].tobytes()")
rep("n=16*7*4+3*4+(4*4 if ext else 0)", "n=16*7*4+3*4+(6*4+2*4 if ext else 0)")
rep("xt=np.frombuffer(bytes(b[16*7*4+12:]),dtype=np.float32)", "xt=np.frombuffer(bytes(b[16*7*4+12:16*7*4+36]),dtype=np.float32); _rc=[int(x) for x in np.frombuffer(bytes(b[16*7*4+36:]),dtype=np.uint32)]")
rep("s.last_ms=float(xt[2]-tm[1])+A.resize_ms;", "s.last_ms=float(xt[2]-tm[1]-xt[5]);")
rep("head=float(tm[2]),srv=[float(x) for x in xt])", "head=float(tm[2]),resize=float(xt[4]),resize_prev=float(xt[5]),pre=float(xt[0]),total=float(xt[2]),wait=float(xt[3]),rs_crc=_rc,raw_crc=zlib.crc32(fr_[:2*256*256*3]),chunk_crc=zlib.crc32(bytes(b[:448])),where='pi')")
rep("import socket; s.c=socket.create_connection(('127.0.0.1',A.rport)); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.ep=None", "import socket; s.c=socket.create_connection(('127.0.0.1',A.rport)); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1); s.c.settimeout(120); s.ep=None; s.req=None; s.prof=[]; s.n=0")
rep("""        if s.ep!=ep: s._io(dict(reset=True,task=desc)); s.ep=ep
        # --lab_camfx""", """        if s.ep!=ep: _i=s._io(dict(reset=True,task=desc)); s.ep=ep; s.n=0; assert not A.rck or (_i.get('ck'),_i.get('where'))==tuple(A.rck.split('@')),('wrong TurboVLA server',_i)
        # --lab_camfx""")
rep("        r=s._io(dict(images=img,state=o1['observation.state'][0].numpy().astype(np.float32),task=desc))\n", """        if A.pace and s.req and s.req[0]==ep: time.sleep(max(0.0,0.05*(t-s.req[1])-(time.time()-s.req[2])))
        _gap=1e3*(time.time()-s.req[2]) if s.req and s.req[0]==ep else None; s.req=(ep,t,time.time())
        r=s._io(dict(images=img,state=o1['observation.state'][0].numpy().astype(np.float32),task=desc,key=[A.seed*1000003+ep,s.n])); _rt=1e3*(time.time()-s.req[2]); s.n+=1
        s.prof.append(dict(ep=ep,step=t,gap_ms=_gap,dec_ms=float(r['ms']),prep=r.get('prep'),net=r.get('net'),post=r.get('post'),rtt_ms=_rt,raw_crc=zlib.crc32(img['observation.images.image2'].tobytes(),zlib.crc32(img['observation.images.image'].tobytes())),chunk_crc=zlib.crc32(np.asarray(r['chunk'],np.float32).tobytes()),where=r.get('where')))
""")
rep("a.add_argument('--pace',type=int,default=0);", "a.add_argument('--pace',type=int,default=0); a.add_argument('--rck',default='',help='TurboVLA server identity that must answer: rel@pi, bc@gpu, ...'); a.add_argument('--arm',default=''); a.add_argument('--cond',default='');")
rep("    while acts<maxs and t<A.wallcap and not done:\n", "    while acts<maxs and t<A.wallcap and not done and not (A.stay and t>=1200 and MSUC.ws is None):\n")
rep("a.add_argument('--rck',", "a.add_argument('--dd_file',default='',help='json with ms: every decision delay = ceil(ms / 50) of a seeded draw from these measured decision times'); a.add_argument('--rck',")
rep("dd=(A.dd_lo+int(DMR.random()<A.dd_mix)) if A.dd_mix>0 else", "dd=max(1,int(np.ceil(DDF[min(len(DDF)-1,int(DMR.random()*len(DDF)))]/50.0))) if DDF is not None else (A.dd_lo+int(DMR.random()<A.dd_mix)) if A.dd_mix>0 else")
rep("CAMTH=[]\nfor ep in range(A.eps):", "CAMTH=[]; DDF=json.load(open(A.dd_file))['ms'] if A.dd_file else None\nfor ep in range(A.eps):")
rep("P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()\n", """P={'remote':RemoteP,'replay':ReplayP,'global':GlobalP,'sp':SpP,'smolvla':SmolP,'pi':PiP}[A.policy]()
if A.policy=='sp':  # E-0043: the same per-decision record as the other arms: checksums of pictures, state and chunk
    P.prof=[]; _pl0=P.plan
    def _pl1(o1,o0,*a_,**k_):
        _t=time.time(); r_=_pl0(o1,o0,*a_,**k_); _b=lambda o:b''.join((o[k][0]*255).round().byte().numpy().tobytes() for k in ('observation.images.image','observation.images.image2'))
        P.prof.append(dict(ep=ep,step=t,dec_ms=1e3*(time.time()-_t),raw_crc=zlib.crc32(_b(o1)),prev_crc=zlib.crc32(_b(o0)),st_crc=zlib.crc32(o1['observation.state'][0].numpy().tobytes()+o0['observation.state'][0].numpy().tobytes()),chunk_crc=zlib.crc32(np.asarray(r_,np.float32).tobytes()),where='gpu')); return r_
    P.plan=_pl1
""")
# p3 (launch_1 issue 5): runtime identity of the policy, read from the loaded modules (rtid.py); logging only
rep("        if A.npu:\n            from npu_client import NPU; s.npu=NPU(n=49*64*4)", """        from rtid import identity; s.rt=dict(identity([s.p,s.m,s.P,s.mu]+s.extra,[f"{S}/ckpt/{A.ckpt or 'sp_RN50_flow_s0.pt'}"]+([f'{S}/feat/{fe}_pca.npz'] if fe!='pi05' else [])),server='rt_eval_e43.py (in process)',dtype=str(next(s.p.parameters()).dtype),stored_bytes=sum(t.numel()*t.element_size() for t in s.p.state_dict().values()))  # runtime identity (E-0043 p3): read from the loaded modules, logging only
        if A.npu:
            from npu_client import NPU; s.npu=NPU(n=49*64*4)""")
rep("s.ep=ep; s.n=0; assert not A.rck", "s.ep=ep; s.n=0; s.rt=_i.get('rt', getattr(s,'rt',None)); assert not A.rck")
rep("json.dump(dict(e40_noise=os.environ.get('E40_NOISE'),", "json.dump(dict(runtime=getattr(P,'rt',None),e40_noise=os.environ.get('E40_NOISE'),")
i = src.index('\nimport '); src = src[:i] + '\nimport zlib' + src[i:]
open('rt_eval_e43.py', 'w').write(src); print('ok')
