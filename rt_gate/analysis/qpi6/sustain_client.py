# Q-Pi6 client (GS11): deployment-sized decision requests to pi_policy_server through the tunnel on 127.0.0.1:9912.
#   python sustain_client.py PHASE_SECONDS PERIOD_S OUT.npy   (PERIOD_S 0 = back-to-back)
import socket,struct,time,sys,numpy as np
T,PER,OUT=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]; c=socket.create_connection(('127.0.0.1',9912)); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
rng=np.random.default_rng(0); FR=[rng.integers(0,255,(224,224,3),dtype=np.uint8).tobytes() for _ in range(8)]; R=[]; t_end=time.time()+T; i=0
while time.time()<t_end:
    t0=time.time(); msg=struct.pack('ii',0,4)+b''.join(FR[(i+k)%8] for k in range(4))+rng.standard_normal(16).astype(np.float32).tobytes()
    c.sendall(msg); n=16*7*4+3*4; b=bytearray()
    while len(b)<n: b+=c.recv(n-len(b))
    ms=np.frombuffer(bytes(b[16*7*4:]),dtype=np.float32); R.append([t0,1e3*(time.time()-t0),*ms]); i+=1
    if PER>0: time.sleep(max(0.0,PER-(time.time()-t0)))
np.save(OUT,np.array(R)); print('requests',len(R),flush=True)
