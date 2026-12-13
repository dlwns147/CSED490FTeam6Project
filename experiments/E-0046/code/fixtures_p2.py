# synthetic scorer fixtures (E-0046 p2 Sanity test)
import json,copy,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from score import score,ScoreInvalid
RO=dict(device='RTX3090',cuda='12.6',torch='2.7.1',py='/x/python',mujoco='3.8.1')
def mk(spec):  # spec: {task:[(joint,product),...]}
    rows=[];c=0
    for t,ps in spec.items():
        for j,p in ps:
            rows+= [dict(arm='joint',cell=c,task=t,ok=bool(j),ran_on=dict(RO)),dict(arm='product',cell=c,task=t,ok=bool(p),ran_on=dict(RO))]; c+=1
    return rows
res={}
def run(name,rows,expect,**kw):
    try: r=score(rows,**kw); ok=(expect=='ok'); res[name]=dict(expected=expect,actual='ok',score=r,pass_=ok)
    except ScoreInvalid as e: res[name]=dict(expected=expect,actual='rejected: '+str(e),pass_=(expect=='rejected'))
T=range(10)
run('zero_discordance',mk({t:[(1,1),(0,0)] for t in T}),'ok')
run('joint_better_all',mk({t:[(1,0),(1,0)] for t in T}),'ok')            # delta=+1, [1,1] -> WIN
run('product_better_all',mk({t:[(0,1),(0,1)] for t in T}),'ok')          # delta=-1 -> KILL
run('both_directions',mk({t:([(1,0)]*3+[(0,1)]*1+[(1,1)]) for t in T}),'ok')   # per task 2 net of 5 -> delta=0.4
run('known_contrast',mk({t:([(1,0)]*4+[(0,1)]*1+[(1,1)]*3+[(0,0)]*2) if t<5 else [(1,1)]*5+[(0,0)]*5 for t in T}),'ok')  # 5 tasks net +3/10 -> delta=0.15
b=mk({t:[(1,0),(0,1)] for t in T}); run('missing_pair',[r for r in b if not (r['cell']==3 and r['arm']=='product')],'rejected')
run('duplicate_row',b+[b[0]],'rejected')
b2=copy.deepcopy(b); b2[1]['ran_on']['device']='A100'; run('runtime_mismatch',b2,'rejected')
b3=copy.deepcopy(b); b3[0]['ok']=2; run('nonbinary',b3,'rejected')
run('manifest_missing_cell',b,'rejected',expected_cells=list(range(21)))
exp={'zero_discordance':('delta',0.0),'joint_better_all':('delta',1.0),'product_better_all':('delta',-1.0),'both_directions':('delta',0.4),'known_contrast':('delta',0.15)}
for k,(f,v) in exp.items(): res[k]['known_delta']=v; res[k]['pass_']&=abs(res[k]['score']['delta']-v)<1e-12
act={'zero_discordance':'EXCLUDE_LARGE','joint_better_all':'WIN','product_better_all':'KILL'}
for k,a in act.items(): res[k]['expected_action']=a; res[k]['pass_']&=res[k]['score']['action']==a
json.dump(res,open(os.path.dirname(os.path.abspath(__file__))+'/../results/probes/p2_fixtures.json','w'),indent=1); print('ALL PASS' if all(v['pass_'] for v in res.values()) else 'FAIL')
