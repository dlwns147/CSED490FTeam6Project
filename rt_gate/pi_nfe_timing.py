# Q-1STEP-PI stage 0 (Codex round 5, QUEUE 2026-12-01): timing replay on the real Pi. N decisions, each sent twice in random order
# (NFE 1 and NFE 4) with identical frames and state to pi_policy_server.py through the usual tunnel (127.0.0.1:9912). Frames are recorded
# 224x224 uint8 LIBERO frames when a frames .npz is given, else seeded random frames (the encoder and head have fixed cost per call).
# Output json: per call NFE, round-trip ms, server encode-now / encode-prev / head ms.
import socket,struct,time,json,sys,numpy as np
N=int(sys.argv[1]) if len(sys.argv)>1 else 2048; out=sys.argv[2] if len(sys.argv)>2 else 'nfe_timing.json'
rng=np.random.default_rng(20261201); c=socket.create_connection(('127.0.0.1',9912)); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
FR=224*224*3; rows=[]
def call(fr,st,nfe):
    msg=struct.pack('ii',0,nfe)+fr.tobytes()+st.tobytes(); t0=time.perf_counter(); c.sendall(msg); n=16*7*4+3*4; b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: raise ConnectionError('server closed')
        b+=d
    rt=1e3*(time.perf_counter()-t0); ms=np.frombuffer(bytes(b[-12:]),dtype=np.float32); return rt,[float(x) for x in ms]
for i in range(N):
    fr=rng.integers(0,256,(4,224,224,3),dtype=np.uint8); st=rng.normal(size=(2,8)).astype(np.float32)
    for nfe in (rng.permutation([1,4])):
        rt,ms=call(fr,st,int(nfe)); rows.append(dict(i=i,nfe=int(nfe),rt=rt,enc_now=ms[0],enc_prev=ms[1],head=ms[2]))
json.dump(rows,open(out,'w'))
for nfe in (1,4):
    R=[r for r in rows if r['nfe']==nfe]; dm=[r['enc_now']+r['head'] for r in R]  # the quantity the harness's --dauto uses: delay = ceil((encode-now + head) / 50 ms)
    print('NFE',nfe,'median encode-now+head %.1f ms (head %.1f), share > 50 ms %.1f%%, median round trip %.1f ms'%(np.median(dm),np.median([r['head'] for r in R]),100*np.mean(np.array(dm)>50),np.median([r['rt'] for r in R])))
