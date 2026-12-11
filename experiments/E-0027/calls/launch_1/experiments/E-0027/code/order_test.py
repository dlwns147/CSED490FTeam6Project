# E-0027 order-invariance test: 2 draws (seeds sA,sB), 2 steps each, sent to one server in two different client orders (interleaved vs sequential,
# reversed); the chunk for each (seed, step) must be bit-identical across orders, and differ between seeds.
import socket,struct,pickle,sys,json,numpy as np
PORT=int(sys.argv[1]); rng=np.random.RandomState(0)
imgs={k:rng.randint(0,255,(256,256,3),dtype=np.uint8) for k in ('observation.images.image','observation.images.image2')}
st=rng.randn(8).astype(np.float32)
c=socket.create_connection(('127.0.0.1',PORT))
def io(m):
    b=pickle.dumps(m); c.sendall(struct.pack('!I',len(b))+b); n=struct.unpack('!I',c.recv(4))[0]; d=bytearray()
    while len(d)<n: d+=c.recv(n-len(d))
    return pickle.loads(bytes(d))
def req(seed,step): return io(dict(images=imgs,state=st,task='pick up the black bowl',seed=seed,step=step))['chunk']
SA,SB=5000,5000+1000003
orders={'interleaved':[(SA,0),(SB,0),(SA,1),(SB,1)],'sequential_rev':[(SB,0),(SB,1),(SA,0),(SA,1)]}
res={}
for name,o in orders.items():
    io(dict(reset=True,seed=0,step=-1)); res[name]={f'{s}_{t}':req(s,t) for s,t in o}
ident=all(np.array_equal(res['interleaved'][k],res['sequential_rev'][k]) for k in res['interleaved'])
diff=not np.array_equal(res['interleaved'][f'{SA}_0'],res['interleaved'][f'{SB}_0'])
out=dict(identical_across_orders=bool(ident),max_abs_diff=max(float(np.abs(res['interleaved'][k]-res['sequential_rev'][k]).max()) for k in res['interleaved']),seeds_differ=bool(diff),keys=list(res['interleaved']))
print(json.dumps(out)); sys.exit(0 if ident and diff else 1)
