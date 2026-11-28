# Write the lines of JOBS whose --out json is missing (and that are not running now) to OUT, with --label_rport / --rport remapped
# round-robin onto the listening ports in PORTS (comma list; empty = keep). Prints the count.   python rerun_missing2.py JOBS OUT [PORTS]
import sys,os,re,socket
J,O=sys.argv[1],sys.argv[2]; P=[int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '').split(',') if x]
alive=[p for p in P if socket.socket().connect_ex(('127.0.0.1',p))==0]
run=os.popen("ps -eo args | grep '[r]t_eval_exp.py'").read()
L=[l.strip() for l in open(J) if l.strip()]; L=[l for l in L if not os.path.exists(l.split('--out ')[1].strip()) and l.split('--out ')[1].strip() not in run]
for i,l in enumerate(L):
    if alive: L[i]=re.sub(r'--(label_rport|rport) \d+',lambda m:'--%s %d'%(m.group(1),alive[i%len(alive)]),l)
open(O,'w').write('\n'.join(L)+('\n' if L else '')); print(len(L))
