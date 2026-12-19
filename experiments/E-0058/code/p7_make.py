# E-0058 p7: builds rt_eval_p7.py from rt_eval_p6.py (string patches, logging only): observation age at every applied action (step of the action minus step of the observation the running plan was computed from) -> rows[i]['age'].
src = open('rt_eval_p6.py').read()
def rep(o, n):
    global src; assert src.count(o) == 1, (o[:70], src.count(o)); src = src.replace(o, n)
rep("ninf=0; holds=0; dmin=9.0; TK=None", "ninf=0; holds=0; dmin=9.0; TK=None; t_obs=0; AGE=[]")
rep("E33['arr'].append((pend[0],t));", "E33['arr'].append((pend[0],t)); t_obs=pend[0];")
rep("act=plan[i].astype(np.float64); grip=float(act[6]); acts+=1\n        else: act=np.array([0,0,0,0,0,0,grip],dtype=np.float64); holds+=1\n        if A.oclose", "act=plan[i].astype(np.float64); grip=float(act[6]); acts+=1; AGE.append(t-t_obs)\n        else: act=np.array([0,0,0,0,0,0,grip],dtype=np.float64); holds+=1\n        if A.oclose")
rep("        if A.stay: rows[-1]['stay']=", "        rows[-1]['age']=AGE; rows[-1]['arr']=[list(map(int,x)) for x in E33['arr']];rows[-1]['dd_asked']=(DD[:] if A.dauto else [A.d]*len(E33['arr']))\n        if A.stay: rows[-1]['stay']=")
open('rt_eval_p7.py', 'w').write(src); print('ok')
