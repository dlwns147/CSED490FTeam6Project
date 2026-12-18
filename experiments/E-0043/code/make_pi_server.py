# E-0043: builds pi_policy_server43.py from the server of E-0031 / E-0040 (string patches). Run from this folder. Changes: the client sends the raw 256x256 camera frames and the Pi resizes them itself
# (same transform as the client used: torch bicubic with antialias, 1 thread, rounded to 8 bits), timed in every decision; one log line per decision on the board (decision key, checksums of the inputs, times, temperature, clock).
# Reply after the chunk: encoder now, encoder previous, head | pre, head preparation, total, queue wait | resize now, resize previous (ms) | checksum of the two resized current frames (2 x uint32).
src = open('../../E-0031/code/pi_policy_server31.py').read()
def rep(o, n):
    global src; assert src.count(o) == 1, (o[:80], src.count(o)); src = src.replace(o, n)
rep("import sys,os,time,socket,struct,numpy as np,torch,torch.nn as nn", "import sys,os,time,socket,struct,json,zlib,numpy as np,torch,torch.nn as nn")
rep("FR=224*224*3; MSG=", "FR=256*256*3; MSG=")
rep("import threading\nLOCK=threading.Lock()\n", """import threading
LOCK=threading.Lock(); LOGF=open(os.environ['E43_LOG'],'a',buffering=1); HZ=lambda: int(open('/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq').read())//1000; TC=lambda: int(open('/sys/class/thermal/thermal_zone0/temp').read())/1000
def rsz(a):
    x=torch.from_numpy(a.copy()).permute(2,0,1)[None].float()/255
    return (torch.nn.functional.interpolate(x,size=(224,224),mode='bicubic',align_corners=False,antialias=True).clamp(0,1)*255).round().byte().permute(0,2,3,1).numpy()[0]
for _ in range(5): rsz(np.zeros((256,256,3),np.uint8))
""")
rep("reshape(224,224,3) for i in range(4)]", "reshape(256,256,3) for i in range(4)]")
rep("            t0=time.perf_counter(); now=[npu", "            r0=time.perf_counter(); raw4=fr4; fr4=[rsz(f) for f in raw4[:2]]; r1=time.perf_counter(); fr4+=[rsz(f) for f in raw4[2:]]; r2=time.perf_counter()\n            t0=time.perf_counter(); now=[npu")
rep("np.array([1e3*(t0-tm0),1e3*(tp-t2),1e3*(time.perf_counter()-tm0),wait_ms],dtype=np.float32).tobytes() if ext else b'')", "np.array([1e3*(t0-tm0)-1e3*(r2-r0),1e3*(tp-t2),1e3*(time.perf_counter()-tm0),wait_ms,1e3*(r1-r0),1e3*(r2-r1)],dtype=np.float32).tobytes()+np.array([zlib.crc32(f.tobytes()) for f in fr4[:2]],np.uint32).tobytes() if ext else b'')")
rep("        c.sendall(rep_)\n", """        c.sendall(rep_)
        y_=np.frombuffer(rep_[448:484],np.float32); LOGF.write(json.dumps(dict(t=round(time.time(),3),policy='ours',task=tid,key=[sd,ix] if ext else None,raw_crc=zlib.crc32(m[8:8+2*FR]),chunk_crc=zlib.crc32(rep_[:448]),enc_now=round(float(y_[0]),2),enc_prev=round(float(y_[1]),2),head=round(float(y_[2]),2),pre=round(float(y_[3]),2),total=round(float(y_[5]),2),wait=round(float(y_[6]),2),resize_now=round(float(y_[7]),2),resize_prev=round(float(y_[8]),2),temp=TC(),mhz=HZ()))+'\\n')
""")
open('pi_policy_server43.py', 'w').write(src); print('ok')
