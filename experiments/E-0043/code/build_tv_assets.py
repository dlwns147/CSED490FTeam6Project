# E-0043: TurboVLA assets for the Pi and the GPU from what exists on gs09. Usage: build_tv_assets.py OUT_DIR
#  aux_<ck>.npz: text features of the 10 LIBERO-Spatial instructions (from the Q-Pi9 / Q-Pi33 exports), official state / action statistics, image mean / std.
#  bc_weights.pt: the fine-tuned checkpoint (turbo_bcall.pth) is no longer on disk, only its FP32 ONNX graph. Its weights are read back into the torch model: the released checkpoint exists
#   in both forms, so every ONNX initializer of the released graph is matched by value to its checkpoint tensor (or the transpose), and the same place in the BC graph gives the BC tensor.
import sys, os, json, numpy as np, torch, onnx
from onnx import numpy_helper as nh
O = sys.argv[1]; S = '/SSD/dl_imp_vla'; os.makedirs(O, exist_ok=True); sys.path.insert(0, S + '/baselines/turbovla')
D = dict(rel=S + '/q_pi9', bc=S + '/q_pi9_bc'); ins = json.load(open('/NAS/SJ/POSTECH/dl_imp/project/baselines/data/spatial_instructions.json')); ins = [ins[str(i)] for i in range(10)]
st = json.load(open(S + '/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json'))['libero_all4_no_noops']; pp = json.load(open('/SSD/huggingface/local/dinov3-vitb16-arch/preprocessor_config.json')); pro = st.get('proprio', st.get('state'))
for n, d in D.items():
    z = np.load(d + '/text.npz'); ix = json.load(open(d + '/text_index.json')); k = [ix.index(s) for s in ins]
    np.savez(f'{O}/aux_{n}.npz', names=np.array(ins), tt=np.stack([z[f'tt{i}'][0] for i in k]).astype(np.float32), kpm=np.stack([z[f'kpm{i}'][0] for i in k]).astype(bool), sam=np.stack([z[f'sam{i}'][0] for i in k]).astype(bool), smean=np.float32(pro['mean']), sstd=np.float32(pro['std']), amin=np.float32(st['action']['min']), amax=np.float32(st['action']['max']), imean=np.float32(pp['image_mean']), istd=np.float32(pp['image_std']), resc=np.float32(pp.get('rescale_factor', 1 / 255)))
def graph(d):
    m = onnx.load(d + '/turbovla_decision_text.onnx').graph; w = {i.name: nh.to_array(i) for i in m.initializer}; seen = {}; order = []
    for j, nd in enumerate(m.node):
        for q, x in enumerate(nd.input):
            if x in w and x not in seen: seen[x] = len(order); order.append((nd.op_type, q, x))
    return w, order
(wa, oa), (wb, ob) = graph(D['rel']), graph(D['bc']); big = lambda w, o: [(op, q, x) for op, q, x in o if w[x].size > 1 and w[x].dtype == np.float32]
A, B = big(wa, oa), big(wb, ob); print('float tensors in use order', len(A), len(B)); assert len(A) == len(B) and all(a[0] == b[0] and wa[a[2]].shape == wb[b[2]].shape for a, b in zip(A, B))
ck = torch.load('/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth', map_location='cpu', weights_only=False)['model_state_dict']; ck = {k.removeprefix('module.'): v.float().numpy() for k, v in ck.items() if v.is_floating_point()}
h = {}
for k, v in ck.items():
    if v.size > 1: h.setdefault((v.size, round(float(v.sum(dtype=np.float64)), 4)), []).append(k)
new, un = {}, []
for a, b in zip(A, B):
    x, y = wa[a[2]], wb[b[2]]; hit = []
    for k in h.get((x.size, round(float(x.sum(dtype=np.float64)), 4)), []):
        v = ck[k]
        if v.shape == x.shape and np.array_equal(v, x): hit.append((k, y))
        elif v.ndim == 2 and v.T.shape == x.shape and np.array_equal(v.T, x): hit.append((k, y.T))
        elif v.size == x.size and np.array_equal(v.ravel(), x.ravel()): hit.append((k, y.reshape(v.shape)))
    if not hit: un.append((a, x.shape))
    for k, y_ in hit: assert k not in new or np.array_equal(new[k], y_), k; new[k] = y_.copy()
miss = [k for k in ck if k not in new and not k.startswith('text_encoder')]
print('matched', len(new), 'unmatched onnx tensors', un[:8], len(un), '| checkpoint tensors without a match (text encoder aside)', len(miss), miss[:12])
print('tensors that differ between released and BC', sum(not np.array_equal(ck[k], v) for k, v in new.items()))
torch.save({k: torch.from_numpy(np.array(v)) for k, v in new.items()}, O + '/bc_weights.pt')
