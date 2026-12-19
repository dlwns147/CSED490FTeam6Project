import json
P='experiments/E-0059/results/probes/p8/prec/'; L=['# p8 part 2: chance of a clear result (both registered lower bounds > 0)\n','## 14-second score (model in code/p8_part2.py; 1000 simulated panels, 20,000 inner draws per axis, seed 20261201; MC se <= 0.016)','| pairs | scenario | true lead in model (pts) | ours / rival mean (%) | P(win) | P(base lb>0) | P(family lb>0) | P(confirmed loss) | est mean (sd) | half-width base / family (pts) |','|---|---|---|---|---|---|---|---|---|---|']
for M in (1,2,3):
    d=json.load(open(P+f's14_m{M}.json'))
    for r in d['rows']: L.append(f"| {r['pairs']} | {'archived rates' if r['scenario']=='archive' else '+'+r['scenario']} | {r['model_lead']:.1f} | {r['ours_mean']:.1f} / {r['rival_mean']:.1f} | {r['p_win']:.3f} | {r['p_base']:.3f} | {r['p_family']:.3f} | {r['p_loss']:.3f} | {r['est_mean']:.1f} ({r['est_sd']:.1f}) | {r['hw_base']:.1f} / {r['hw_family']:.1f} |")
L+=['','archived family leads (ours - rival, 280 ticks, fraction):',str([round(x,3) for x in d['family_leads_archive']]),'','## 280-action score (p6 model obs176 observed, discordance 0.177; 2000 panels; p6 reported 70 pairs: +7 0.193, +10 0.403)','| pairs | lead +7 P(win) | lead +10 P(win) | win cutoff at +10 (pts) | confirmed-loss cutoff at +10 (pts) |','|---|---|---|---|---|']
for M in (1,2,3):
    d=json.load(open(P+f's280_m{M}.json')); r={x['lead']:x for x in d['rows']}
    L.append(f"| {70*M} | {r[0.07]['p_win']:.3f} (se {r[0.07]['mc_se']:.3f}) | {r[0.10]['p_win']:.3f} (se {r[0.10]['mc_se']:.3f}) | {100*r[0.10]['win_cut_mean']:.1f} | {100*r[0.10]['loss_cut_mean']:.1f} |")
open('experiments/E-0059/results/probes/p8/part2.md','w').write('\n'.join(L)); print('\n'.join(L))
