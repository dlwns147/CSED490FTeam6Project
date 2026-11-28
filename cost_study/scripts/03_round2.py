#!/usr/bin/env python3
# Cost study driver. Every test logs PMIC power, temperature, clock and throttle flags at about 1 Hz.
# Stop early: touch ~/llm_cost/STOP. CPU frequency settings are restored in finally.
import subprocess as sp, os, re, json, time, threading, sys
R=os.path.expanduser('~/llm_cost'); OUT=R+'/results2'; BIN=R+'/llama.cpp/build/bin'; M=R+'/models'; H=R+'/hefs'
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
    if s: s.stopf=True; s.join()
    json.dump({'tag':tag,'cmd':cmd if isinstance(cmd,str) else ' '.join(cmd),'start':t0,'end':t1,'status':st,'maxrss_kB':ru.ru_maxrss,'user_s':ru.ru_utime,'sys_s':ru.ru_stime,'cpu_busy_frac':1-(i1-i0)/max(1,t1c-t0c)},open(p+'.meta.json','w'))
    if st: log('FAILED',tag,st)
def bench(tag,model,p=0,n=0,t=4,r=3,d=0,extra=(),**kw):
    run(tag,[BIN+'/llama-bench','-m',f'{M}/{model}.gguf','-p',str(p),'-n',str(n),'-t',str(t),'-r',str(r),'-d',str(d),'-o','jsonl',*map(str,extra)],**kw)
def sudo(path,val): sp.run(['sudo','-n','sh','-c',f'echo {val} > {path}'],check=True)
def setf(khz,gov='performance'):
    sudo(CPUF+'scaling_governor',gov); sudo(CPUF+'scaling_max_freq',khz)
def restore():
    sudo(CPUF+'scaling_governor',ORIG['scaling_governor']); sudo(CPUF+'scaling_max_freq',ORIG['scaling_max_freq']); sudo(CPUF+'scaling_min_freq',ORIG['scaling_min_freq']); log('restored',ORIG)
def membw(tag):
    for sz in [262144,1048576,1073741824]:
        for t in [1,2,3,4]:
            if sz==1073741824 and t==4: pass
            run(f'{tag}_{sz}_t{t}',[R+'/membw',str(sz),str(t)],sample=False)

import random
random.seed(6)
ALL=['qwen3-0.6b-q4km','llama32-1b-q4km','llama32-1b-q8','lfm2-1.2b-q4km','llama32-3b-q4km','llama31-8b-q4km']
try:
    log('stage npu rerun')
    h='mobilenet_v2_1.0'
    run(f'npu_{h}_auto',['hailortcli','run',f'{H}/{h}.hef','-t','20'],timeout=120)
    run(f'npu_{h}_b1',['hailortcli','run',f'{H}/{h}.hef','-t','20','--batch-size','1'],timeout=120)
    log('stage cpu vision')
    for n in ['mobilenet_v2','resnet50','vit_tiny','vit_small','vit_base']:
        run(f'cpuvis_{n}',[R+'/../hailo-venv/bin/python',R+'/cpu_vision.py',n,f'{OUT}/cpuvis_{n}.json'],timeout=600)
    log('stage threads x freq, shuffled')
    G=[(f,t,k) for f in [1500000,1800000,2100000,2400000] for t in [1,2,3,4] for k in ['pp','tg']]
    random.shuffle(G)
    for f,t,k in G:
        setf(f); time.sleep(1)
        a=dict(p=384) if k=='pp' else dict(n=96)
        bench(f'grid_{f}_t{t}_{k}','llama32-1b-q4km',t=t,r=2,**a)
    restore()
    log('stage threads on other models')
    C=[(m,t,k) for m in ['qwen3-0.6b-q4km','llama32-3b-q4km','lfm2-1.2b-q4km'] for t in [1,2,3,4] for k in ['pp','tg']]
    random.shuffle(C)
    for m,t,k in C:
        a=dict(p=256) if k=='pp' else dict(n=64)
        bench(f'thr_{m}_t{t}_{k}',m,t=t,r=2,**a)
    log('stage depth x threads')
    Dp=[(m,d,t) for m in ['llama32-1b-q4km','lfm2-1.2b-q4km'] for d in [0,2048,4096] for t in [2,4]]+[('llama32-3b-q4km',2048,2),('llama32-3b-q4km',2048,4)]
    random.shuffle(Dp)
    for m,d,t in Dp:
        bench(f'dt_{m}_d{d}_t{t}',m,n=32,d=d,t=t,r=2,timeout=2400)
    log('stage contention')
    for nm,hf in [('none',None),('vit_base','vit_base'),('yolov8s','yolov8s'),('mobilenet','mobilenet_v2_1.0')]:
        for t in [2,4]:
            for k,a in [('tg',dict(n=64)),('pp',dict(p=256))]:
                cool()
                q=None
                if hf:
                    q=sp.Popen(['hailortcli','run',f'{H}/{hf}.hef','-t','300'],stdout=open(f'{OUT}/cont_{nm}_t{t}_{k}.npu.out','w'),stderr=sp.STDOUT); time.sleep(3)
                bench(f'cont_{nm}_t{t}_{k}','llama32-1b-q4km',t=t,r=2,**a)
                if q: q.terminate(); q.wait()
    log('stage real generation')
    P='Explain in two short sentences why the sky is blue.'
    for m in ALL:
        c=[BIN+'/llama-completion','-m',f'{M}/{m}.gguf','-p',P,'-c','2048','-n','48' if '8b' in m else '96','-t','4','--temp','0','-no-cnv','--no-display-prompt']
        cool(); sp.run(['sudo','-n','sh','-c','sync; echo 3 > /proc/sys/vm/drop_caches'])
        run(f'real_cold_{m}',c,timeout=900); run(f'real_warm_{m}',c,timeout=900)
    log('ALL DONE')
finally:
    restore(); open(R+'/run2.done','w').write('done')
