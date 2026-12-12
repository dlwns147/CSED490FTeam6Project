import json,math
O='results/raw/p2probe/out'; cells=['Objec_t1947','Robot_t432','Senso_t1463']
e38={}
for l in open('../E-0038/results/outputs_p2.jsonl'):
    d=json.loads(l); e38[(d['cell'],d['arm'],d['pair'])]=(d['value'],d['steps'])
R={}; out=[]
for a in('hef','float'):
  for p in(1,2):
    for c in cells:
      d=f'{O}/p2p_{a}_p{p}/{c}'; r=json.load(open(d+'.json'))['rows'][0]; t0,t1,rc=open(d+'.log.t').read().split()
      decl=r['decl']; app=[x[1] for x in decl]; req=[x[0] for x in decl]; nxt=[x[3] for x in decl]
      ch=[b-a_ for a_,b in zip(app,app[1:])]+[r['t']-app[-1]]
      tr=r['tr']; last=tr[-1]; tgt=r['target']; po=r['poi']; pl=po.get('plate_1')
      ob=po[tgt]; off=[round(ob[i]-pl[i],4) for i in range(3)] if pl else None
      xy=round(math.hypot(off[0],off[1]),4) if off else None
      row=dict(arm=a,pair=p,cell=c,ok=r['ok'],t=r['t'],cap=r['cap'],t_ok=r['t_ok'],t_lift=r['t_lift'],ndec=len(decl),holds=r['holds'],acts=r['acts'],req=req,app=app,nxt=nxt,chunk_lens=ch,
        request_is_8k=all(q==8*i for i,q in enumerate(req)),app_is_req_plus2=all(x==q+2 for x,q in zip(app,req)),origin_eq_req=all(x[2]==x[0] for x in decl),
        wall_s=round(float(t1)-float(t0),1),target=tgt,obj_minus_plate=off,obj_plate_xy=xy,grip_cmd_last=last[7],held_last=last[9],fingers_last=last[10:12],first_close=r['first_close']['t'],
        hand_obj_dist_last=round(math.dist(last[4:7],last[1:4]),4),e38=e38.get((c,a,p)))
      R[(a,p,c)]=row; out.append(row)
json.dump(out,open('results/probes/p2_rows.json','w'))
L=['## per execution','| cell | pair | arm | ok | t | cap | t_ok | decisions | holds | chunk lens (set; last) | req=8k, app=req+2 | wall s | E-0038 (ok,steps) | repro |','|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for r in out:
    e=r['e38']; rep= e is not None and e[0]==int(r['ok']) and e[1]==r['t']
    L.append(f"| {r['cell']} | {r['pair']} | {r['arm']} | {int(r['ok'])} | {r['t']} | {int(r['cap'])} | {r['t_ok']} | {r['ndec']} | {r['holds']} | {sorted(set(r['chunk_lens'][:-1]))}; {r['chunk_lens'][-1]} | {r['request_is_8k'] and r['app_is_req_plus2']} | {r['wall_s']} | {e} | {rep} |")
L+=['','## schedule identity across arms (same cell, pair)','| cell | pair | n common decisions | applied ticks identical on common prefix | request ticks identical | steps hef / float | ndec hef / float |','|---|---|---|---|---|---|---|']
for c in cells:
  for p in(1,2):
    h,f=R[('hef',p,c)],R[('float',p,c)]; n=min(h['ndec'],f['ndec'])
    L.append(f"| {c} | {p} | {n} | {h['app'][:n]==f['app'][:n]} | {h['req'][:n]==f['req'][:n]} | {h['t']} / {f['t']} | {h['ndec']} / {f['ndec']} |")
L+=['','## end state (obj = target bowl, plate_1; offsets obj-plate in m; fingers = finger joint positions; hand-obj dist m)','| cell | pair | arm | ok | cap | obj-plate dx,dy,dz | xy dist | grip cmd (last) | held | fingers | hand-obj | first close tick |','|---|---|---|---|---|---|---|---|---|---|---|---|']
for r in out: L.append(f"| {r['cell']} | {r['pair']} | {r['arm']} | {int(r['ok'])} | {int(r['cap'])} | {r['obj_minus_plate']} | {r['obj_plate_xy']} | {r['grip_cmd_last']} | {r['held_last']} | {r['fingers_last']} | {r['hand_obj_dist_last']} | {r['first_close']} |")
open('results/probes/p2_tables.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
