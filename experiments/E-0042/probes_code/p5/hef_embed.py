# p5 step 1-2: send the uint8 224x224 pictures of dump_frames.py to the Hailo-8L through the board chain's own client (npu_client.NPU -> npu_server.py x4dn3 on the Pi; ssh tunnel to 127.0.0.1:PORT) and save the features (49 tokens x 64) and the time of every call.
# usage: python hef_embed.py FRAMESDIR OUTDIR [--test TEST.npy REF.npy]   (system python of the container; no GPU)
import sys, os, glob, time, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from npu_client import NPU
FR, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); npu = NPU(port=int(os.environ.get('NPU_PORT', '9911')), n=49 * 64 * 4)
def emb(frames):
    t = []; o = []
    for f in frames: t0 = time.perf_counter(); o.append(npu.embed(np.ascontiguousarray(f)).reshape(49, 64)); t.append(1e3 * (time.perf_counter() - t0))
    return np.stack(o), np.array(t)
if '--test' in sys.argv:  # known answer: the compiled model's own test pictures against the reference output the build stored (chip_check.py: the same pictures, batch 32)
    x = np.load(sys.argv[sys.argv.index('--test') + 1]); ref = np.load(sys.argv[sys.argv.index('--test') + 2]); N = int(os.environ.get('NTEST', 64)); y, t = emb(list(x[:N])); r = ref[:N].reshape(N, 49, 64)
    a, _ = emb(list(x[:4])); st = dict(n=N, err_over_var=float(((y - r) ** 2).mean() / r.var()), cos=float(np.mean((y * r).sum(-1) / (np.linalg.norm(y, axis=-1) * np.linalg.norm(r, axis=-1) + 1e-9))), repeat_max_abs_diff=float(np.abs(a - y[:4]).max()), ms_median=float(np.median(t)), ms_p95=float(np.percentile(t, 95)))
    json.dump(st, open(f'{OUT}/test_known_answer.json', 'w'), indent=1); print(st); sys.exit()
for fn in sorted(glob.glob(f'{FR}/*.npz')):
    o = f'{OUT}/{os.path.basename(fn)}'
    if os.path.exists(o): continue
    z = np.load(fn); R = len(z['rows']); K = z['ext_m'].shape[1]
    Hn, t1 = emb(list(z['ext_n'].reshape(-1, 224, 224, 3))); Hw, t2 = emb(list(z['wr_n'].reshape(-1, 224, 224, 3))); Hm, t3 = emb(list(z['ext_m'].reshape(-1, 224, 224, 3)))
    np.savez(o, rows=z['rows'], Hn=Hn.reshape(R, 2, 49, 64), Hw=Hw.reshape(R, 2, 49, 64), Hm=Hm.reshape(R, K, 2, 49, 64), ms=np.concatenate([t1, t2, t3]).astype(np.float32)); print('DONE', os.path.basename(fn), R, 'median ms %.2f' % np.median(np.concatenate([t1, t2, t3])), flush=True)
