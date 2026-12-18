# contact sheet from an mp4 (frames side by side: primary|wrist), 8 frames evenly spaced. Usage: sheet.py in.mp4 out.png
import sys, imageio.v2 as io, numpy as np, PIL.Image as I
fr = io.mimread(sys.argv[1], memtest=False); idx = np.linspace(0, len(fr) - 1, 8).astype(int); print(len(fr), idx.tolist())
rows = [np.concatenate([np.asarray(I.fromarray(fr[j]).resize((fr[j].shape[1] // 2, fr[j].shape[0] // 2))) for j in idx[r * 4:(r + 1) * 4]], 1) for r in range(2)]
I.fromarray(np.concatenate(rows, 0)).save(sys.argv[2])
