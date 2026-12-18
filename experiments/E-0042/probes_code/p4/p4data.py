# p4 harness v1, part 2: assemble rows (stored nominal F / state / teacher label; re-rendered moved-view external features) of the frozen split.
import os, json, glob, numpy as np
def load_rows(split, featdir, datadir, role):
    S = json.load(open(split)); E = [e for e in S['episodes'] if e['role'] == role and e['rows']]; out = dict(Fn=[], Fm=[], st=[], lbl=[], task=[], ep=[], row=[], pose=[], tclose=[], phase=[]); bad = []; cache = {}
    for e in E:
        fn = f"{featdir}/{e['file']}_ep{e['ep']}.npz"
        if not os.path.exists(fn): bad.append((e['file'], e['ep'], 'missing')); continue
        f = np.load(fn)
        if float(f['state_diff']) > 1e-4: bad.append((e['file'], e['ep'], 'state_diff %.2e' % float(f['state_diff']))); continue
        key = (e['set'], e['file'])
        if key not in cache: cache = {key: np.load(f"{datadir}/{e['set']}/{e['file']}.npz", allow_pickle=True)}
        z = cache[key]; ix = np.where(z['ep'] == e['ep'])[0]; F, st, lbl = z['F'][ix], z['st'][ix], z['lbl'][ix]; rows = f['rows']; prev = np.maximum(rows - 1, 0); Fm = f['Fm']  # (R, K, 2 frames, 49, 64) external only
        Fn = np.stack([F[rows], F[prev]], 1)  # (R, 2 frames, 2 views, 49, 64)
        K = Fm.shape[1]; Fmv = np.repeat(Fn[:, None], K, 1).copy(); Fmv[:, :, :, 0] = Fm  # wrist and everything else as in the nominal pair
        out['Fn'].append(Fn); out['Fm'].append(Fmv); out['st'].append(np.stack([st[rows], st[prev]], 1)); out['lbl'].append(lbl[rows]); out['task'].append(np.full(len(rows), e['task'])); out['ep'].append(np.full(len(rows), e['ep'] + 1000 * e['task'] + 100000 * (e['set'] == 'dagger_l10_2') + 10 ** 7 * int(e['file'][4:11] if False else 0)))
        out['row'].append(rows); out['pose'].append(f['poses']); out['tclose'].append(np.full(len(rows), e['t_close'])); out['phase'].append(rows - e['t_close'])
    cat = {k: np.concatenate(v) for k, v in out.items() if v}; cat['bad'] = bad; cat['descs'] = {e['task']: e['desc'] for e in E}; return cat
def build(ckpt, dev, S='/SSD/dl_imp_vla'):
    import torch, sys
    PR = '/NAS/SJ/POSTECH/dl_imp/project'; os_ = __import__('os'); os_.environ['MODE'] = 'flow'; sys.path[:0] = [PR + '/vla_gate', PR + '/enc_sweep']; from train_sp import SpPolicy
    C = torch.load(f'{S}/ckpt/{ckpt}', weights_only=False, map_location='cpu'); p = SpPolicy(H=C['H'], w=C['w'], blocks=C['blocks'], tsa=C['tsa'], state=8).eval(); y, x = torch.meshgrid(torch.linspace(-1, 1, 7), torch.linspace(-1, 1, 7), indexing='ij'); p.xy = torch.stack([x.flatten(), y.flatten()], -1); p.load_state_dict(C['sd']); return p.to(dev), C
def text_emb(descs, dev):
    import torch, open_clip
    m, _, _ = open_clip.create_model_and_transforms('RN50', pretrained='openai', device=dev); m.eval(); tok = open_clip.get_tokenizer('RN50')
    with torch.no_grad(): return {t: torch.nn.functional.normalize(m.encode_text(tok([d]).to(dev)).float(), dim=-1) for t, d in descs.items()}
