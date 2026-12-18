# E-0057 p2 step 6 (diagnosis only, never a score): contact sheets from results/frames_run: per unit, columns = [clean base picture at reset] + 8 frames of the episode (what the policy saw: third-person picture after the benchmark's own perturbation and corruption; wrist),
# rows = third-person / wrist for each head run. argv: FRAMES_DIR MANIFEST OUT_DIR
import sys, json, hashlib, os, glob, numpy as np
from PIL import Image, ImageDraw
FD, MAN, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True); H5 = lambda s: hashlib.sha256(s.encode()).hexdigest()[:12]; U = {H5(u['unit']): u for u in json.load(open(MAN))['units']}; Z = 112; facts = {}
for ref in sorted(glob.glob(FD + '/*_ref0.npz')):
    k = os.path.basename(ref)[:12]; u = U[k]; heads = [h for h in ('incumbent', 'plain') if os.path.exists(f'{FD}/{h}/{k}_frames.npz')]; r0 = np.load(ref); rows = []; lab = []
    for h in heads:
        F = np.load(f'{FD}/{h}/{k}_frames.npz'); J = json.load(open(f'{FD}/{h}/{k}.json')); ix = np.unique(np.linspace(0, len(F['ticks']) - 1, 8).round().astype(int)); T = F['ticks'][ix]
        for cam, nm in (('agentview', 'third-person'), ('wrist', 'wrist')): rows.append([r0[cam]] + [F[cam][i] for i in ix]); lab.append(f"{h}: {nm}  (ok={J['ok']}, {J['steps']} steps)")
        facts[f'{k}/{h}'] = dict(unit=u['unit'], family=u['family'], task=u['task'], ok=J['ok'], steps=J['steps'], ticks=[int(t) for t in T], instruction=J['instruction'])
    W = (1 + 8) * Z; Himg = Image.new('RGB', (W, (len(rows)) * (Z + 12) + 14), 'white'); d = ImageDraw.Draw(Himg); d.text((2, 1), f"{u['family']} | task {u['task']} | {u['subtype']} | init {u['init']} | clean ref | ticks {list(map(int, T))}", fill='black')
    for r, (row, l) in enumerate(zip(rows, lab)):
        y = 14 + r * (Z + 12); d.text((2, y - 1), l, fill='red')
        for c, im in enumerate(row): Himg.paste(Image.fromarray(np.asarray(im)).resize((Z, Z)), (c * Z, y + 10))
    Himg.save(f"{OUT}/sheet_{u['family'].split()[0].lower()}_t{u['task']}_{k}.jpg", quality=80)
json.dump(facts, open(OUT + '/sheets_facts.json', 'w'), indent=1); print(len(facts), 'episodes', len(glob.glob(OUT + '/*.jpg')), 'sheets')
