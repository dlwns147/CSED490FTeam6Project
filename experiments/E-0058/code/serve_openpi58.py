# E-0058 p4 Part 3: the OFFICIAL openpi pi05_libero (JAX) behind our deployment protocol (the pickle protocol of serve_pi05_43.py / RemoteP): request = two uint8 256x256 pictures as the env renders them through lerobot
# (already flipped like openpi's examples/libero/main.py does), 8-D state, task text, key; reply = (10, 7) actions in environment units + server compute ms. The runner executes E = 5 of the 10 (openpi's replan_steps 5).
# Per-request noise from the key (policy.infer(noise=...)), so the same request gives the same chunk. Usage (openpi venv): serve_openpi58.py PORT GPU
import os, sys, socket, struct, pickle, time, select, hashlib, glob, numpy as np
PORT = int(sys.argv[1]); GPU = sys.argv[2]; os.environ['CUDA_VISIBLE_DEVICES'] = GPU; os.environ.setdefault('XLA_PYTHON_CLIENT_MEM_FRACTION', '0.5'); os.environ['OPENPI_DATA_HOME'] = '/SSD/dl_imp_vla/work/E-0058/openpi_data'
from openpi.training import config as _config; from openpi.policies import policy_config; from openpi_client import image_tools
cfg = _config.get_config('pi05_libero'); CK = '/SSD/dl_imp_vla/work/E-0058/openpi_data/openpi-assets/checkpoints/pi05_libero'; P = policy_config.create_trained_policy(cfg, CK)
H, D = cfg.model.action_horizon, cfg.model.action_dim
def sha(f): h = hashlib.sha256(); h.update(open(f, 'rb').read()); return h.hexdigest()
RT = dict(server='serve_openpi58.py', ckpt=CK, config='pi05_libero', action_horizon=H, action_dim=D, ckpt_files={os.path.relpath(f, CK): os.path.getsize(f) for f in sorted(glob.glob(CK + '/**/*', recursive=True)) if os.path.isfile(f)}, norm_sha256=sha(CK + '/assets/physical-intelligence/libero/norm_stats.json') if os.path.exists(CK + '/assets/physical-intelligence/libero/norm_stats.json') else None)
def ex(m):
    return {'observation/image': image_tools.convert_to_uint8(image_tools.resize_with_pad(m['images']['observation.images.image'], 224, 224)), 'observation/wrist_image': image_tools.convert_to_uint8(image_tools.resize_with_pad(m['images']['observation.images.image2'], 224, 224)),
            'observation/state': np.asarray(m['state'], np.float32), 'prompt': str(m['task'])}
def act(m):
    k = (int(m['key'][0]) * 100003 + int(m['key'][1])) % (2 ** 32); noise = np.random.default_rng(k).standard_normal((H, D)).astype(np.float32)
    return np.asarray(P.infer(ex(m), noise=noise)['actions'], np.float32)
def rd(c, n):
    b = bytearray()
    while len(b) < n:
        d = c.recv(n - len(b))
        if not d: return None
        b += d
    return bytes(b)
srv = socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); srv.bind(('127.0.0.1', PORT)); srv.listen(64)
rng = np.random.default_rng(0); W_ = dict(images={k: rng.integers(0, 255, (256, 256, 3), dtype=np.uint8) for k in ('observation.images.image', 'observation.images.image2')}, state=np.zeros(8, np.float32), task='pick up the black bowl', key=[0, 0])
for i in range(6): act(W_)
print('ready', PORT, flush=True); CONNS = [srv]
while True:
    for c in select.select(CONNS, [], [])[0]:
        if c is srv: n, _ = srv.accept(); n.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); CONNS.append(n); continue
        h = rd(c, 4)
        if h is None: c.close(); CONNS.remove(c); continue
        m = pickle.loads(rd(c, struct.unpack('!I', h)[0]))
        if m.get('reset'): out = dict(ok=True, rt=RT, ck='openpi', where='gpu')
        else: t0 = time.perf_counter(); a = act(m); out = dict(chunk=a, ms=1e3 * (time.perf_counter() - t0), ck='openpi', where='gpu')
        b_ = pickle.dumps(out); c.sendall(struct.pack('!I', len(b_)) + b_)
