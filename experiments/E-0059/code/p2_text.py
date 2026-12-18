# E-0059 p2 part 3: which instruction strings the two policies' text tables hold, for the proposed cells. ours: names list of the head in use's handover (g339_names.json, 250 strings; the table T is indexed by names.index(instruction)), plus bcall_text_para.json keys (text-only keys of the training pool);
# adapted TurboVLA: text features exist only for the 20 strings of its Pi export (q_pi9_bc/text_index.json); every other string was encoded live by the (lost) fine-tuned BERT.
import json,collections
P='experiments/E-0059/results/probes/'; L=json.load(open(P+'inputs/langs.json')); names=set(json.load(open(P+'inputs/g339_names.json'))); bt=json.load(open(P+'inputs/bcall_text_para.json'))
C=json.load(open('experiments/E-0059/results/cells_d1.json')); tvidx=json.load(open('/dev/stdin')) if False else None
import subprocess
tv=set(json.loads(subprocess.check_output(['ssh','gs02-gs09','docker exec dlimp cat /SSD/dl_imp_vla/q_pi9_bc/text_index.json'])))
bt_keys=set(); 
for g,d in bt.items(): bt_keys|=set(d.keys())
u={v['task']:v for v in json.load(open(P+'inputs/universe.json'))['V']}
lines=['# p2 part 3: text-table coverage of the proposed cells\n']
for nm in ('panel210','half140','dev70'):
    cells=C[nm]; s=[L[str(c['task'])] for c in cells]; fam=collections.defaultdict(lambda:[0,0,0,0])
    for c,x in zip(cells,s):
        f=fam[c['family']]; f[0]+=1; f[1]+=x in names; f[2]+=x in tv; f[3]+=(str(c['task']) in bt_keys)
    lines.append(f'## {nm}: cells {len(cells)}, distinct strings {len(set(s))}; in ours g339_names {sum(x in names for x in s)}; in the 20 stored TurboVLA-BC feature strings {sum(x in tv for x in s)}; task id is a key of bcall_text_para.json (text-only or training keys of the head in use) {sum(str(c["task"]) in bt_keys for c in cells)}')
    lines.append('  by family (cells, string in g339_names, string in the 20 TV strings, task id in bcall_text_para): '+str({k:v for k,v in fam.items()}))
    miss=[(c['family'],L[str(c['task'])]) for c in cells if L[str(c['task'])] not in names]; lines.append('  strings not in ours table: '+str(len(miss))+'; examples: '+'; '.join(f'{a}: {b}' for a,b in miss[:3]))
lines.append(f'\nstored TurboVLA-BC text strings: {len(tv)}; ours names: {len(names)}')
open(P+'p2_text.md','w').write('\n'.join(lines)); print('\n'.join(lines))
