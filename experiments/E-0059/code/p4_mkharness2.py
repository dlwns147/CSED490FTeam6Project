# E-0059 p4: rt_eval_p4v2.py (tag p4-v2) = rt_eval_p4.py (p4-v1) + P4_ZEROV=0 (a pose write-back that leaves the velocities as they are) + per-tick hashes of the executed action and of qpos/qvel, and a hash of the pictures every decision reads (all recorded in rows[0]['p4']['tick'])
s=open('rt_eval_p4.py').read()
a="R.sim.data.qvel[_vv:_vv+6]=0; R.sim.forward()"; assert s.count(a)==1
s=s.replace(a,"(R.sim.data.qvel.__setitem__(slice(_vv,_vv+6),0) if os.environ.get('P4_ZEROV','1')=='1' else None); R.sim.forward()")
a="                pend=(t,obs,OB[max(t-A.hgap,0)],pa,ref)\n"; assert s.count(a)==1
s=s.replace(a,a+"                P4_DEC.append((t,hashlib.sha256(b''.join(np.ascontiguousarray(v).tobytes() for k_,v in sorted(obs['pixels'].items()))).hexdigest()[:10],hashlib.sha256(b''.join(np.ascontiguousarray(v).tobytes() for k_,v in sorted(OB[max(t-A.hgap,0)]['pixels'].items()))).hexdigest()[:10]))\n")
a="        P4_H.update(np.asarray(act,dtype=np.float64).tobytes())\n"; assert s.count(a)==1
s=s.replace(a,a+"        P4_TA.append(hashlib.sha256(np.asarray(act,dtype=np.float64).tobytes()).hexdigest()[:8])\n")
a="P4_SKIP['on']=False; P4_H.update(R.sim.data.qpos.tobytes()+R.sim.data.qvel.tobytes())\n"; assert s.count(a)==1
s=s.replace(a,a+"        P4_TS.append(hashlib.sha256(R.sim.data.qpos.tobytes()+R.sim.data.qvel.tobytes()).hexdigest()[:8])\n")
a="    P4_install(); P4_SKIP['cache']={}\n"; assert s.count(a)==1
s=s.replace(a,a+"    P4_DEC=[]; P4_TA=[]; P4_TS=[]\n")
a="rows[-1]['p4']=dict("; assert s.count(a)==1
s=s.replace(a,"rows[-1]['p4']=dict(tick=dict(dec=P4_DEC,act=P4_TA,state=P4_TS),")
open('rt_eval_p4v2.py','w').write(s); print('ok')
