# E-0020 ExpertP positive-control gate: query the pi0.5 teacher (strong instruction-follower, the distillation source) at the SAME restored
# moving states the student was probed on, under name A and name B, and check that a single commanded action can be name-directed. This is the
# prereg gate applied BEFORE reading the student verdict: [redacted] the expert cannot reliably redirect the first action at these states, a null
# student switch rate is uninterpretable ("one action is insufficient to reveal choice"), and the horizon is left open.
#
# Reads the sidecar dumps experiments/E-0020/results/cap/exp_s*_t*_ep*.npz (raw both-view frames + 8-D state + geometry) written at each
# eligible moving replan, sends each to a running serve_pi05 (PYTHONPATH=.../pi05_site python baselines/serve_pi05.py PORT cuda:N), and scores
# the teacher's first executable action (chunk[0]) and first-8-action sum with the student's scoring (clip to [-1,1], 1 unit = 5 cm; hit =
# |d|>=2mm, cos(d,u_named)>0, cos(d,u_named)-cos(d,u_other)>0). Qualify per layout: single-prompt hit rate >= 0.75, paired switch >= 0.60, >= 8 tasks.
# usage: python expert_gate.py <capdir> <outdir> <port>
import sys,os,json,glob,socket,struct,pickle,numpy as np,collections
CAP=sys.argv[1] if len(sys.argv)>1 else 'experiments/E-0020/results/cap'
OUT=sys.argv[2] if len(sys.argv)>2 else 'experiments/E-0020/results'
PORT=int(sys.argv[3]) if len(sys.argv)>3 else 10321
PREFIX=sys.argv[4] if len(sys.argv)>4 else 'exp'   # 'exp' = first eligible moving decision sidecars, 'expL' = last eligible pre-close decision sidecars
HORIZON='first' if PREFIX=='exp' else 'last'
OUTNAME='expert_gate.json' if PREFIX=='exp' else 'expert_gate_last.json'
HERE_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE_)
import namewin as NW, score_nameprobe as SN   # same window selection, closure cutoff, controller clip / scale and hit rule as the learner's scorer
norm=np.linalg.norm
def prompt(key): return 'pick up the '+str(key).rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
class Cli:
    def __init__(s,port): s.c=socket.create_connection(('127.0.0.1',port)); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    def _rd(s,n):
        b=bytearray()
        while len(b)<n:
            d=s.c.recv(n-len(b));
            if not d: raise IOError('closed')
            b+=d
        return bytes(b)
    def chunk(s,rgb,rgb2,state,task,seed=None):
        m=dict(images={'observation.images.image':rgb,'observation.images.image2':rgb2},state=state.astype(np.float32),task=task,seed=seed)
        b=pickle.dumps(m); s.c.sendall(struct.pack('!I',len(b))+b); n=struct.unpack('!I',s._rd(4))[0]; return pickle.loads(s._rd(n))['chunk']

