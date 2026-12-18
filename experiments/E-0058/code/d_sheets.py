# E-0058 Part D: contact sheets of the 4 episodes with frames: 3 frames before the success (about 1, 0.5 s before and at it), 5 after (1, 2, 3, 4, 5 s); agentview | sideview per frame.
import sys, glob, os, numpy as np, PIL.Image as I, PIL.ImageDraw as D
src, dst = sys.argv[1:3]
for f in sorted(glob.glob(src + '/*.npz')):
    z = np.load(f); fr, t, ts = z['fr'], z['t'], int(z['t_succ'])
    want = [ts - 20, ts - 10, ts] + [ts + 20 * k for k in range(1, 6)]; idx = [int(np.argmin(np.abs(t - w))) for w in want]; cells = []
    for w, j in zip(want, idx):
        im = I.fromarray(fr[j]).resize((384, 192)); d = D.Draw(im); d.text((4, 4), f'step {int(t[j])} ({(int(t[j]) - ts) / 20:+.1f} s)', fill=(255, 255, 0)); cells.append(np.asarray(im))
    sheet = np.concatenate([np.concatenate(cells[:4], 1), np.concatenate(cells[4:], 1)], 0); name = os.path.basename(f)[:-4]; I.fromarray(sheet).save(f'{dst}/{name}_sheet.png'); print(name, 'success step', ts, 'frames', [int(t[j]) for j in idx])
