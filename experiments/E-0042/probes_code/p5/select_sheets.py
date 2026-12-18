# p5 step 4: the 8 moved-view pairs (first 4 by cell id and init where only plain succeeds, first 2 where only the incumbent does, first 2 where both fail), the steps of their contact sheets, and one extra soup episode (incumbent, nominal view).
# usage: python select_sheets.py p4_cl_p4_units.json OUT.json
import sys, json
U = json.load(open(sys.argv[1])); d = {}
for u in U:
    if u['arm'] == 'PP': d.setdefault((u['cell'], u['init']), {})[u['head']] = u
P, I, B = [], [], []
for k in sorted(d):
    a, b = d[k]['incumbent']['ok'], d[k]['plain']['ok']; (P if b and not a else I if a and not b else B if not a and not b else []).append(k) if not (a and b) else None
sel = [('only plain', k) for k in P[:4]] + [('only incumbent', k) for k in I[:2]] + [('both fail', k) for k in B[:2]]; OUT = dict(pairs=[], steps={}, heads={'incumbent': 't2_l10_dagger3bcall.pt', 'plain': 't2_l10_p4_plain.pt'})
OFF = [-100, -60, -32, -16, -8, 0, 8, 16, 32, 64, 110, 180]
for why, k in sel:
    i, p = d[k]['incumbent'], d[k]['plain']; tc = next((x for x in (p['first_close_t'], i['first_close_t']) if x is not None), 120); tend = min(i['t'], p['t']) - 1; st = sorted({min(max(tc + o, 0), tend) for o in OFF})
    OUT['pairs'].append(dict(why=why, cell=k[0], init=k[1], task=p['task'], view=p['view'], tc=tc, steps=st, inc=dict(ok=i['ok'], t=i['t'], n_close=i['n_close'], n_miss=i['n_miss'], first_close_t=i['first_close_t'], holds=i['first_close_holds']), plain=dict(ok=p['ok'], t=p['t'], n_close=p['n_close'], n_miss=p['n_miss'], first_close_t=p['first_close_t'], holds=p['first_close_holds'])))
    for h in ('incumbent', 'plain'): OUT['steps'][f'{k[0]}:{k[1]}:PP'] = st
soup = next(u for u in U if u['head'] == 'incumbent' and u['arm'] == 'CC' and u['task'] in (0, 7) and u['ok'] and not u['first_close_holds']); OUT['soup'] = dict(cell=soup['cell'], init=soup['init'], task=soup['task'], t=soup['t'], n_close=soup['n_close'], first_close_t=soup['first_close_t'], holds=soup['first_close_holds'])
OUT['steps'][f"{soup['cell']}:{soup['init']}:CC"] = list(range(0, soup['t'], 10)); json.dump(OUT, open(sys.argv[2], 'w'), indent=1)
for p in OUT['pairs']: print(p['why'], p['cell'], p['init'], 'task', p['task'], p['view'], 'tc', p['tc'], p['steps'], 'inc', p['inc'], 'plain', p['plain'])
print('soup', OUT['soup'])
