# E-0031 round 2 (persistent process per job group): runs every line of a jobs file (one rt_eval_exp31.py argument line each) in THIS process with runpy,
# so python / torch / lerobot / robosuite imports are paid once. Each job still builds its own env (LIBERO builds one env per task; every cell of the
# panel is a different task) and resets it exactly as the runner does (--reset-seed semantics unchanged: the runner's own env.reset(seed=...)).
# stdout of each job goes to its own .log (same name rule as the chain), its wall start/end/rc to <log>.t.
import sys,os,runpy,shlex,time,gc,traceback
RUNNER=os.environ.get('E31_RUNNER','/SSD/dl_imp_vla/work/E-0039/code/rt_eval_exp39.py')
for line in open(sys.argv[1]):
    line=line.strip()
    if not line: continue
    args=shlex.split(line); out=args[args.index('--out')+1]; L=out[:-4]+'log' if out.endswith('json') else out+'.log'
    s=time.time(); rc=0; os.environ['E31_T0']=repr(s)
    f=open(L,'w'); o,e=sys.stdout,sys.stderr; sys.stdout=sys.stderr=f
    try:
        sys.argv=[RUNNER]+args; g=runpy.run_path(RUNNER,run_name='__main__')
        try: g['env'].close()
        except Exception as x: print('env.close failed',x)
        del g
    except SystemExit as x: rc=x.code or 0
    except BaseException: traceback.print_exc(); rc=1
    finally:
        sys.stdout,sys.stderr=o,e; f.close(); gc.collect()
    open(L+'.t','w').write(f'{s} {time.time()} {rc}\n'); print('job',out,'rc',rc,'s',round(time.time()-s,1),flush=True)
