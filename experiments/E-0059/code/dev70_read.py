# E-0059 S2 call 1 point 4: read dev70_rows.jsonl + dev70_verdict.json; write results/dev70.md and results/dev70_verdict_split.json (the same rows through the amended analyzer). usage (project root, inside the image): dev70_read.py
import sys,json,math,os,collections,hashlib; sys.path.insert(0,'experiments/E-0059/code'); import analyze_e0059_throughput as T, numpy as np
E='experiments/E-0059/results/'; V=json.load(open(E+'dev70_verdict.json')); rows=[json.loads(l) for l in open(E+'dev70_rows.jsonl')]
C=json.load(open(E+'cells_d1.json')); cells=C['dev70']; meta={(c['task'],c['init']):c for c in cells}
sha=hashlib.sha256(open(E+'cells_d1.json','rb').read()).hexdigest()
new=T.verdict(rows,cells,None,None,stage='S2'); json.dump(new,open(E+'dev70_verdict_split.json','w'),indent=1)
old=V.get('result',{}); nr=new.get('result',{})
L=[]; P=L.append
P('# E-0059 dev70 screen (S2) read, call 1\n'); P(f'Rows {len(rows)} (expected 140), cells {len(cells)}. Old analyzer verdict: status `{V.get("status")}`, open_s3 {V.get("open_s3")}; amended analyzer on the same rows: status `{new.get("status")}`.')
same=all(old.get(k)==nr.get(k) for k in ('ratio','ratio_ci','ratio_own_end','success_diff_pp','ours','rival')) if old and nr else None
P(f'Old and amended analyzer give the same ratio, intervals, own-end ratio and success counts: **{same}**.\n')
if nr:
    r=nr; P(f'- Rate ratio (60 s charge) {r["ratio"]:.3f}; base-task CI {r["ratio_ci"]["base_task"]}, family CI {r["ratio_ci"]["family"]}' if isinstance(r['ratio'],float) else f'- ratio {r["ratio"]}')
    P(f'- Own-end charge ratio {r["ratio_own_end"]}; CIs {r["ratio_own_end_ci"]}')
    P(f'- Success: ours {r["ours"]}/70, rival {r["rival"]}/70; only ours {r["only_ours"]}, only rival {r["only_rival"]}, ties {r["ties"]}; equal-family difference {r["success_diff_pp"]:.2f} pp, CIs {r["success_diff_ci"]}')
    P(f'- Hold-terminal successes: {r["hold_terminal"]}; timing {json.dumps(r["timing"])}')
    sp=r['rate_split']; P(f'- **Split of the log rate ratio** (order p, a, k): '+(f'log ratio {sp["log_ratio"]:.4f} = success fraction {sp["success_fraction"]:.4f} + actions per success {sp["actions_per_success"]:.4f} + ticks per action {sp["ticks_per_action"]:.4f}; rival (p,a,k) = ({sp["rival"]["p"]:.3f}, {sp["rival"]["a"]:.1f}, {sp["rival"]["k"]:.3f}), ours = ({sp["ours"]["p"]:.3f}, {sp["ours"]["a"]:.1f}, {sp["ours"]["k"]:.3f})' if sp.get('status')=='ok' else str(sp)))
    P('\n## By family / base task (success counts, rate per robot-minute, discordance)\n'); 
    for by in ('family','base_task'):
        P(f'\n### {by}\n\n| group | n | ours ok | rival ok | rate ours | rate rival | only ours | only rival |\n|---|---|---|---|---|---|---|---|')
        for b in r['breakdown']:
            if b['by']==by: P(f'| {b["group"]} | {b["n"]} | {b["ours"]} | {b["rival"]} | {b["rate_ours"]:.2f} | {b["rate_rival"] if b["rate_rival"] is None else round(b["rate_rival"],2)} | {b["only_ours"]} | {b["only_rival"]} |')
    other=[b for b in r['breakdown'] if b['by'] not in ('family','base_task','family_x_base')]
    if other:
        P('\n### other levels\n\n| by | group | n | ours ok | rival ok | only ours | only rival |\n|---|---|---|---|---|---|---|')
        for b in other: P(f'| {b["by"]} | {b["group"]} | {b["n"]} | {b["ours"]} | {b["rival"]} | {b["only_ours"]} | {b["only_rival"]} |')
    P('\n## Curve: equal-family cumulative success by time (all cells in the denominator)\n\n| s | ours | rival |\n|---|---|---|')
    t0=r['curve_ticks'][0]
    for s in (5,10,15,20,30,40,50,60): i=int(s/0.05)-t0; P(f'| {s} | {r["curve"]["ours"][i]:.3f} | {r["curve"]["rival"][i]:.3f} |')
