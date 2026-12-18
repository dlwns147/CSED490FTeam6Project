# E-0041 g3: 20 recorded outcomes -> anonymous contact sheets + a key kept apart until the reading is written. Usage: g3_sheets.py WORK_OUT SHEET_DIR KEY.json
# Run 2: 15 near-miss scenes; from the moving g4 episodes: 2 failures and 3 successes drawn with seed 0. check = the episode verdict.
import sys, glob, os, json, random, numpy as np
from PIL import Image, ImageDraw
O, D, K = sys.argv[1:4]; os.makedirs(D, exist_ok=True); rg = random.Random(0); ok = {}
for f in glob.glob(O + '/g4b/*_mov_*.json'):
    for r in json.load(open(f))['rows']: ok[O + '/g4b/fr/' + os.path.basename(f)[:-5] + f"_e{r['ep']}.npz"] = r['ok']
S = sorted(glob.glob(O + '/g3b/fr/*.npz')) + rg.sample(sorted(k for k in ok if not ok[k]), 2) + rg.sample(sorted(k for k in ok if ok[k]), 3); rg.shuffle(S); key = {}
for i, f in enumerate(S):
    z = np.load(f)
    L = []
    for q in (-5, -3, -1):  # zoomed: last 1 s, 0.5 s, last frame
        x = z['fr'][max(len(z['fr']) + q, 0)]; r = Image.new('RGB', (660, 360)); r.paste(Image.fromarray(x[90:330, 150:384]).resize((351, 360), 3), (0, 0)); r.paste(Image.fromarray(x[190:310, 444:644]).resize((300, 180), 3), (354, 0)); L.append(r)
    sh = Image.new('RGB', (1980, 366), (255, 0, 0)); [sh.paste(x, (j * 660, 0)) for j, x in enumerate(L)]; ImageDraw.Draw(sh).text((380, 230), f'CASE {i:02d}', fill=(255, 255, 0), font_size=40); sh.save(f'{D}/case_{i:02d}.png'); key[f'{i:02d}'] = dict(file=os.path.relpath(f, O), run=int(z['run']), check=bool(ok[f]) if f in ok else bool(z['ok']), last_frame=bool(ok[f]) if f in ok else bool(z['run'] >= 20))  # check = what ends a real episode (20 steps in a row at any time); last_frame = the same at the last frame
json.dump(key, open(K, 'w'), indent=1); print(len(key), 'cases')
