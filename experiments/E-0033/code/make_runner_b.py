# Builds code/rt_eval_e33b.py from rt_eval_e33.py (call 2): --tstar (F2 common event step), --dd_lo (delay = dd_lo + Bernoulli(dd_mix), for pi0.5's 2.4 steps), t_near15 log.
src=open('experiments/E-0033/code/rt_eval_e33.py').read()
def rep(o,n):
    global src
    assert src.count(o)==1,(src.count(o),o[:70]); src=src.replace(o,n)
rep("a.add_argument('--f2',default='');","a.add_argument('--f2',default=''); a.add_argument('--tstar',type=int,default=-1); a.add_argument('--dd_lo',type=int,default=1);")
rep("dd=(1+int(DMR.random()<A.dd_mix))","dd=(A.dd_lo+int(DMR.random()<A.dd_mix))")
rep("if A.f2 and E33['fired'] is None and E33['t_arr0'] is not None and t>=E33['t_arr0']+E33['ev_off']:",
    "if A.f2 and E33['fired'] is None and ((A.tstar>=0 and t>=A.tstar) or (A.tstar<0 and E33['t_arr0'] is not None and t>=E33['t_arr0']+E33['ev_off'])):")
rep("        E33['tpos'].append(R.sim.data.body_xpos[bid][:3].copy());",
    "        if E33.get('t_near15') is None and float(np.linalg.norm(R.sim.data.site_xpos[R.robots[0].eef_site_id]-R.sim.data.body_xpos[bid]))<0.15: E33['t_near15']=t\n        E33['tpos'].append(R.sim.data.body_xpos[bid][:3].copy());")
rep("E33R=dict(fired=E33['fired'],","E33R=dict(t_near15=E33.get('t_near15'),fired=E33['fired'],")
open('experiments/E-0033/code/rt_eval_e33b.py','w').write(src); print('ok')
