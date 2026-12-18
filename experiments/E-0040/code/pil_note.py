# Side note (no decision): PIL bicubic against the client's torch resize on the stored moving frames. pil_note.py DUMP_DIR OUT.json
import sys, json, glob, socket, numpy as np
from PIL import Image
Z = [np.load(f) for f in sorted(glob.glob(sys.argv[1] + '/M2_mov_*.npz'))]; raw = np.concatenate([z['raw'] for z in Z])[:, :2].reshape(-1, 3, 256, 256).transpose(0, 2, 3, 1)
msg = np.concatenate([z['msg'] for z in Z]); a = msg[:, 8:8 + 2 * 224 * 224 * 3].reshape(-1, 224, 224, 3); b = np.stack([np.asarray(Image.fromarray(x).resize((224, 224), Image.BICUBIC)) for x in raw])
c = socket.create_connection(('127.0.0.1', 19911)); c.settimeout(60)
def emb(x):
    c.sendall(x.tobytes()); r = bytearray()
    while len(r) < 12544: q = c.recv(12544 - len(r)); assert q; r += q
    return np.frombuffer(bytes(r), np.float32)
F, G = (np.stack([emb(x) for x in v]) for v in (a, b)); cos = (F * G).sum(1) / np.linalg.norm(F, axis=1) / np.linalg.norm(G, axis=1); d = np.abs(a.astype(int) - b)
R = dict(frames=len(a), pixel_max=int(d.max()), pixel_mean=float(d.mean()), share_pixels_differ=float((d > 0).mean()), int8_feature_cos_median=float(np.median(cos)), int8_feature_cos_min=float(cos.min()), err_sd_over_feature_sd=float((F - G).std() / F.std())); json.dump(R, open(sys.argv[2], 'w'), indent=1); print(R)
