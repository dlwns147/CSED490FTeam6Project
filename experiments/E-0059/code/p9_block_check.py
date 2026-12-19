# E-0059 p9 part 4: the registered broken-block check of one block attempt, BLIND to scores (success flags are used only through the analyzer's row validity: aborted / ended early / missing).
# usage: p9_block_check.py OUTDIR BLOCK ATTEMPT [--dry] [--attempts FILE]   writes OUTDIR/block_check.json and appends one line to the attempts file (default results/board/attempts.jsonl; dry: OUTDIR/attempts.jsonl)
import sys,os,re,json,glob,collections; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059_throughput as T, analyze_e0059 as A
O,B,ATT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); dry='--dry' in sys.argv; AF=(sys.argv[sys.argv.index('--attempts')+1] if '--attempts' in sys.argv else (O+'/attempts.jsonl' if dry else 'experiments/E-0059/results/board/attempts.jsonl'))
S=json.load(open('experiments/E-0059/results/panel70_schedule.json')); blk=[x for x in S['blocks'] if x['block']==B][0]; cells=[(x['task'],x['init']) for x in blk['cells']]
Man=json.load(open('experiments/E-0059/results/panel210_manifest.json'))['cells']; EXP=[l.split() for l in open('experiments/E-0059/results/board/expected_hashes.txt')]; EXPS={(a,b) for a,b in EXP}
rd=lambda f: open(f).read() if os.path.exists(f) else ''
f=dict(rc_list=[],end_lines=0,end_lines_expected=2*len(cells),throttled_word=None,max_gap_s=0.0,wall_h=0.0); extra=[]
runs=[l for l in rd(O+'/runs.txt').splitlines() if l.startswith('EPISODE')]; f['end_lines']=len(runs)
for l in runs:
    m=re.search(r'rc=(\d+)',l); f['rc_list'].append(int(m.group(1)) if m else 1)
for l in rd(O+'/chain_rc.txt').splitlines():
    m=re.search(r'rc=(\d+)',l); f['rc_list'].append(int(m.group(1)) if m else 1)
if not os.path.exists(O+'/chain_rc.txt'): f['rc_list'].append(99); extra.append('chain left no exit line')
pf=rd(O+'/preflight_fail.txt').strip()
if pf:
    if pf.startswith('throttled'): f['throttled_word']=int(pf.split()[1],16)
    elif pf=='port_busy' or pf=='competing_pi_process': f['competing_pi_process']=1
    else: f['loaded_hash_mismatch']=1
flags=set(rd(O+'/flags.txt').split())
for k,n in (('tunnel_ok','tunnel_lost'),('relay_ok','relay_lost'),('server_ok','server_lost')): f[k]=n not in flags
# throttled word over every state file
th=[]
for fn in glob.glob(O+'/pi_state_*.txt'):
    for m in re.finditer(r'throttled=(0x[0-9a-fA-F]+)',rd(fn)): th.append(int(m.group(1),16))
if th and f['throttled_word'] is None: f['throttled_word']=max(th,key=lambda x:x&0xF)
# loaded hashes
bad=0
for fn in ('pi_loaded_ours.txt','pi_loaded_rival.txt','pi_new_hashes.txt'):
    for l in rd(O+'/'+fn).splitlines():
        z=l.split()
        if len(z)==2 and re.fullmatch(r'[0-9a-f]{64}',z[0]):
            if (z[0],os.path.basename(z[1])) not in EXPS: bad+=1; extra.append(f'unregistered hash {z[1]}')
if bad: f['loaded_hash_mismatch']=bad
for fn in ('pi_loaded_ours.txt','pi_loaded_rival.txt'):
    if not any(re.fullmatch(r'[0-9a-f]{64}',(l.split() or [''])[0]) for l in rd(O+'/'+fn).splitlines()): f['loaded_hash_mismatch']=f.get('loaded_hash_mismatch',0)+1; extra.append(f'{fn} empty')
# rows
tags=collections.Counter(re.search(r'EPISODE (\S+)',l).group(1) for l in runs); f['rows_doubled']=sum(1 for v in tags.values() if v>1)
miss=aborted=early=hashmis=seedmis=posmis=arr=0; gap=0.0; ours_dec=0; starts={}
for task,init in cells:
    for arm in T.ARMS:
        fn=f'{O}/eps/{arm}_{task}_{init}.json'
        if not os.path.exists(fn): miss+=1; continue
        try: r=json.load(open(fn))['rows'][0]; p8=r['p8']; p7=r['p7']
        except Exception: miss+=1; continue
        row=dict(ok=bool(r['ok']),t_ok=p8.get('t_first_success'),t_end=p8.get('ticks'),acts=p8.get('acts'),acts_at_success=p8.get('acts_at_success'),hold_terminal=bool(p8.get('hold_terminal')),abort=bool(p8.get('aborted')),env_step_at_success=p8.get('env_step_at_success'),waits_before=p8.get('env_steps_before_loop'))
        try: T.score_row(row)
        except A.Refused as e:
            if row['abort'] or 'abort' in str(e): aborted+=1
            else: early+=1
        s0=(p7.get('pic_hash') or {}).get('0'); starts[(task,init,arm)]=s0
        if s0!=Man[f'{task}:{init}']['pix_sha']: hashmis+=1
        dec=p7.get('decisions') or []; w=[x['wall'] for x in dec if x.get('wall') is not None]
        if len(w)>1: gap=max(gap,max(b-a for a,b in zip(w,w[1:])))
        if arm=='ours':
            sv=p7.get('srv') or []; ours_dec+=len(sv); seed=5000*10**6+task*100+init
            if len(sv)!=len(dec): arr+=1
            for i,x in enumerate(sv):
                x7=x['x7']
                if x7[2]!=seed: seedmis+=1
                if x7[3]!=i: posmis+=1
            ta=[x['x7'][0] for x in sv]
            if any(b<=a for a,b in zip(ta,ta[1:])): arr+=1
        else:
            if len(r.get('dd') or [])!=len(dec): arr+=1
for task,init in cells:
    if starts.get((task,init,'ours'))!=starts.get((task,init,'rival')): hashmis+=1
srvlines=len([l for l in rd(O+'/srv_p8.jsonl').splitlines() if l.strip()])
if srvlines!=ours_dec: arr+=1; extra.append(f'server lines {srvlines} != ours decisions {ours_dec}')
f.update(rows_missing=miss,rows_aborted=aborted,rows_early=early,start_hash_mismatch=hashmis,seed_mismatch=seedmis,position_mismatch=posmis,arrivals_mismatch=arr,max_gap_s=gap)
mk={}
for l in rd(O+'/marks.txt').splitlines():
    a,b=l.split(); mk[a]=float(b)
f['wall_h']=((mk['chain_end']-mk['chain_start'])/3600) if 'chain_end' in mk and 'chain_start' in mk else 99.0
if 'chain_end' not in mk: extra.append('no chain_end mark')
reasons=T.broken_block_reasons(f)+extra; rec=dict(block=B,attempt=ATT,broken=bool(reasons),reasons=reasons,wall_h=f['wall_h'],facts={k:v for k,v in f.items()},dry=dry)
json.dump(rec,open(O+'/block_check.json','w'),indent=1,default=str); open(AF,'a').write(json.dumps(rec,default=str)+'\n'); print('block',B,'attempt',ATT,'BROKEN' if rec['broken'] else 'valid',reasons); sys.exit(0)
