# E-0058 p7: one sheet of policy-view frames (agentview as the policy sees it, every 8 steps) for four units, native beside slow. Usage: p7_sheet.py FRAMES_DIR OUT.png
import sys, numpy as np, PIL.Image as I, PIL.ImageDraw as D
F, O = sys.argv[1], sys.argv[2]; rows = []
for t in (2, 6, 8, 9):
    for arm in ('NAT', 'SLOWH'):
        z = np.load(f'{F}/{arm}_mov_t{t}_i10.npz'); fr = z['fr']; n = len(fr); idx = np.linspace(0, n - 1, 8).astype(int)
        ims = []
        for j in idx:
            im = I.fromarray(fr[j]).resize((128, 128)); d = D.Draw(im); d.text((2, 2), f'{arm} t{t} s{j * 8}', fill=(255, 255, 0)); ims.append(np.asarray(im))
        row = np.concatenate(ims, 1); b = I.fromarray(row); D.Draw(b).text((2, 116), f"{arm} task {t} init 10 ok={bool(z['ok'])} t_ok={int(z['t_ok'])}", fill=(0, 255, 0)); rows.append(np.asarray(b))
I.fromarray(np.concatenate(rows, 0)).save(O); print(O, np.concatenate(rows, 0).shape)
