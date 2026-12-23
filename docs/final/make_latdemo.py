"""Side-by-side latency demo: same policy, same start, only decision time differs.

Usage: python3 make_latdemo.py fast.npz slow.npz out.mp4 still.jpg [--noflip] [--cap=FRAMES]
Frames are simulation steps at 20 Hz (50 ms per step), so playback at 20 fps is real time.
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf"
S = 540            # panel size
TOP = 120          # header height
GAP = 24
W = 2 * S + 3 * GAP
H = TOP + S + 70
BG = (20, 33, 61)
FPS = 20
TAIL = 30          # frames held after the longer run ends


def load(p):
    z = np.load(p)
    return z["fr"], bool(z["ok"]), int(z["t_ok"])


def panel(img, flip):
    im = Image.fromarray(img)
    if flip:
        im = im.transpose(Image.ROTATE_180)
    return im.resize((S, S), Image.BICUBIC)


def main():
    fa, oka, ta = load(sys.argv[1])
    fb, okb, tb = load(sys.argv[2])
    flip = "--noflip" not in sys.argv
    cap = next((int(a.split("=")[1]) for a in sys.argv if a.startswith("--cap=")), None)
    n = max(len(fa), len(fb))
    if cap:
        n = min(n, cap)
    n += TAIL
    f_t = ImageFont.truetype(BOLD, 30)
    f_s = ImageFont.truetype(FONT, 26)
    f_b = ImageFont.truetype(BOLD, 34)
    heads = [("Ours, 50 ms / decision", "(12M head on the Pi)"),
             ("Same policy, 1.2 s / decision", "(TurboVLA's time on the Pi)")]
    runs = [(fa, oka), (fb, okb)]
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "20", "-movflags", "+faststart", sys.argv[3]], stdin=subprocess.PIPE)
    still = None
    for i in range(n):
        can = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(can)
        for k, ((fr, ok), (h1, h2)) in enumerate(zip(runs, heads)):
            x = GAP + k * (S + GAP)
            last = min(len(fr), n - TAIL) - 1
            j = min(i, last)
            can.paste(panel(fr[j], flip), (x, TOP))
            d.text((x, 22), h1, font=f_t, fill=(244, 246, 249))
            d.text((x, 68), h2, font=f_s, fill=(159, 176, 200))
            if i >= last:
                if ok:
                    msg, col = f"Success at {len(fr) / FPS:.1f} s", (46, 160, 90)
                elif last < len(fr) - 1:
                    msg, col = "Failed: bowl slid away", (200, 70, 40)
                else:
                    msg, col = "Failed", (200, 70, 40)
                bw = d.textlength(msg, font=f_b) + 40
                d.rectangle([x + 20, TOP + 20, x + 20 + bw, TOP + 76], fill=col)
                d.text((x + 40, TOP + 28), msg, font=f_b, fill=(255, 255, 255))
        d.text((GAP, TOP + S + 18),
               f"t = {i / FPS:4.1f} s     the bowl slides at 10 cm/s; same start, same seed",
               font=f_s, fill=(201, 211, 227))
        if i == len(fa) + 10:
            still = can.copy()
        proc.stdin.write(can.tobytes())
    proc.stdin.close()
    proc.wait()
    (still or can).save(sys.argv[4], quality=90)


if __name__ == "__main__":
    main()
