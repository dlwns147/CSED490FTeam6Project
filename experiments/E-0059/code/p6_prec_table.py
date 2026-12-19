# E-0059 p6: tables for parts 2-3 from results/probes/p6/prec/m*_*.json -> results/probes/p6/prec_tables.md
import json,glob
P='experiments/E-0059/results/probes/p6/'; SC=['obs176','p1noise','wide25']; DISC={'obs176':0.177,'p1noise':0.207,'wide25':0.25}; PAT=['observed','diffuse']; L=[]; ans=[]
for M,n in ((1,70),(2,140),(3,210)):
    L.append(f'\n## {n} pairs ({"PART 2: registered size" if M==1 else "PART 3: information, not the gate"}); outer 2000 simulated panels, inner 20,000 draws per axis, seed 20261201\n')
    L.append('| discordance (at +10) | spread over families | first lead with P(win) >= 0.80 (pp) | P(win) there (MC se) | next two leads P(win) | true lead in model | 1-run disagreement there | win cutoff (estimate must exceed) | confirmed-loss cutoff (estimate at or below minus) | gap | 80% lead < gap? | lead <= disagreement? | P(win) at +7 | at +10 |\n|'+'---|'*14)
    for sc in SC:
        for pat in PAT:
            d=json.load(open(f'{P}prec/m{M}_{sc}_{pat}.json')); rows={round(r['lead'],3):r for r in d['rows']}; h=d['first_80']
            r7,r10=rows[0.07],rows[0.1]
            if h is None:
                last=d['rows'][-1]; L.append(f"| {DISC[sc]} | {pat} | NOT REACHED (last lead tried {100*last['lead']:.1f}; {'clipped by family failure mass: true lead '+format(100*last['true_lead'],'.1f') if last.get('clipped') else 'cap'}) | {last['p_win']:.3f} | | {100*last['true_lead']:.1f} | {last['disc_1run']:.3f} | {100*last['win_cut_mean']:.1f} | {100*last['loss_cut_mean']:.1f} | {100*last['gap']:.1f} | n/a | | {r7['p_win']:.2f} | {r10['p_win']:.2f} |"); continue
            r=rows[round(h,3)]; nx=[rows.get(round(h+0.005*i,3)) for i in (1,2)]
            NX=', '.join('%.2f'%x['p_win'] for x in nx if x)
            gate=h<r['gap']; ok=h<=r['disc_1run']
            L.append(f"| {DISC[sc]} | {pat} | +{100*h:.1f} | {r['p_win']:.3f} ({r['mc_se']:.3f}) | {NX} | {100*r['true_lead']:.1f} | {r['disc_1run']:.3f} | {100*r['win_cut_mean']:.1f} | {100*r['loss_cut_mean']:.1f} | {100*r['gap']:.1f} | {'yes' if gate else 'NO'} | {'yes' if ok else 'NO'} | {r7['p_win']:.2f} | {r10['p_win']:.2f} |")
            ans.append((n,sc,pat,h,r['gap'],gate))
L.append('\n(win cutoff / loss cutoff: mean over the simulated panels of the larger of the two axes\' distance from the estimate to its lower (win) or upper (loss) bound; gap = their sum. SD of the cutoffs across panels is in the json rows.)')
open(P+'prec_tables.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print(ans)
