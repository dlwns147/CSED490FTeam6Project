# Two-camera resize on the Pi 5 CPU (the client's transform: uint8 256x256 -> float, bicubic antialias 224x224, clamp, round, uint8), 1 thread as the policy server.
# Run through ssh stdin (no file on the board). Prints ms per decision (both cameras, current frames only) by spacing between calls.
import time, numpy as np, torch
torch.set_num_threads(1); r = np.random.default_rng(0); im = [r.integers(0, 256, (256, 256, 3), dtype=np.uint8) for _ in range(2)]
def f(a):
    x = torch.from_numpy(a).permute(2, 0, 1)[None].float() / 255
    return (torch.nn.functional.interpolate(x, size=(224, 224), mode='bicubic', align_corners=False, antialias=True).clamp(0, 1) * 255).round().byte().permute(0, 2, 3, 1).numpy()[0].tobytes()
for i in range(20): f(im[i % 2])
for gap, n in ((0.4, 100),):
    t = []
    for i in range(n): time.sleep(gap); s = time.perf_counter(); f(im[0]); f(im[1]); t.append(1e3 * (time.perf_counter() - s))
    print(f'gap {gap:.1f} s  n {n}  median {np.median(t):.2f}  p95 {np.percentile(t, 95):.2f}  max {max(t):.2f} ms')