def main():
    cli=Cli(PORT); LAY={'s0B':'decorrelated_layout0','s1A':'decorrelated_layout1'}
    by=collections.defaultdict(lambda:collections.defaultdict(lambda:collections.defaultdict(list)))  # (layout) -> {metric: {task:[vals]}}
    files=sorted(glob.glob(f'{CAP}/{PREFIX}_s*_t*_ep*.npz')); print('sidecar states:',len(files),flush=True)
    rowlog=[]
    for f in files:
        z=np.load(f,allow_pickle=True); cell='s'+os.path.basename(f).split('_s')[1][:2]
        lay=LAY.get(cell);
        if lay is None: continue
        task=int(os.path.basename(f).split('_t')[1].split('_')[0])
        A=str(z['A']); B=str(z['B']); ee=np.array(z['ee'],float); uA=np.array(z['posA'],float)-ee; uB=np.array(z['posB'],float)-ee
        rgb=z['rgb']; rgb2=z['rgb2']; st=np.array(z['state'],float)
        i=int(z['i']); seeds=[int(x) for x in z['np_seeds']]
        t_req=int(z['t_req']); cap_id=str(z['cap_id'])
        assert i==int(z['t_arr'])-t_req, f'{f}: executable index {i} != t_arr-t_req'
        zz={k:z[k] for k in ('rgb','rgb2','rgb_prev','rgb2_prev','state','state_prev','rng_cpu','rng_cuda','A','B','ee','posA','posB')}; zz.update(t_req=t_req,i=i)
        assert NW.capture_id(zz)==cap_id, f'{f}: capture id does not match the restored inputs in the sidecar'   # recorded executable index (chunk index after the common queued prefix) and the learner's four noise draws
        sw1=[];sw8=[];hA1=[];hB1=[];hA8=[];hB8=[];dmm=[];ntr=[]
        for sd in seeds:   # both names are queried with the SAME seed (shared sampled noise); only the prompt changes
            chA=cli.chunk(rgb,rgb2,st,prompt(A),sd); chB=cli.chunk(rgb,rgb2,st,prompt(B),sd)
            wA=NW.select_window(chA,i,8,len(chA)); wB=NW.select_window(chB,i,8,len(chB))   # same executable window as the learner
            a=SN.hit(SN.disp1(wA),uA,uB); b=SN.hit(SN.disp1(wB),uB,uA); a8=SN.hit(SN.disp8(wA),uA,uB); b8=SN.hit(SN.disp8(wB),uB,uA)
            hA1.append(a);hB1.append(b);sw1.append(a*b);hA8.append(a8);hB8.append(b8);sw8.append(a8*b8)
            dmm.append(1000*0.5*(norm(SN.disp1(wA))+norm(SN.disp1(wB)))); ntr.append(0.5*(len(SN.exec_win(wA))+len(SN.exec_win(wB))))
        hA=float(np.mean(hA1)); hB=float(np.mean(hB1)); sw=float(np.mean(sw1)); hA8=float(np.mean(hA8)); hB8=float(np.mean(hB8)); sw8=float(np.mean(sw8))
        ep=int(os.path.basename(f).split('_ep')[1].split('.')[0])
        by[lay]['hA'][task].append(hA); by[lay]['hB'][task].append(hB); by[lay]['sw'][task].append(sw)
        by[lay]['H'][task].append(0.5*(hA+hB)); by[lay]['sw8'][task].append(sw8); by[lay]['H8'][task].append(0.5*(hA8+hB8))
        rowlog.append(dict(f=os.path.basename(f),horizon=HORIZON,t_req=t_req,cap_id=cap_id,cell=cell,lay=lay,task=task,ep=ep,i=i,seeds=seeds,hA=hA,hB=hB,sw=sw,hA8=hA8,hB8=hB8,sw8=sw8,sw_per_draw=sw1,
                           cmd_mm=round(float(np.mean(dmm)),1),n_exec_8=round(float(np.mean(ntr)),2)))
    dupk=[k for k,c in collections.Counter((r['cell'],r['task'],r['ep'],r['horizon']) for r in rowlog).items() if c>1]
    assert not dupk, f'duplicate expert rows rejected before aggregation: {dupk[:5]}'
    rng=np.random.default_rng(20261201)
    def ci(bt):
        ks=sorted(bt);
        if not ks: return None
        tm=np.array([np.mean(bt[t]) for t in ks]); f=lambda idx:float(np.mean(tm[idx]))
        bs=tm[rng.integers(0,len(ks),(20000,len(ks)))].mean(1)
        return [round(float(tm.mean()),4),[round(float(np.percentile(bs,2.5)),4),round(float(np.percentile(bs,97.5)),4)],len(ks)]
    res={'port':PORT,'n_states':len(files),'layouts':{}}
    qual_all=True
    for cell,lay in LAY.items():
        H=ci(by[lay]['H']); sw=ci(by[lay]['sw']); hA=ci(by[lay]['hA']); hB=ci(by[lay]['hB']); H8=ci(by[lay]['H8']); sw8=ci(by[lay]['sw8'])
        q=bool(H and sw and H[0]>=0.75 and sw[0]>=0.60 and H[2]>=8)
        q8=bool(H8 and sw8 and H8[0]>=0.75 and sw8[0]>=0.60 and H8[2]>=8)   # the eight-action fallback is gated on its own horizon
        qual_all&=q
        res['layouts'][lay]=dict(cell=cell,single_prompt_hit_H=H,paired_switch=sw,hitA=hA,hitB=hB,H_8act=H8,switch_8act=sw8,
                                 n_tasks=(H[2] if H else 0),qualifies=q,qualifies_8act=q8,i_values=sorted({r['i'] for r in rowlog if r['lay']==lay}),n_states=sum(1 for r in rowlog if r['lay']==lay))
        print('%s (%s): expert single-prompt hit H=%s  paired switch=%s  (8-act H=%s switch=%s)  tasks=%s  QUALIFIES=%s (8-act %s)'%(
              lay,cell,H,sw,H8,sw8,(H[2] if H else 0),q,q8))
    res['expert_horizon_qualifies']=bool(qual_all); print('EXPERT HORIZON QUALIFIES (both layouts):',qual_all)
    json.dump(dict(res=res,rows=rowlog),open(f'{OUT}/{OUTNAME}','w'),indent=2); print('wrote',f'{OUT}/{OUTNAME}')

if __name__=='__main__': main()
