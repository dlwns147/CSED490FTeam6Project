# Dec 2 2026 18:47 UTC. E-0017 (board, QUEUE 16:27): raw 24, retrieved MiniLM 23, canonical 30 of 30; TurboVLA board 29 (g359), pi0.5 sim 29 (g360).
# E-0018 (QUEUE 16:28): held-out exact-command accuracy bge-base .79 [.66,.90], Qwen2.5-7B chooser .72 [.52,.89], MiniLM .63 [.50,.75], gte-Qwen2-7B .38 [.22,.53]; bar .95.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig,(a,b)=plt.subplots(1,2,figsize=(11.4,3.8),gridspec_kw={'width_ratios':[1.25,1]})
lab=['ours,\nreworded','ours, mapped\nto nearest known\n(MiniLM)','ours,\noriginal\nwording','TurboVLA\n216M (Pi)','π0.5 teacher\n(sim)']
v=[24,23,30,29,29]; c=['#009E73','#7fcfb5','#00704f','#CC79A7','#E69F00']
a.bar(range(5),v,color=c,width=.6)
for i,x in enumerate(v): a.text(i,x+.4,str(x),ha='center',fontsize=9)
a.axhline(26,color='#c0392b',ls='--',lw=1); a.text(-.3,26.5,'pass gate 26',fontsize=7.5,color='#c0392b')
a.set(ylim=(0,33),ylabel='successes of 30 (on the Pi unless noted)',xticks=range(5),title='(a) Same 30 reworded tasks on the Pi: given its own\nwording our head solves all 30 → the gap is the words')
a.set_xticklabels(lab,fontsize=7.8); a.spines[['top','right']].set_visible(False)
m=['gte-Qwen2-7B\n(embedding)','MiniLM\n(22M)','Qwen2.5-7B\n(picks 1 of 10)','bge-base\n(110M)']; acc=[.38,.63,.72,.79]; lo=[.22,.50,.52,.66]; hi=[.53,.75,.89,.90]
b.barh(range(4),[x*100 for x in acc],color='#7fcfb5',height=.55,xerr=[[ (x-l)*100 for x,l in zip(acc,lo)],[(h-x)*100 for x,h in zip(acc,hi)]],capsize=3)
for i,x in enumerate(acc): b.text(2,i,f'{x*100:.0f}%',va='center',fontsize=8.5)
b.axvline(95,color='#c0392b',ls='--',lw=1); b.text(94,3.45,'needed 95%',fontsize=7.5,color='#c0392b',ha='right')
b.set(yticks=range(4),xlim=(0,100),xlabel='% of 360 held-out paraphrases mapped exactly right',title='(b) No off-the-shelf model maps paraphrases\nreliably, not even a 7B LLM')
b.set_yticklabels(m,fontsize=8); b.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('language.png',dpi=150); print('ok')
