# E-0058 p9 sheet: for given starts, one row per arm (OURS, TVrel, TVbc, OPENPI), 8 policy-view frames (agentview, 256 px) from the sheet npz of each run, the plate marked by a red circle.
# Usage: p8_sheet.py SHEET_DIR EPISODES.json OUT.png task:init task:init ...   (SHEET_DIR/SH_{ARM}_t{task}_i{init}_e0.npz)
import sys, json, numpy as np
from PIL import Image, ImageDraw
D, EPJ, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; starts = [tuple(int(x) for x in s.split(':')) for s in sys.argv[4:]]; EP = json.load(open(EPJ)); NC = 8; S = 192
rows = []
for t, i in starts:
    for arm in ('OURS', 'TVrel', 'TVbc', 'OPENPI'):
        z = np.load(f'{D}/SH_{arm}_t{t}_i{i}_e0.npz'); fr, px, ts, ks = z['fr'], z['px'], z['t'], z['k']; e = [x for x in EP if x['arm'] == arm and x['cond'] == 'pass' and x['task'] == t and x['init'] == i][0]
        idx = np.unique(np.linspace(0, len(fr) - 1, NC).round().astype(int)); ims = []
        for j in idx:
            im = Image.fromarray(fr[j]).resize((S, S)); dr = ImageDraw.Draw(im); x, y = px[j] * S / 256; r = 11
            dr.ellipse([x - r, y - r, x + r, y + r], outline=(255, 0, 0), width=3); k = int(ks[j]); tag = f'k{k}'
            if e['k_lift'] is not None and k >= e['k_lift']: tag += ' lifted'
            if e['k_exit'] is not None and k >= e['k_exit']: tag += ' LEFT'
            if e['k_rel'] is not None and abs(k - e['k_rel']) < 6: tag += ' rel'
            dr.rectangle([0, 0, S, 14], fill=(0, 0, 0)); dr.text((2, 1), tag, fill=(255, 255, 0)); ims.append(im)
        row = Image.new('RGB', (S * NC + 230, S), (255, 255, 255)); [row.paste(m, (S * n, 0)) for n, m in enumerate(ims)]; d2 = ImageDraw.Draw(row)
        d2.text((S * NC + 6, 6), f'task {t} init {i}\n{arm} {"SUCCESS" if e["ok"] else "FAIL"}\n{e["kind"]}\nlift->release {e["lift_to_rel_s"]} s\nrelease before plate left: {e["rel_to_exit_s"]} s\nangle {e["angle"]}', fill=(0, 0, 0)); rows.append(row)
W = Image.new('RGB', (rows[0].width, S * len(rows)), (255, 255, 255)); [W.paste(r, (0, S * n)) for n, r in enumerate(rows)]; W.save(OUT); print(OUT, W.size)
