# Q-Pi8 client (GS11): back-to-back deployment-sized decisions to pi_policy_server(_w) through the tunnel for T seconds; prints count and window
import socket,struct,time,sys,numpy as np
T=float(sys.argv[1]); c=socket.create_connection(('127.0.0.1',9912)); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
rng=np.random.default_rng(0); FR=[rng.integers(0,255,(224,224,3),dtype=np.uint8).tobytes() for _ in range(8)]; t0=time.time(); i=0; H=[]
while time.time()-t0<T:
    c.sendall(struct.pack('ii',0,4)+b''.join(FR[(i+k)%8] for k in range(4))+rng.standard_normal(16).astype(np.float32).tobytes()); n=16*7*4+3*4; b=bytearray()
    while len(b)<n: b+=c.recv(n-len(b))
    H.append(np.frombuffer(bytes(b[16*7*4:]),dtype=np.float32)); i+=1
H=np.array(H); print('window',round(t0,2),round(time.time(),2),'decisions',i,'median enc-now %.1f enc-prev %.1f head %.1f ms'%tuple(np.median(H,0)),flush=True)
