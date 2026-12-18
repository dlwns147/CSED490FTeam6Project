# Builds code/rt_eval_e39.py from E-0038's rt_eval_e38.py (logging only, no behaviour change). Run from the project root.
#  rows[].m.obslog: [t, bowl xyz, hand xyz] at every observation (what the policy saw); logging only.
src = open('experiments/E-0038/code/rt_eval_e38.py').read()
def rep(o, n):
    global src; assert src.count(o) == 1, (o[:80], src.count(o)); src = src.replace(o, n)
rep("pend=(t,obs,OB[max(t-A.hgap,0)],pa,ref)\n", "pend=(t,obs,OB[max(t-A.hgap,0)],pa,ref)\n                if MFAM: E33.setdefault('obslog',[]).append([t]+[round(float(x),4) for x in R.sim.data.body_xpos[bid]]+[round(float(x),4) for x in R.sim.data.site_xpos[R.robots[0].eef_site_id]])\n")
rep("arr=[[int(a_),int(b_)] for a_,b_ in E33['arr']],", "arr=[[int(a_),int(b_)] for a_,b_ in E33['arr']],obslog=E33.get('obslog'),")
src = "# E-0039 rt_eval_e39.py = E-0038 rt_eval_e38.py + obslog (code/make_runner.py). E-0038 header follows.\n" + src
open('experiments/E-0039/code/rt_eval_e39.py', 'w').write(src); compile(src, 'r', 'exec'); print('ok')
