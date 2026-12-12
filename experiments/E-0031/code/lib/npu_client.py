import os,socket,numpy as np
# NPU_PORT (2026-11-27): another server (comma list: one picked by pid) speaking the same protocol, e.g. rt_gate/hailo_emu_server.py (Hailo int8 emulator on GS11)
class NPU:
    def __init__(s,port=9911,n=4096):
        _ps=[int(x) for x in os.environ.get('NPU_PORT',str(port)).split(',')]; port=_ps[os.getpid()%len(_ps)]; s.n=n; s.c=socket.create_connection(('127.0.0.1',port)); s.c.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
    def embed(s,a):
        s.c.sendall(a.tobytes()); n=s.n; b=bytearray()
        while len(b)<n: b+=s.c.recv(n-len(b))
        return np.frombuffer(bytes(b),dtype=np.float32).copy()
