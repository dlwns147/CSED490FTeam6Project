# p4 Part 3 smoke (openpi venv): known answer. The 20 recorded observations of b_timing (timing_a_obs20.npz) through (a) policy.infer directly with a fixed noise and (b) our server (serve_openpi58.py) with the same key: equal; two requests with the same key equal; two keys differ.
import sys, os, socket, struct, pickle, numpy as np, json
os.environ['OPENPI_DATA_HOME'] = '/SSD/dl_imp_vla/work/E-0058/openpi_data'; os.environ['XLA_PYTHON_CLIENT_MEM_FRACTION'] = '0.3'
from openpi.training import config as _config; from openpi.policies import policy_config; from openpi_client import image_tools
port = int(sys.argv[1]); Z = np.load('/SSD/dl_imp_vla/work/E-0058/b/timing_a_obs20.npz'); cfg = _config.get_config('pi05_libero'); CK = '/SSD/dl_imp_vla/work/E-0058/openpi_data/openpi-assets/checkpoints/pi05_libero'; P = policy_config.create_trained_policy(cfg, CK)
H, D = cfg.model.action_horizon, cfg.model.action_dim
def rd(c, n):
    b = bytearray()
    while len(b) < n: b += c.recv(n - len(b))
    return bytes(b)
c = socket.create_connection(('127.0.0.1', port)); c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
def call(m): b = pickle.dumps(m); c.sendall(struct.pack('!I', len(b)) + b); n = struct.unpack('!I', rd(c, 4))[0]; return pickle.loads(rd(c, n))
r0 = call(dict(reset=True, task='x')); out = dict(rt_keys=list(r0['rt']), action_horizon=r0['rt']['action_horizon'], ck=r0['ck'], where=r0['where'], n_ckpt_files=len(r0['rt']['ckpt_files']), norm_sha256=r0['rt']['norm_sha256'])
d_direct, d_same, d_key = [], [], []
for i in range(len(Z['task'])):
    m = dict(images={'observation.images.image': Z['img1'][i], 'observation.images.image2': Z['img2'][i]}, state=Z['state'][i], task=str(Z['task'][i]), key=[7, i])
    k = (7 * 100003 + i) % (2 ** 32); noise = np.random.default_rng(k).standard_normal((H, D)).astype(np.float32)
    ex = {'observation/image': image_tools.convert_to_uint8(image_tools.resize_with_pad(m['images']['observation.images.image'], 224, 224)), 'observation/wrist_image': image_tools.convert_to_uint8(image_tools.resize_with_pad(m['images']['observation.images.image2'], 224, 224)), 'observation/state': m['state'], 'prompt': m['task']}
    a = np.asarray(P.infer(ex, noise=noise)['actions']); s1 = call(m)['chunk']; s2 = call(m)['chunk']; m['key'] = [7, i + 1000]; s3 = call(m)['chunk']
    d_direct.append(float(np.abs(a - s1).max())); d_same.append(float(np.abs(s1 - s2).max())); d_key.append(float(np.abs(s1 - s3).max()))
out.update(shape=list(s1.shape), server_vs_direct_max=max(d_direct), same_key_twice_max=max(d_same), other_key_min_diff=min(d_key), other_key_median_diff=float(np.median(d_key)))
json.dump(out, open(sys.argv[2], 'w'), indent=1); print(json.dumps(out))
