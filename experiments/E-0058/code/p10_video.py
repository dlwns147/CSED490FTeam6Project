# E-0058 p10: compose demo/videos/2026-12-19/single_pass_demo.mp4 from the four VID_*_e0.npz (birdview frames every 2 env steps = 0.1 s) + json outcomes.
# Usage: p10_video.py RUN_DIR OUT.mp4 OUT_STILL.png
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
import subprocess
D, OUT, STILL = sys.argv[1:4]; FB = '/login2-home/leesangjun/.local/share/fonts/NanumGothic-Bold.ttf'
f = lambda n: ImageFont.truetype(FB, n)
P = 420; GAP = 40; Wd = 2 * P + GAP; TOP = 64; LAB = 66; BOT = 44; Hd = TOP + LAB + P + BOT
def load(n):
    z = np.load(f'{D}/VID_{n}_e0.npz'); r = json.load(open(f'{D}/{n}.json'))['rows'][0]
    fr = np.stack([np.asarray(Image.fromarray(x[0][140:440, 150:450]).resize((P, P), Image.LANCZOS)) for x in z['fr']])
    return dict(fr=fr, t=z['t'], ok=bool(r['ok']), t_end=int(r['t_ok'] if r['ok'] else r['t']))
def frame(A, B, i, clock, title, tag, final=None):
    im = Image.new('RGB', (Wd, Hd), (18, 18, 18)); d = ImageDraw.Draw(im)
    d.text((16, 12), title, font=f(32), fill=(255, 255, 255)); d.text((Wd - 16, 18), clock + ('  · ' + tag if tag else ''), font=f(26), fill=(255, 220, 90), anchor='ra')
    for j, (S, lab) in enumerate(((A, '빠른 정책 0.1초'), (B, '늦춘 정책 1.2초'))):
        x0 = j * (P + GAP); k = min(i, len(S['fr']) - 1); done = i >= len(S['fr']) - 1
        d.text((x0 + 4, TOP + 2), lab, font=f(28), fill=(255, 255, 255))
        if done:
            txt, col = (('성공', (90, 230, 130)) if S['ok'] else ('실패: 접시가 떠남', (255, 100, 100)))
        else: txt, col = '진행 중', (170, 170, 170)
        d.text((x0 + 4, TOP + 36), txt, font=f(24), fill=col)
        im.paste(Image.fromarray(S['fr'][k]), (x0, TOP + LAB))
        if done: d.rectangle([x0, TOP + LAB, x0 + P - 1, TOP + LAB + P - 1], outline=col, width=6)
    if final: d.text((Wd // 2, Hd - BOT // 2), final, font=f(24), fill=(255, 255, 255), anchor='mm')
    return np.asarray(im)
R = {n: load(n) for n in ('FAST_rest', 'SLOW_rest', 'FAST_pass', 'SLOW_pass')}; out = []; FIN = '시뮬레이션 · 같은 정책, 계산 시간만 다름'
for n, v in R.items(): print(n, len(v['fr']), v['ok'], v['t_end'])
# scene 1: plate at rest, 2x speed (one output frame = 0.1 s robot time; output 20 fps)
A, B = R['FAST_rest'], R['SLOW_rest']; n1 = max(len(A['fr']), len(B['fr']))
for i in range(n1): out.append(frame(A, B, i, '로봇 시간 %4.1f초' % (A['t'][min(i, len(A['t']) - 1)] * 0 + i * 0.1), '접시가 가만히 있음', '2배속'))
out += [out[-1]] * 40
# scene 2: plate passes once, real time (each 0.1 s frame shown 2 output frames)
A, B = R['FAST_pass'], R['SLOW_pass']; n2 = max(len(A['fr']), len(B['fr'])); last = None
for i in range(n2):
    last = frame(A, B, i, '로봇 시간 %4.1f초' % (i * 0.1), '접시가 한 번만 지나감', '실시간'); out += [last, last]
fin_scene = frame(A, B, n2, '로봇 시간 %4.1f초' % ((n2 - 1) * 0.1), '접시가 한 번만 지나감', '실시간', FIN)
out += [last] * 40; out += [fin_scene] * 60
pp = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{Wd}x{Hd}', '-r', '20', '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '23', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for x in out: pp.stdin.write(np.ascontiguousarray(x).tobytes())
pp.stdin.close(); assert pp.wait() == 0
Image.fromarray(fin_scene).save(STILL); print('frames', len(out), 'seconds', len(out) / 20, Wd, Hd)
