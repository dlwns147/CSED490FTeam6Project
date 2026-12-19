# E-0059 p4 part 4: a scripted policy with no model: answers every request with a zero action chunk of NROWS rows (gripper -1), ms 0. usage: p4_stub_relay.py PORT NROWS
import sys,socket,struct,pickle,numpy as np
PORT,NR=int(sys.argv[1]),int(sys.argv[2])
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(n-len(b))
        if not d: return None
        b+=d
    return bytes(b)
srv=socket.socket(); srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); srv.bind(('127.0.0.1',PORT)); srv.listen(8); print('ready',PORT,flush=True)
ch=np.zeros((NR,7),np.float32); ch[:,6]=-1
while True:
    c,_=srv.accept(); c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        h=rd(c,4)
        if h is None: c.close(); break
        m=pickle.loads(rd(c,struct.unpack('!I',h)[0])); out=dict(ok=True) if m.get('reset') else dict(chunk=ch,ms=0.0)
        b_=pickle.dumps(out); c.sendall(struct.pack('!I',len(b_))+b_)
