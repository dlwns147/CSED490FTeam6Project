#!/usr/bin/env python3
# Cost study driver. Every test logs PMIC power, temperature, clock and throttle flags at about 1 Hz.
# Stop early: touch ~/llm_cost/STOP. CPU frequency settings are restored in finally.
import subprocess as sp, os, re, json, time, threading, sys
R=os.path.expanduser('~/llm_cost'); OUT=R+'/results4'; BIN=R+'/llama.cpp/build/bin'; M=R+'/models'; H=R+'/hefs'
os.makedirs(OUT,exist_ok=True); ENV=dict(os.environ,LD_LIBRARY_PATH=BIN)
CPUF='/sys/devices/system/cpu/cpufreq/policy0/'
ORIG={k:open(CPUF+k).read().strip() for k in ['scaling_governor','scaling_max_freq','scaling_min_freq']}
def log(*a):
    s=time.strftime('%F %T ')+' '.join(map(str,a)); print(s,flush=True); open(R+'/progress.log','a').write(s+'\n')
def adc():
    t=sp.run(['vcgencmd','pmic_read_adc'],capture_output=True,text=True).stdout; A={};V={}
    for l in t.splitlines():
        m=re.match(r'\s*(\S+)_([AV]) \S+=([\d.]+)',l)
        if m: (A if m[2]=='A' else V)[m[1]]=float(m[3])
    r={k:A[k]*V[k] for k in A if k in V}; r['total']=sum(r.values()); return r
class Samp(threading.Thread):
    def __init__(s,path): super().__init__(daemon=True); s.p=path; s.stopf=False
    def run(s):
        with open(s.p,'w') as f:
            f.write('t,total_W,core_W,ddr_W,sys3v3_W,temp_C,arm_MHz,throttled\n')
            while not s.stopf:
                t=time.time(); a=adc()
                tmp=sp.run(['vcgencmd','measure_temp'],capture_output=True,text=True).stdout
                clk=sp.run(['vcgencmd','measure_clock','arm'],capture_output=True,text=True).stdout
                thr=sp.run(['vcgencmd','get_throttled'],capture_output=True,text=True).stdout
                tv=re.findall(r'[0-9.]+',tmp)[0]
                f.write(f"{t:.2f},{a['total']:.3f},{a.get('VDD_CORE',0):.3f},{a.get('DDR_VDD2',0)+a.get('DDR_VDDQ',0):.3f},{a.get('3V3_SYS',0):.3f},{tv},{int(clk.split('=')[1])/1e6:.0f},{thr.strip().split('=')[1]}\n"); f.flush()
                time.sleep(max(0,0.5-(time.time()-t)))
def cpu_times():
    v=list(map(int,open('/proc/stat').readline().split()[1:8])); return v[3]+v[4],sum(v)
def cool(limit=58,maxwait=150):
    t0=time.time()
    while time.time()-t0<maxwait:
        v=float(re.findall(r'[0-9.]+',sp.run(['vcgencmd','measure_temp'],capture_output=True,text=True).stdout)[0])
        if v<limit: return
        time.sleep(3)
def run(tag,cmd,timeout=2400,sample=True,env=ENV):
    if os.path.exists(R+'/STOP'): log('STOP'); sys.exit(0)
    p=f'{OUT}/{tag}'; cool(); log('run',tag)
    s=Samp(p+'.power.csv') if sample else None
    if s: s.start()
    i0,t0c=cpu_times(); t0=time.time()
    with open(p+'.out','w') as o, open(p+'.err','w') as e:
        q=sp.Popen(cmd,stdout=o,stderr=e,env=env,shell=isinstance(cmd,str)); 
        dl=time.time()+timeout; st=None; ru=None
        while True:
            pid,st,ru=os.wait4(q.pid,os.WNOHANG)
            if pid: break
            if time.time()>dl: q.terminate(); pid,st,ru=os.wait4(q.pid,0); log('TIMEOUT',tag); break
            time.sleep(0.2)
    t1=time.time(); i1,t1c=cpu_times()

# Tests the weight-pass staircase: passes(B) = floor(B/4) + B mod 4. Should give step(3) much slower than step(4).
import random
random.seed(7)
LV='1,2,3,4,5,6,7,8,12,16'
try:
    log('round4 clip embeddings')
    for h in ['clip_resnet_50','clip_resnet_50x4','clip_vit_b_16']:
        run(f'clipembed_{h}',[R+'/../hailo-venv/bin/python',R+'/clip_npu.py',h,R+'/inet300',f'{OUT}/embed_{h}.npz'],timeout=900)
    log('round4 staircase')
    J=[('llama32-1b-q4km',4,[],0),('llama32-1b-q4km',4,[],1),('llama32-1b-q4km',4,['--no-repack'],0),('llama32-1b-q8',4,[],0),('qwen3-0.6b-q4km',4,[],0),('llama32-3b-q4km',4,[],0),('llama32-1b-q4km',2,[],0),('llama32-1b-q4km',3,[],0)]
    random.shuffle(J)
    for m,t,x,r in J:
        run(f'stair_{m}_t{t}{"_norepack" if x else ""}_r{r}',[BIN+'/llama-batched-bench','-m',f'{M}/{m}.gguf','-c','4096','-b','2048','-ub','512','-npp','8','-ntg','32','-npl',LV,'-t',str(t),'-tb',str(t),*x],timeout=2400)
    log('ROUND4 DONE')
finally:
    open(R+'/run4.done','w').write('done')
