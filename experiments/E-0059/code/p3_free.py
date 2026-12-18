# E-0059 p3 part 3: why p1 counts 20-26 free starts per base task and p2 23-30. Recount from the same inputs (marks.json, job lists) step by step.
import json,collections,re
I='experiments/E-0059/results/probes/inputs/'; V=json.load(open(I+'universe.json'))['V']; info={v['task']:v for v in V}; marks=json.load(open(I+'marks.json')); bases=sorted({v['base'] for v in V})
def tasks_of(f): return {int(re.search(r'--task (\d+)',l).group(1)) for l in open(I+f)}
OT=tasks_of('g297c.jobs')|tasks_of('g375.jobs'); TT=tasks_of('g302c.jobs')
A=collections.defaultdict(set); kindinit=collections.defaultdict(lambda:collections.defaultdict(set))   # base -> used inits ; base -> kind -> inits
for k,v in marks.items():
    t,i=map(int,k.split('_'))
    if t in info:
        b=info[t]['base']; A[b].add(i)
        for x in v: kindinit[b][x.split(':')[0]].add(i)
B=collections.defaultdict(set)
for f_ in ('g134.jobs','g139.jobs'):
    for l in open(I+f_):
        t_=int(re.search(r'--task (\d+)',l).group(1)); i0=int(re.search(r'--init0 (\d+)',l).group(1)); n_=int(re.search(r'--eps (\d+)',l).group(1))
        if t_ in info: B[info[t_]['base']].update(range(i0,i0+n_))
C=collections.defaultdict(set)
for t_ in TT|OT: C[info[t_]['base']].update(range(0,5))
print('tasks ids<10 in marks keys:',sorted({int(k.split('_')[0]) for k in marks if int(k.split('_')[0])<10})[:10])
print('| base | marks.json inits | +g134/g139 plain training | +0-4 of collection variants | p2 free | p1 free (table) | inits in p2-free but used by marks of kind |')
p1={'between_the_plate_and_the_ramekin':23,'from_table_center':20,'in_the_top_drawer_of_the_wooden_cabinet':26,'next_to_the_cookie_box':22,'next_to_the_plate':21,'next_to_the_ramekin':21,'on_the_cookie_box':22,'on_the_ramekin':20,'on_the_stove':22,'on_the_wooden_cabinet':20}
res={}
for b in bases:
    u1=A[b]; u2=u1|B[b]; u3=u2|C[b]; res[b]=dict(marks=len(u1),plain=len(B[b]-u1),zero4=len(C[b]-u2),free_p2=50-len(u3),free_marks_only=50-len(u1),p1=p1.get(b),by_kind={k:len(v) for k,v in kindinit[b].items()})
    print('|',b,'|',len(u1),'|',len(B[b]-u1),'|',len(C[b]-u2),'|',50-len(u3),'|',p1.get(b),'|',res[b]['by_kind'],'|')
json.dump(res,open('experiments/E-0059/results/probes/p3/free_recount.json','w'),indent=1)
