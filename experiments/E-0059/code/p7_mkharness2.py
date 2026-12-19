# E-0059 p7: rt_eval_p7v2.py (tag p7-v2) = rt_eval_p7.py (p7-v1, used by the part-2 resets: its reset-only path is unchanged) + the loop's final state (after the auto-reset) beside the pre-reset snapshot.
s=open('rt_eval_p7.py').read()
a="rows[-1]['p7']=dict(tag='p7-v1',"; assert s.count(a)==1
s=s.replace(a,"rows[-1]['p7']=dict(tag='p7-v2',post_loop=p7_state(),")
open('rt_eval_p7v2.py','w').write(s); print('ok')
