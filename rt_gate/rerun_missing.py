# Build a rerun job list from a batch: the jobs whose JSON is missing (optionally also those whose log has a Traceback).
# Prints total / done / missing BEFORE writing, so a wrong count is visible before any launch (2026-11-22 02:36 slip: unstripped paths
# made every job look missing).
#   python rerun_missing.py g113 [--out g113s] [--expect N]   -> writes /SSD/dl_imp_vla/rt/<out>.jobs
import os,sys,argparse
a=argparse.ArgumentParser(); a.add_argument('batch'); a.add_argument('--out'); a.add_argument('--expect',type=int,default=-1); A=a.parse_args()
RT='/SSD/dl_imp_vla/rt'; L=[l.strip() for l in open(f'{RT}/{A.batch}.jobs') if l.strip()]
out=lambda l:l.split('--out ')[1].strip()
M=[l for l in L if not os.path.exists(out(l))]
print(f'{A.batch}: {len(L)} jobs, {len(L)-len(M)} done, {len(M)} missing')
if A.expect>=0 and len(M)!=A.expect: sys.exit(f'count {len(M)} != expected {A.expect}; not written')
if len(M)>len(L)//2: print('WARNING: more than half missing; is the batch still running or are paths wrong?')
if A.out: open(f'{RT}/{A.out}.jobs','w').write('\n'.join(M)+'\n'); print('wrote',f'{RT}/{A.out}.jobs')