# episode files
ep={}
for x in rows:
    try: ep[(tuple(x['cell']),x['arm'])]=json.load(open(x['file']))['rows'][0]
    except Exception as e: pass
def kind(x,e):
    if x['ok']: return 'success'
    t=e.get('target'); rise=e.get('rise',{}); rt=rise.get(t,0); oth=max([v for k,v in rise.items() if k!=t and k!=e.get('p7',{}) ] or [0]); 
    ot=[k for k,v in rise.items() if k!=t and v>=0.02]
    if rt<0.02 and ot: return 'wrong_object_moved'
    if rt<0.02: return 'target_never_lifted'
    return 'lifted_not_delivered'
P('\n## Failures by kind (heuristic from the episode files: `rise` of objects (m) by the end, `target`; not a registered classification)\n\n| arm | family | n fail | '+' | '.join(['target_never_lifted','wrong_object_moved','lifted_not_delivered'])+' |\n|---|---|---|---|---|---|')
cnt=collections.defaultdict(collections.Counter)
for x in rows:
    e=ep.get((tuple(x['cell']),x['arm']))
    if e is None or x['ok']: continue
    cnt[(x['arm'],meta[tuple(x['cell'])]['family'])][kind(x,e)]+=1
for (arm,fam),c in sorted(cnt.items()): P(f'| {arm} | {fam} | {sum(c.values())} | {c["target_never_lifted"]} | {c["wrong_object_moved"]} | {c["lifted_not_delivered"]} |')
P('\nAll failures are cap failures (280 executed actions) by the analyzer rules; an aborted or early-ended row would have made the verdict invalid.')
P('\n## Holds, delays, timing per arm\n\n| arm | n | mean decisions | mean hold ticks | delay values (ticks) | mean episode wall s | hold-terminal |\n|---|---|---|---|---|---|---|')
for arm in ('ours','rival'):
    xs=[x for x in rows if x['arm']==arm]; dd=collections.Counter(d for x in xs for d in (x.get('dd') or []))
    P(f'| {arm} | {len(xs)} | {np.mean([len(x.get("dd") or []) for x in xs]):.1f} | {np.mean([x.get("holds") or 0 for x in xs]):.1f} | {dict(sorted(dd.items()))} | {np.mean([x.get("episode_wall_s") or 0 for x in xs]):.0f} | {sum(bool(x.get("hold_terminal")) for x in xs)} |')
# discordant episodes
by={(tuple(x['cell']),x['arm']):x for x in rows}
disc=[]
for c in cells:
    k=(c['task'],c['init']); a=by.get((k,'ours')); b=by.get((k,'rival'))
    if a and b and a['ok']!=b['ok']: disc.append((k,a,b))
P(f'\n## Discordant episodes ({len(disc)}): two shown (first of each direction when present)\n')
shown=0
for want in (True,False):
    for k,a,b in disc:
        if a['ok']==want:
            c=meta[k]
            P(f'### cell {k} {c["family"]} / {c["base"]}: {"ours succeeded, rival failed" if want else "rival succeeded, ours failed"}')
            for arm,x in (('ours',a),('rival',b)):
                e=ep.get((k,arm),{}); rise={q:round(v,3) for q,v in (e.get('rise') or {}).items() if v>=0.01}
                P(f'- {arm}: ok {x["ok"]}, t_ok {x["t_ok"]}, ticks {x["t_end"]}, actions {x["acts"]}, decisions {len(x.get("dd") or [])}, delay values {sorted(set(x.get("dd") or []))}, holds {x.get("holds")}, target `{e.get("target")}`, t_lift {e.get("t_lift")}, min distance {e.get("dmin")}, objects risen >=1 cm {rise}')
            P(''); shown+=1; break
open(E+'dev70.md','w').write('\n'.join(L)+'\n'); print('written',len(L),'lines; discordant',len(disc))
