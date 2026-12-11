# Dec 3 2026 00:47 UTC. E-0019 final (QUEUE 21:49): board deployed head 23/30, control 21, paraphrase-trained 29; sim 83/92/111 of 120.
# Board 30 locked Language cells (g378, verified): paraphrase-trained 29/30, control 21/30; BCall rerun interim 21/28 (pt-only 6, bc-only 0). TurboVLA 29 (g359), pi0.5 sim 29.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.8),gridspec_kw={'width_ratios':[1,1.3]})
G='#999'; C='#7fcfb5'; T='#00704f'
v=[83,92,111]; a.bar(range(3),[x/1.2 for x in v],color=[G,C,T],width=.6)
for i,x in enumerate(v): a.text(i,x/1.2+1.5,f'{x} / 120',ha='center',fontsize=8.5)
a.set(ylim=(0,105),ylabel='% success',xticks=range(3),title='(a) Simulation, 120 held-out rewordings:\n+19 from the wording itself, +9 from more data')
a.set_xticklabels(['deployed head','same data,\noriginal wording\n(control)','trained on\nrewordings'],fontsize=8); a.spines[['top','right']].set_visible(False)
lab=['deployed\nhead','control','trained on\nrewordings','TurboVLA\n216M','π0.5\n(sim)']; v=[23,21,29,29,29]; txt=['23','21','29','29','29']
b.bar(range(5),v,color=[G,C,T,'#CC79A7','#E69F00'],width=.6)
for i,x in enumerate(v): b.text(i,x+.4,txt[i],ha='center',fontsize=9)
b.axhline(28,color='#c0392b',ls='--',lw=1); b.text(-.35,28.4,'pass gate 28',fontsize=7.5,color='#c0392b')
b.set(ylim=(0,33),ylabel='successes of 30',xticks=range(5),title='(b) On the Pi, the 30 locked reworded tasks:\n29 / 30 = TurboVLA = teacher; QUALIFIED (6 wins, 0 losses)')
b.set_xticklabels(lab,fontsize=8); b.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('paraphrase.png',dpi=150); print('ok')
