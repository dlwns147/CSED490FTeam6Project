# p4 Part 1 follow-up: which text encoder produced aux_bc.npz's stored features? Compare aux_rel / aux_bc against the live encoder of the released and of the BC model; write a corrected aux_bc_live.npz (BC's own encoder) for a repair test.
import sys, os, json, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import p4h
A = p4h.A; dev = os.environ.get('P4_DEV', 'cuda:0'); out = {}
zr, zb = np.load(A + '/aux_rel.npz'), np.load(A + '/aux_bc.npz'); names = [str(x) for x in zr['names']]
out['names_equal'] = names == [str(x) for x in zb['names']]; out['aux_rel_vs_aux_bc_tt'] = p4h.stat(zr['tt'], zb['tt'])
live = {}
for ck in ('rel', 'bc'):
    p = p4h.load_ref(ck, dev); tt = []
    for n in names:
        with torch.inference_mode(): t, k, s = p.model.text_encoder([n], device=torch.device(dev))
        tt.append(t.float().cpu().numpy())
    live[ck] = np.concatenate(tt); del p
for ck in ('rel', 'bc'):
    for aux, z in (('aux_rel', zr), ('aux_bc', zb)): out[f'live_{ck}_vs_{aux}'] = p4h.stat(live[ck], z['tt'])
out['live_rel_vs_live_bc'] = p4h.stat(live['rel'], live['bc'])
d = {k: zb[k] for k in zb.files}; d['tt'] = live['bc'].astype(np.float32); np.savez('/SSD/dl_imp_vla/work/E-0058/p4/aux_bc_live.npz', **d)
print(json.dumps(out, indent=1)); json.dump(out, open('/SSD/dl_imp_vla/work/E-0058/p4/text_check.json', 'w'))
