# p5 step 3: the Pi export of the p4 plain head, in the format of the board's t2_l10_dagger3bcall_pi_full.pt (same keys; sd replaced; the incumbent's normalisation and 145 instruction embeddings kept after checking the plain checkpoint carries the same ones).
import torch, os
S = '/SSD/dl_imp_vla'; OUT = S + '/work/E-0042/p5work/export'; os.makedirs(OUT, exist_ok=True)
Z = torch.load(f'{S}/handover/part1/t2_l10_dagger3bcall_pi_full.pt', weights_only=False, map_location='cpu'); I = torch.load(f'{S}/ckpt/t2_l10_dagger3bcall.pt', weights_only=False, map_location='cpu'); P = torch.load(f'{S}/ckpt/t2_l10_p4_plain.pt', weights_only=False, map_location='cpu')
chk = {k: bool(torch.equal(torch.as_tensor(P[k]), torch.as_tensor(Z[k]))) for k in ('Is', 'smean', 'sstd', 'amin', 'amax')}; print('plain carries the same Is / state / action normalisation as the board export:', chk, flush=True); assert all(chk.values())
print('same architecture keys:', set(P['sd']) == set(Z['sd']), {k: P[k] for k in ('H', 'w', 'blocks', 'tsa', 'feat', 'grid')}); assert set(P['sd']) == set(Z['sd'])
N = dict(Z); N['sd'] = P['sd']; N['src'] = 't2_l10_p4_plain.pt + 105 benchmark instructions (E-0042 p5)'; torch.save(N, f'{OUT}/t2_l10_p4_plain_pi_full.pt')
torch.save(Z, f'{OUT}/t2_l10_dagger3bcall_pi_full.pt'); print('incumbent export sd equals ckpt sd:', all(torch.equal(I['sd'][k], Z['sd'][k]) for k in I['sd']))
for f in os.listdir(OUT): print(f, os.path.getsize(f'{OUT}/{f}'))
