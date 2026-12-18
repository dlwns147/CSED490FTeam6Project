# E-0043, runs on the Pi: TurboVLA (216M, FP32 ONNX, onnxruntime, 4 threads) with its image and state preparation and its output step on the Pi. Only the text features come from outside (stored per instruction).
# Protocol of baselines/serve_turbovla2.py (pickle) on 127.0.0.1:9913: raw uint8 256x256 frames, raw state, instruction -> 12x7 chunk and times. ms = preparation + network + output step, from the moment the request is unpacked.
# One log line per decision on the board. Usage: pi_tv_server43.py CKPT_NAME MODEL.onnx AUX.npz ; stops after PI_SERVER_HOURS.
import socket, struct, pickle, time, os, sys, json, zlib, numpy as np, onnxruntime as ort
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from tv_io import IO
import numpy.core.multiarray, numpy.core.numeric  # the client pickles with numpy 2, the Pi has numpy 1.24: same modules, new names
for k in ('', '.multiarray', '.numeric'): sys.modules['numpy._core' + k] = sys.modules['numpy.core' + k]
CK = sys.argv[1]; io = IO(sys.argv[3]); so = ort.SessionOptions(); so.intra_op_num_threads = 4; s = ort.InferenceSession(sys.argv[2], so, providers=['CPUExecutionProvider'])
LOG = open(os.environ['E43_LOG'], 'a', buffering=1); rf = lambda p: int(open(p).read()); rss = lambda k: next(int(l.split()[1]) // 1024 for l in open('/proc/self/status') if l.startswith(k))
def rd(c, n):
    b = bytearray()
    while len(b) < n:
        d = c.recv(n - len(b))
        if not d: return None
        b += d
    return bytes(b)
srv = socket.socket(); srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); srv.bind(('127.0.0.1', 9913)); srv.listen(2); srv.settimeout(30); print('ready', CK, flush=True)
end = time.time() + float(os.environ['PI_SERVER_HOURS']) * 3600; n = 0
while time.time() < end:
    try: c, _ = srv.accept()
    except socket.timeout: continue
    c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); c.settimeout(None)
    while True:
        h = rd(c, 4)
        if h is None: c.close(); break
        b = rd(c, struct.unpack('!I', h)[0])
        if b is None: c.close(); break
        m = pickle.loads(b)
        if m.get('reset'): out = dict(ok=True, ck=CK, where='pi')
        else:
            t0 = time.perf_counter(); a, w = m['images']['observation.images.image'], m['images']['observation.images.image2']; pix, st = io.pre(a, w, m['state']); tt, kpm, sam = io.text(m['task']); t1 = time.perf_counter()
            y = s.run(None, dict(pix=pix, state=st, tt=tt, kpm=kpm, sam=sam))[0]; t2 = time.perf_counter(); ch = io.post(y[0]); t3 = time.perf_counter()
            out = dict(chunk=ch, ms=1e3 * (t3 - t0), prep=1e3 * (t1 - t0), net=1e3 * (t2 - t1), post=1e3 * (t3 - t2), ck=CK, where='pi')
        q = pickle.dumps(out); c.sendall(struct.pack('!I', len(q)) + q)
        if 'chunk' in out:
            n += 1; LOG.write(json.dumps(dict(t=round(time.time(), 3), policy='tv_' + CK, n=n, key=m.get('key'), raw_crc=zlib.crc32(w.tobytes(), zlib.crc32(a.tobytes())), chunk_crc=zlib.crc32(ch.tobytes()), prep=round(out['prep'], 2), net=round(out['net'], 2), post=round(out['post'], 3), total=round(out['ms'], 2), temp=rf('/sys/class/thermal/thermal_zone0/temp') / 1000, mhz=rf('/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq') // 1000, rss_mb=rss('VmRSS'), peak_mb=rss('VmHWM'))) + '\n')
