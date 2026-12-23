"""Frame strip of the problem clip (TurboVLA at its Pi decision time, plate moving 10 cm/s).

Usage: python3 make_probstrip.py demo/problem_turbovla_9s.mp4 fig/en_probstrip.png
The clip starts at episode time 12.2 s; the strip shows the bowl placed, held for 2.9 of 3 s,
then lost while the arm stops 1.2 s to compute.
"""
import subprocess
import sys

import numpy as np
from PIL import Image

EP_TIMES = [14.2, 15.7, 17.2, 17.7, 18.2, 19.2]   # episode seconds
OFFSET = 12.2
W, H, CROP = 520, 728, 80   # frame size; top rows hold a cut-off task line
GAP = 10

src, out = sys.argv[1], sys.argv[2]
tiles = []
for t in EP_TIMES:
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', f'{t - OFFSET:.2f}', '-i', src,
                          '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True, check=True).stdout
    tiles.append(np.frombuffer(raw, np.uint8).reshape(H, W, 3)[CROP:])
h = H - CROP
can = Image.new('RGB', (len(tiles) * W + (len(tiles) - 1) * GAP, h), (255, 255, 255))
for k, a in enumerate(tiles):
    can.paste(Image.fromarray(a), (k * (W + GAP), 0))
can.save(out)
print(can.size)
