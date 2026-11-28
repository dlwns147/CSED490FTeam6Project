import sys; sys.path.insert(0,'/NAS/SJ/POSTECH/dl_imp/project/cost_study/analysis')
from load import *
import glob,re
print('GRID freq t kind ts sd W core ddr J Jnet Tmax mhzmin soft n busy')
for k in ['tg','pp']:
  for f in [1500000,1800000,2100000,2400000]:
    for t in [1,2,3,4]:
      b=bench(f'grid_{f}_t{t}_{k}')
      print(k,f//1000,t,*(f'{b[x]:.3f}' for x in ['ts','sd','W','core','ddr','J','Jnet']),b['Tmax'],b['mhzmin'],round(b['soft'],2),b['n'],round(b['busy'],2),b['samples'] and [round(s,2) for s in b['samples']])
print('THR')
for m in ['qwen3-0.6b-q4km','lfm2-1.2b-q4km','llama32-3b-q4km']:
  for k in ['tg','pp']:
    for t in [1,2,3,4]:
      b=bench(f'thr_{m}_t{t}_{k}')
      print(m,k,t,*(f'{b[x]:.3f}' for x in ['ts','sd','W','J']),b['Tmax'],round(b['soft'],2),b['n'],round(b['rss']))
print('DT')
for m,ds in [('llama32-1b-q4km',[0,2048,4096]),('lfm2-1.2b-q4km',[0,2048,4096]),('llama32-3b-q4km',[2048])]:
  for d in ds:
    for t in [2,4]:
      b=bench(f'dt_{m}_d{d}_t{t}')
      print(m,d,t,*(f'{b[x]:.3f}' for x in ['ts','sd','W','J']) if b.get('W') else b['ts'],b.get('Tmax'),round(b.get('soft',-1),2),b.get('n'),round(b['rss']),round(b['dur']))
print('CONT')
for nm in ['none','vit_base','yolov8s','mobilenet']:
  for t in [2,4]:
    for k in ['tg','pp']:
      b=bench(f'cont_{nm}_t{t}_{k}')
      fp=f'{R}/cont_{nm}_t{t}_{k}.npu.out'; fps=[]
      if os.path.exists(fp):
        fps=[float(x) for x in re.findall(r'FPS: ([\d.]+)',open(fp,errors='ignore').read())]
      print(nm,t,k,*(f'{b[x]:.3f}' for x in ['ts','sd','W','J']),b['Tmax'],round(b['soft'],2),'npuFPS',(round(st.median(fps),2),len(fps)) if fps else None)
print('NPU')
for t in glob.glob(R+'/npu_*.out'):
  s=open(t,errors='ignore').read(); print(t.split('/')[-1],re.findall(r'FPS: ([\d.]+)',s)[-1:],s[-300:].replace('\n',' | ')[-220:]); m=json.load(open(t[:-3]+'meta.json')); print(' busy',m['cpu_busy_frac'])
  w=rows(os.path.basename(t)[:-4]); print(' W',st.mean(x['total_W'] for x in w), 'sys3', st.mean(x['sys3v3_W'] for x in w))
print('CPUVIS')
for n in ['mobilenet_v2','resnet50','vit_tiny','vit_small','vit_base']:
  j=json.load(open(f'{R}/cpuvis_{n}.json')); w=window(rows(f'cpuvis_{n}'),j['infer_start'],j['infer_end'])
  print(n,j['params'],j['macs'],round(j['fps'],2),round(j['p50_ms'],2),{k:round(v,2) for k,v in w.items()},'J/frame',round(w['W']/j['fps'],4),'net',round((w['W']-IDLE)/j['fps'],4))
print('REAL')
for t in sorted(glob.glob(R+'/real_*.out')):
  tag=os.path.basename(t)[:-4]; e=open(R+'/'+tag+'.err',errors='ignore').read(); m=json.load(open(R+'/'+tag+'.meta.json'))
  g=lambda p:(re.search(p,e) or [None,None])[1]
  print(tag,'st',m['status'],'rssMB',m['maxrss_kB']//1024,'load',g(r'load time =\s*([\d.]+)'),'pe',g(r'prompt eval time =.*?([\d.]+) tokens per second'),'ev',g(r'[^t] eval time =.*?([\d.]+) tokens per second'),'dur',round(m['end']-m['start'],1),'sysS',round(m['sys_s'],1))
  print('   ',open(t,errors='ignore').read()[:110].replace('\n',' '))
