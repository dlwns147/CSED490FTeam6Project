import json,sys
src=sys.argv[1]; d=json.load(open(src)); L=[]
L.append(f"source {src}; hard base tasks used for 'base2': {d['base_hard']}; kappa {d['calib']['kappa']}, sigma_base {d['calib']['sigma_b']}, family means {d['calib']['m_f']}\n")
L.append('| discordance | pattern | true gain (pts) | runs/cell | P(base lo>0) | P(family lo>0) | P(both) | half-width base / family (pts) | SD of estimate (pts) | cell disc. (single runs) |\n|---|---|---|---|---|---|---|---|---|---|')
for r in d['results']:
    if r['scenario']!='one': continue
    a=r['95']; L.append(f"| {r['mult']} | {r['pattern']} | {r['true_gain_mean']*100:.1f} | {r['repeats']} | {a['p_lo_base']:.3f} | {a['p_lo_family']:.3f} | {a['p_both']:.3f} | {a['hw_base']*100:.1f} / {a['hw_family']*100:.1f} | {a['est_sd']*100:.1f} | {r['disc_cell']:.3f} |")
L.append('\n## two candidates vs the head in use (each tested at 95% = uncorrected; Bonferroni = 97.5% two-sided each); P(at least one candidate has both lower bounds > 0) and P(selected = higher point estimate passes)\n')
L.append('| discordance | pattern | gain | repeats | scenario | any, uncorrected | any, Bonferroni | selected passes, Bonferroni |\n|---|---|---|---|---|---|---|---|')
for r in d['results']:
    L.append(f"| {r['mult']} | {r['pattern']} | {r['true_gain_mean']*100:.1f} | {r['repeats']} | {r['scenario']} | {r['95']['p_any_of_two_both']:.3f} | {r['bonf']['p_any_of_two_both']:.3f} | {r['bonf']['p_sel_both']:.3f} |")
open(src.replace('.json','_table.md'),'w').write('\n'.join(L)+'\n'); print('\n'.join(L))
