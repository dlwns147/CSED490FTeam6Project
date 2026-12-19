# E-0058 p6 Part 1: ONE start of the official openpi pi05_libero (JAX), run with the openpi venv. Usage: p6_start.py MODE TAG OUTDIR CACHEDIR PORT
#   MODE direct: the smoke sequence is called in process (policy.infer) twice (second pass = "the same request twice in one process"); then the process serves the socket loop for the fixed-delay traces.
#   MODE served: no in-process smoke; the socket loop (same preprocessing and noise rule as serve_openpi58.py) answers p6_client.py's smoke requests and the traces. Requests flagged 'rec' have their model-boundary tensors saved.
# CACHEDIR: JAX persistent compilation cache directory (empty for the reference start, a fresh copy of the reference's cache for every repaired start). No other flag differs between starts.
# Saved in OUTDIR: smoke_pass1.npz / smoke_pass2.npz (chunks (20,10,7) in ORIGINAL request order, tensors req<i>/<name> = actual model-boundary inputs after the input transforms, injected noise), cache_log.txt (JAX compile / cache lines), start.json.
import sys, os, json, time, logging, socket, struct, pickle, select, glob, hashlib
MODE, TAG, OUT, CACHE, PORT = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]); os.makedirs(OUT, exist_ok=True); os.makedirs(CACHE, exist_ok=True)
W = '/SSD/dl_imp_vla/work/E-0058'; os.environ['OPENPI_DATA_HOME'] = W + '/openpi_data'; os.environ.setdefault('XLA_PYTHON_CLIENT_MEM_FRACTION', '0.5')
import numpy as np, jax
jax.config.update('jax_compilation_cache_dir', CACHE); jax.config.update('jax_persistent_cache_min_compile_time_secs', 0.0); jax.config.update('jax_persistent_cache_min_entry_size_bytes', -1); jax.config.update('jax_explain_cache_misses', True); jax.config.update('jax_log_compiles', True)
fh = logging.FileHandler(OUT + '/cache_log.txt'); fh.setLevel(logging.DEBUG); fh.setFormatter(logging.Formatter('%(name)s %(levelname)s %(message)s'))
for n in ('jax._src.compiler', 'jax._src.compilation_cache', 'jax._src.interpreters.pxla', 'jax._src.dispatch', 'jax._src.cache_key'): lg = logging.getLogger(n); lg.setLevel(logging.DEBUG); lg.addHandler(fh)
from openpi.training import config as _config; from openpi.policies import policy_config; from openpi_client import image_tools
t0 = time.time(); cfg = _config.get_config('pi05_libero'); CK = W + '/openpi_data/openpi-assets/checkpoints/pi05_libero'; P = policy_config.create_trained_policy(cfg, CK); H, D = cfg.model.action_horizon, cfg.model.action_dim
REC = {}
_orig = P._sample_actions
def _wrap(rng, observation, **kw):  # records the actual model-boundary inputs of the request in flight (post input transforms) and the injected noise
    flat = {}
    def add(prefix, x):
        if isinstance(x, dict):
            for k, v in x.items(): add(prefix + '/' + str(k), v)
        elif x is not None: flat[prefix] = np.asarray(x)
    add('obs', {'images': observation.images, 'image_masks': observation.image_masks, 'state': observation.state, 'tokenized_prompt': observation.tokenized_prompt, 'tokenized_prompt_mask': observation.tokenized_prompt_mask})
    flat['noise'] = np.asarray(kw['noise']); REC.clear(); REC.update(flat)
    return _orig(rng, observation, **kw)
P._sample_actions = _wrap
def ex(m):
    return {'observation/image': image_tools.convert_to_uint8(image_tools.resize_with_pad(m['images']['observation.images.image'], 224, 224)), 'observation/wrist_image': image_tools.convert_to_uint8(image_tools.resize_with_pad(m['images']['observation.images.image2'], 224, 224)),
            'observation/state': np.asarray(m['state'], np.float32), 'prompt': str(m['task'])}
def act(m):
    k = (int(m['key'][0]) * 100003 + int(m['key'][1])) % (2 ** 32); noise = np.random.default_rng(k).standard_normal((H, D)).astype(np.float32)
    return np.asarray(P.infer(ex(m), noise=noise)['actions'], np.float32)
Z = np.load(W + '/b/timing_a_obs20.npz'); N = len(Z['task']); ORDER = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/../results/probes/p6_data/order.json'))['order']
def req(i): return dict(images={'observation.images.image': Z['img1'][i], 'observation.images.image2': Z['img2'][i]}, state=Z['state'][i], task=str(Z['task'][i]), key=[7, i])
def save_pass(name, chunks, tens):
    d = {'chunks': np.stack([chunks[i] for i in range(N)])}
    for i in range(N):
        for k, v in tens[i].items(): d[f'req{i}/{k}'] = v
    np.savez(OUT + '/' + name, **d)
info = dict(mode=MODE, tag=TAG, host=socket.gethostname(), pid=os.getpid(), load_start=os.getloadavg(), cache_files_at_start=len(glob.glob(CACHE + '/*')), jax=jax.__version__, devices=[str(d) for d in jax.devices()], t_load_s=time.time() - t0)
if MODE == 'direct':
    for pn in ('smoke_pass1', 'smoke_pass2'):
        ch, te = {}, {}
        for i in ORDER: ch[i] = act(req(i)); te[i] = dict(REC)
        save_pass(pn + '.npz', ch, te); print(pn, 'done', flush=True)
    info['t_smoke_done_s'] = time.time() - t0
def rd(c, n):
    b = bytearray()
    while len(b) < n:
        d = c.recv(n - len(b))
        if not d: return None
        b += d
    return bytes(b)
srv = socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); srv.bind(('127.0.0.1', PORT)); srv.listen(64); print('ready', PORT, flush=True); CONNS = [srv]; SAVED = {}; quit_ = False
while not quit_:
    for c in select.select(CONNS, [], [])[0]:
        if c is srv: n, _ = srv.accept(); n.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); CONNS.append(n); continue
        h = rd(c, 4)
        if h is None: c.close(); CONNS.remove(c); continue
        m = pickle.loads(rd(c, struct.unpack('!I', h)[0]))
        if m.get('quit'): out = dict(ok=True); quit_ = True
        elif m.get('save'): save_pass(m['save'], SAVED['ch'], SAVED['te']); SAVED.clear(); out = dict(ok=True)
        elif m.get('reset'): out = dict(ok=True, rt=dict(server='p6_start.py', mode=MODE, tag=TAG, ckpt=CK), ck='openpi', where='gpu')
        else:
            tt = time.perf_counter(); a = act(m); out = dict(chunk=a, ms=1e3 * (time.perf_counter() - tt), ck='openpi', where='gpu')
            if m.get('rec') is not None: SAVED.setdefault('ch', {})[m['rec']] = a; SAVED.setdefault('te', {})[m['rec']] = dict(REC)
        b_ = pickle.dumps(out); c.sendall(struct.pack('!I', len(b_)) + b_)
info.update(load_end=os.getloadavg(), cache_files_at_end=len(glob.glob(CACHE + '/*')), t_total_s=time.time() - t0); json.dump(info, open(OUT + '/start.json', 'w'), indent=1); print('quit', flush=True)
