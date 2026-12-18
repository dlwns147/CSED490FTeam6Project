# E-0058 Part C: same 20 recorded observations, same keys, twice, through whatever server is on PORT; saves the chunks. Usage: c_repeat.py PORT OBS.npz OUT.npz
import sys, socket, struct, pickle, numpy as np
port, obs, out = int(sys.argv[1]), np.load(sys.argv[2]), sys.argv[3]
c = socket.create_connection(('127.0.0.1', port)); c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
def rd(n):
    b = bytearray()
    while len(b) < n: b += c.recv(n - len(b))
    return bytes(b)
def call(m):
    b = pickle.dumps(m); c.sendall(struct.pack('!I', len(b)) + b); return pickle.loads(rd(struct.unpack('!I', rd(4))[0]))
R = []
for rep in range(2):
    for i in range(len(obs['task'])):
        r = call(dict(images={'observation.images.image': obs['img1'][i], 'observation.images.image2': obs['img2'][i]}, state=obs['state'][i], task=str(obs['task'][i]), key=[58000, i])); R.append(np.asarray(r['chunk'], np.float32))
R = np.stack(R).reshape(2, len(obs['task']), *R[0].shape); np.savez(out, chunks=R); print('repeat within start: max abs', float(np.abs(R[0] - R[1]).max()))
