#!/usr/bin/env python3
# Cost study driver. Every test logs PMIC power, temperature, clock and throttle flags at about 1 Hz.
# Stop early: touch ~/llm_cost/STOP. CPU frequency settings are restored in finally.
import subprocess as sp, os, re, json, time, threading, sys
R=os.path.expanduser('~/llm_cost'); OUT=R+'/results'; BIN=R+'/llama.cpp/build/bin'; M=R+'/models'; H=R+'/hefs'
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
                time.sleep(max(0,1-(time.time()-t)))
def cpu_times():
    v=list(map(int,open('/proc/stat').readline().split()[1:8])); return v[3]+v[4],sum(v)
def run(tag,cmd,timeout=2400,sample=True,env=ENV):
    if os.path.exists(R+'/STOP'): log('STOP'); sys.exit(0)
    p=f'{OUT}/{tag}'; log('run',tag)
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
MODELS=['qwen3-0.6b-q4km','llama32-1b-q4km','llama32-1b-q8','lfm2-1.2b-q4km','llama32-3b-q4km','llama31-8b-q4km']
try:
    sp.run(['gcc','-O3','-march=native','-fopenmp',R+'/membw.c','-o',R+'/membw'],check=True)
    log('stage idle'); s=Samp(OUT+'/idle.power.csv'); s.start(); time.sleep(60); s.stopf=True; s.join()
    log('stage membw'); membw('membw')
    log('stage npu'); 
    for h in ['mobilenet_v2_1.0','resnet_v1_50','yolov8s','vit_tiny','vit_small','vit_base']:
        run(f'npu_{h}_auto',['hailortcli','run',f'{H}/{h}.hef','-t','20','--measure-temp'],timeout=120)
        run(f'npu_{h}_b1',['hailortcli','run',f'{H}/{h}.hef','-t','20','--batch-size','1'],timeout=120)
        run(f'npu_{h}_lat',['hailortcli','run',f'{H}/{h}.hef','-t','10','--measure-latency','--batch-size','1'],timeout=120)
    run('npu_run2_mnet_resnet',['hailortcli','run2','-t','15','set-net',f'{H}/mobilenet_v2_1.0.hef','set-net',f'{H}/resnet_v1_50.hef'],timeout=120)
    run('npu_run2_vit_tiny_small',['hailortcli','run2','-t','20','set-net',f'{H}/vit_tiny.hef','set-net',f'{H}/vit_small.hef'],timeout=120)
    log('stage cpu vision')
    for n in ['mobilenet_v2','resnet50','vit_tiny','vit_small','vit_base']:
        run(f'cpuvis_{n}',[R+'/../hailo-venv/bin/python',R+'/cpu_vision.py',n,f'{OUT}/cpuvis_{n}.json'],timeout=600)
    log('stage model sweep')
    for m in MODELS:
        big='8b' in m
        bench(f'pp_{m}',m,p=256 if big else 512,r=2 if big else 3,timeout=2400)
        bench(f'tg_{m}',m,n=48 if big else 128,r=2 if big else 3,timeout=2400)
    log('stage sampler control (no power sampling)')
    bench('ctrl_nosamp_tg_llama32-1b-q4km','llama32-1b-q4km',n=128,sample=False)
    log('stage threads')
    for t in [1,2,3,4]:
        bench(f'threads_pp_t{t}','llama32-1b-q4km',p=256,t=t,r=2)
        bench(f'threads_tg_t{t}','llama32-1b-q4km',n=64,t=t,r=2)
    log('stage poll')
    for pl in [0,50,100]:
        bench(f'poll_tg_{pl}','llama32-1b-q4km',n=64,extra=('--poll',pl))
        bench(f'poll_pp_{pl}','llama32-1b-q4km',p=256,extra=('--poll',pl))
    log('stage frequency')
    for khz in [1500000,1800000,2100000,2400000]:
        setf(khz); time.sleep(2)
        run(f'freq_{khz}_membw',[R+'/membw','1073741824','4'],sample=False)
        for m in ['llama32-1b-q4km','llama32-3b-q4km']:
            bench(f'freq_{khz}_pp_{m}',m,p=256,r=2)
            bench(f'freq_{khz}_tg_{m}',m,n=64,r=2)
    restore()
    log('stage context depth')
    for m,ds in [('llama32-1b-q4km',[0,512,2048,4096]),('lfm2-1.2b-q4km',[0,512,2048,4096]),('llama32-3b-q4km',[0,1024,4096])]:
        for d in ds: bench(f'depth_{m}_d{d}',m,n=32,d=d,r=1,timeout=2400)
    log('stage NPU+LLM contention')
    q=sp.Popen(['hailortcli','run',f'{H}/mobilenet_v2_1.0.hef','-t','240'],stdout=open(OUT+'/contend_npu_mnet.out','w'),stderr=sp.STDOUT); time.sleep(3)
    bench('contend_llm_tg_with_npu','llama32-1b-q4km',n=64,r=3); bench('contend_llm_pp_with_npu','llama32-1b-q4km',p=256,r=3)
    q.wait()
    log('stage sustained'); s=Samp(OUT+'/sustained.power.csv'); s.start(); t0=time.time(); k=0
    with open(OUT+'/sustained.jsonl','w') as f:
        while time.time()-t0<600:
            o=sp.run([BIN+'/llama-bench','-m',M+'/llama32-3b-q4km.gguf','-p','0','-n','64','-t','4','-r','1','-o','jsonl'],capture_output=True,text=True,env=ENV).stdout
            f.write(json.dumps({'t':time.time()-t0,'k':k,'r':o})+'\n'); f.flush(); k+=1
    s.stopf=True; s.join()
    log('stage real generation')
    P='Explain in two short sentences why the sky is blue.'
    for m in MODELS:
        sp.run(['sudo','-n','sh','-c','sync; echo 3 > /proc/sys/vm/drop_caches'])
        run(f'real_cold_{m}',[BIN+'/llama-completion','-m',f'{M}/{m}.gguf','-p',P,'-n','48' if '8b' in m else '96','-t','4','--temp','0','-no-cnv','--no-display-prompt'],timeout=900)
        run(f'real_warm_{m}',[BIN+'/llama-completion','-m',f'{M}/{m}.gguf','-p',P,'-n','48' if '8b' in m else '96','-t','4','--temp','0','-no-cnv','--no-display-prompt'],timeout=900)
    log('ALL DONE')
finally:
    restore(); open(R+'/run.done','w').write('done')
