# E-0020 ExpertP positive-control gate: query the pi0.5 teacher (strong instruction-follower, the distillation source) at the SAME restored
# moving states the student was probed on, under name A and name B, and check that a single commanded action can be name-directed. This is the
# prereg gate applied BEFORE reading the student verdict: if the expert cannot reliably redirect the first action at these states, a null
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
OUTNAME='expert_gate.json' if PREFIX=='exp' else 'expert_gate_last.json'
norm=np.linalg.norm
def cos(u,v): return float(u@v/(norm(u)*norm(v)+1e-12))
def prompt(key): return 'pick up the '+str(key).rsplit('_',1)[0].replace('_',' ')+' and place it in the basket'
def disp1(ch): return np.clip(np.asarray(ch[0][:2],float),-1,1)*0.05           # teacher chunk is already env-OSC [-1,1] units
def disp8(ch): return np.clip(np.asarray(ch,float)[:8,:2],-1,1).sum(0)*0.05
def hit(d,un,uo): return float(norm(d)>=0.002 and cos(d,un)>0 and cos(d,un)-cos(d,uo)>0)

class Cli:
    def __init__(s,port): s.c=socket.create_connection(('127.0.0.1',port)); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    def _rd(s,n):
        b=bytearray()
        while len(b)<n:
            d=s.c.recv(n-len(b));
            if not d: raise IOError('closed')
            b+=d
        return bytes(b)
    def chunk(s,rgb,rgb2,state,task):
        m=dict(images={'observation.images.image':rgb,'observation.images.image2':rgb2},state=state.astype(np.float32),task=task)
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
        chA=cli.chunk(rgb,rgb2,st,prompt(A)); chB=cli.chunk(rgb,rgb2,st,prompt(B))
        hA=hit(disp1(chA),uA,uB); hB=hit(disp1(chB),uB,uA); sw=hA*hB
        hA8=hit(disp8(chA),uA,uB); hB8=hit(disp8(chB),uB,uA); sw8=hA8*hB8
        by[lay]['hA'][task].append(hA); by[lay]['hB'][task].append(hB); by[lay]['sw'][task].append(sw)
        by[lay]['H'][task].append(0.5*(hA+hB)); by[lay]['sw8'][task].append(sw8); by[lay]['H8'][task].append(0.5*(hA8+hB8))
        rowlog.append(dict(f=os.path.basename(f),lay=lay,task=task,hA=hA,hB=hB,sw=sw,sw8=sw8,
                           dA_mm=round(1000*norm(disp1(chA)),1),dB_mm=round(1000*norm(disp1(chB)),1)))
    rng=np.random.default_rng(20261201)
    def ci(bt):
        ks=sorted(bt);
        if not ks: return None
        tm=np.array([np.mean(bt[t]) for t in ks]); f=lambda idx:float(np.mean(tm[idx]))
        bs=[f(rng.integers(0,len(ks),len(ks))) for _ in range(20000)]
        return [round(float(tm.mean()),4),[round(float(np.percentile(bs,2.5)),4),round(float(np.percentile(bs,97.5)),4)],len(ks)]
    res={'port':PORT,'n_states':len(files),'layouts':{}}
    qual_all=True
    for cell,lay in LAY.items():
        H=ci(by[lay]['H']); sw=ci(by[lay]['sw']); hA=ci(by[lay]['hA']); hB=ci(by[lay]['hB']); H8=ci(by[lay]['H8']); sw8=ci(by[lay]['sw8'])
        q=bool(H and sw and H[0]>=0.75 and sw[0]>=0.60 and H[2]>=8)
        qual_all&=q
        res['layouts'][lay]=dict(cell=cell,single_prompt_hit_H=H,paired_switch=sw,hitA=hA,hitB=hB,H_8act=H8,switch_8act=sw8,
                                 n_tasks=(H[2] if H else 0),qualifies=q)
        print('%s (%s): expert single-prompt hit H=%s  paired switch=%s  (8-act H=%s switch=%s)  tasks=%s  QUALIFIES=%s'%(
              lay,cell,H,sw,H8,sw8,(H[2] if H else 0),q))
    res['expert_horizon_qualifies']=bool(qual_all); print('EXPERT HORIZON QUALIFIES (both layouts):',qual_all)
    json.dump(dict(res=res,rows=rowlog),open(f'{OUT}/{OUTNAME}','w'),indent=2); print('wrote',f'{OUT}/{OUTNAME}')

if __name__=='__main__': main()
