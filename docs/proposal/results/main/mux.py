# Lets several simulators share one policy server: requests go through one connection, one at a time, so the Pi never computes two at once and its
# reported compute time (the only source of the simulated delay) is that of a single request. mux.py LISTEN UPSTREAM pickle|fixed
import sys,socket,struct,threading
L,U,M=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; FIX=(8+4*224*224*3+64,16*7*4+12); lock=threading.Lock()
up=socket.create_connection(('127.0.0.1',U)); up.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
def rd(c,n):
    b=bytearray()
    while len(b)<n:
        d=c.recv(min(n-len(b),1<<20))
        if not d: return None
        b+=d
    return bytes(b)
def msg(c,n):
    if M=='fixed': return rd(c,n)
    h=rd(c,4); return None if h is None else h+rd(c,struct.unpack('!I',h)[0])
def serve(c):
    c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    while True:
        m=msg(c,FIX[0])
        if m is None: c.close(); return
        with lock:
            up.sendall(m); r=msg(up,FIX[1])
        if r is None: print('upstream lost',flush=True); import os; os._exit(5)
        c.sendall(r)
s=socket.socket(); s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1); s.bind(('127.0.0.1',L)); s.listen(64); print('ready',flush=True)
while True: threading.Thread(target=serve,args=(s.accept()[0],),daemon=True).start()
