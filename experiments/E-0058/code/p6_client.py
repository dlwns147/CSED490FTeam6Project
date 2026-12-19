# E-0058 p6: smoke client of the served path. Sends the 20 requests in the registered order twice (two passes), each flagged 'rec' so the server saves model-boundary tensors. Usage (any python with numpy): p6_client.py PORT
import sys, socket, struct, pickle, json, os, numpy as np
PORT = int(sys.argv[1]); W = '/SSD/dl_imp_vla/work/E-0058'; Z = np.load(W + '/b/timing_a_obs20.npz'); N = len(Z['task'])
ORDER = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../results/probes/p6_data/order.json'))['order']
s = socket.create_connection(('127.0.0.1', PORT)); s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
def rd(n):
    b = bytearray()
    while len(b) < n: b += s.recv(n - len(b))
    return bytes(b)
def call(m): b = pickle.dumps(m); s.sendall(struct.pack('!I', len(b)) + b); return pickle.loads(rd(struct.unpack('!I', rd(4))[0]))
for pn in ('smoke_pass1.npz', 'smoke_pass2.npz'):
    for i in ORDER: call(dict(images={'observation.images.image': Z['img1'][i], 'observation.images.image2': Z['img2'][i]}, state=Z['state'][i], task=str(Z['task'][i]), key=[7, i], rec=i))
    call(dict(save=pn)); print(pn, 'done', flush=True)
