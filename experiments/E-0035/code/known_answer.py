# E-0035 known-answer / decision-case check for analyze2.py. Usage: python known_answer.py SYN_DIR OUT_DIR
# SYN_DIR has base/ (E-0034 OURS rows doubled to 20 episodes, init0 0), N/ (E-0034 PI0 rows doubled: F3 +18 pp known from E-0034, static identical),
# Nkill/ (= base), Nreg/ (= N with 3 of 10 static episodes per task lost), Nmiss/ (= N without F3 tasks 0-4).
import subprocess,sys,json,os
S,K=sys.argv[1:3]; os.makedirs(K,exist_ok=True); L=[]
for name,arm in (('WIN','N'),('KILL_null','Nkill'),('KILL_regression','Nreg'),('missing_half','Nmiss')):
    o=f'{K}/{name}'; subprocess.run(['python','experiments/E-0035/code/analyze2.py',f'{S}/base',f'{S}/{arm}',o,'--boot','4000'],stdout=subprocess.DEVNULL,check=True)
    for f in ('per_unit.jsonl','outputs.jsonl'): os.remove(f'{o}/{f}')
    r=json.load(open(f'{o}/verdict_record.json')); P=r['primary_F3_N_minus_base']; G=r['regression_static_N_minus_base']
    L.append(f"{name}: decision={r['decision']} F3 N-base {P['point']:+.3f} [{P['lo']:+.3f}, {P['hi']:+.3f}] static N-base {G['point']:+.3f} [{G['lo']:+.3f}, {G['hi']:+.3f}] missing N cells F3={len(r['missing_cells']['F3_v10']['N'])}")
open(f'{K}/summary.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
