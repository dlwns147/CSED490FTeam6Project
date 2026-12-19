# E-0059 p9: harness episode files -> analyzer rows (one line per cell and arm). usage: p9_rows.py OUT.jsonl CELLS_SHA|- DIR [DIR...]   (files ARM_TASK_INIT.json; optional block/attempt from a sidecar BLOCKMAP json via env BLOCKMAP)
import sys,json,glob,os,re
out,sha=sys.argv[1],sys.argv[2]; bm=json.load(open(os.environ['BLOCKMAP'])) if os.environ.get('BLOCKMAP') else {}; rows=[]
for d in sys.argv[3:]:
    for f in sorted(glob.glob(d+'/*.json')):
        m=re.match(r'(ours|rival)_(\d+)_(\d+)\.json$',os.path.basename(f))
        if not m: continue
        arm,task,init=m.group(1),int(m.group(2)),int(m.group(3))
        try: x=json.load(open(f)); r=x['rows'][0]; p8=r['p8']
        except Exception as e: rows.append(dict(cell=[task,init],arm=arm,ok=None,acts=None,abort=True,file=f,note='unreadable '+str(e)[:80])); continue
        k=f'{task}:{init}'; row=dict(cell=[task,init],arm=arm,ok=bool(r['ok']),t_ok=p8.get('t_first_success'),t_end=p8.get('ticks'),acts=p8.get('acts'),acts_at_success=p8.get('acts_at_success'),hold_terminal=bool(p8.get('hold_terminal')),
            abort=bool(p8.get('aborted')),env_step_at_success=p8.get('env_step_at_success'),waits_before=p8.get('env_steps_before_loop'),cells_sha=(None if sha=='-' else sha),start_sha=(r.get('p7') or {}).get('pic_hash',{}).get('0'),
            dd=r.get('dd'),holds=p8.get('holds'),episode_wall_s=(r.get('p7') or {}).get('episode_wall_s'),file=f)
        if k in bm: row.update(bm[k])
        if os.environ.get('BLOCK'): row.update(block=int(os.environ['BLOCK']),attempt=int(os.environ.get('ATTEMPT','1')))
        rows.append(row)
open(out,'w').write(''.join(json.dumps(x)+'\n' for x in rows)); print(len(rows),'rows ->',out)
