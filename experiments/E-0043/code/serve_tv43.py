# E-0043: TurboVLA on a GPU (reference arms, pilot, parity), full FP32 as on the Pi (no bf16 autocast), same input / output code as the Pi server (tv_io.py) and the same stored text features.
# Protocol of baselines/serve_turbovla2.py (pickle). Usage: serve_tv43.py rel|bc PORT cuda:G   (import Model for the parity test)
import sys, os, socket, struct, pickle, time, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '/SSD/dl_imp_vla/baselines/turbovla'); from tv_io import IO
from rtid import identity
A = '/SSD/dl_imp_vla/work/E-0043/tv'; S = '/SSD/dl_imp_vla'
class Model:
    def __init__(s, ck, dev):
        from turbovla.evaluation.suite_policy import TurboVLAPolicy
        s.dev = dev; s.io = IO(f'{A}/aux_{ck}.npz'); p = TurboVLAPolicy(ckpt_path='/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth', dinov3_path='/SSD/huggingface/local/dinov3-vitb16-arch', bert_path='/SSD/huggingface/google-bert/bert-base-uncased',
                                                                   device='cpu', precision='fp32', verbose=False, stats_path=S + '/baselines/turbovla/experiments/libero/configs/libero_all4_stats.json', stats_key='libero_all4_no_noops')
        if ck == 'bc': w = torch.load(A + '/bc_weights.pt', map_location='cpu'); r = p.model.load_state_dict(w, strict=False); assert not r.unexpected_keys and all(k.startswith('text_encoder') or k.split('backbone.')[-1] in ('embeddings.mask_token', 'norm.weight', 'norm.bias') for k in r.missing_keys), r
        s.m = p.model.float().to(dev).eval(); s.m.vision_encoder.set_compute_precision('fp32'); torch.backends.mha.set_fastpath_enabled(False)
        s.rt = dict(identity([s.m], ['/SSD/huggingface/H-EmbodVis/TurboVLA/checkpoints/libero/turbovla_libero.pth'] + ([A + '/bc_weights.pt'] if ck == 'bc' else [])), arm_ck=ck, server='serve_tv43.py', dtype=str(next(s.m.parameters()).dtype), stored_bytes=sum(t.numel() * t.element_size() for t in s.m.state_dict().values()))  # read from the loaded model, once
    def raw(s, pix, st, tt, kpm, sam):
        with torch.inference_mode():
            f = lambda x: torch.as_tensor(np.ascontiguousarray(x)).to(s.dev); v = s.m.encode_vision(f(pix)); v, t = s.m.vision_language_interaction(visual_tokens=v, text_tokens=f(tt), text_key_padding_mask=f(kpm), text_self_attention_masks=f(sam))
            return s.m.action_head(torch.cat([v, t], 1), f(st)).float().cpu().numpy()
    def act(s, a, b, state, task): pix, st = s.io.pre(a, b, state); return s.io.post(s.raw(pix, st, *s.io.text(task))[0])
if __name__ == '__main__':
    M = Model(sys.argv[1], sys.argv[3]); P = int(sys.argv[2])
    def rd(c, n):
        b = bytearray()
        while len(b) < n:
            d = c.recv(n - len(b))
            if not d: return None
            b += d
        return bytes(b)
    srv = socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); srv.bind(('127.0.0.1', P)); srv.listen(8); print('ready', P, flush=True)
    import threading; LOCK = threading.Lock()
    def serve(c):  # several clients, one lock around the model; no state and no noise, so a reply depends on its request only
        c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        while True:
            h = rd(c, 4)
            if h is None: c.close(); return
            m = pickle.loads(rd(c, struct.unpack('!I', h)[0]))
            if m.get('reset'): out = dict(ok=True, ck=sys.argv[1], where='gpu', rt=M.rt)
            else:
                im = m['images']
                with LOCK: t0 = time.perf_counter(); ch = M.act(im['observation.images.image'], im['observation.images.image2'], m['state'], m['task']); out = dict(chunk=ch, ms=1e3 * (time.perf_counter() - t0), ck=sys.argv[1], where='gpu')
            b = pickle.dumps(out); c.sendall(struct.pack('!I', len(b)) + b)
    while True: threading.Thread(target=serve, args=(srv.accept()[0],), daemon=True).start()
