# Dec 1 2026 15:50 UTC. P-XINST (g331, real Pi, BCall Object head, 10 tasks x 1 episode per cell; first certified lift), QUEUE 13:41 / 14:11.
# A = the task's trained target, B = another object. Swapped layout puts B on A's trained place. dagger2 behaves the same (C = 0.05 both).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
Gr='#009E73'; Or='#E69F00'; G='#bbb'; W='#eee'
cells=[('original layout\n"pick up A"',10,0,0,0,True),('original layout\n"pick up B"',1,5,3,1,False),
       ('A↔B swapped\n"pick up A"',0,8,0,2,False),('A↔B swapped\n"pick up B"',6,0,3,1,True)]
fig,a=plt.subplots(figsize=(8.6,3.6))
lab=['named object','object on A\'s usual spot (not named)','another object','nothing lifted']; col=[Gr,Or,G,W]
for i,(n,*v,same) in enumerate(cells):
    y=len(cells)-1-i; x0=0
    for j,(val,c) in enumerate(zip(v[:4],col)):
        if val: a.barh(y,val,left=x0,color=c,edgecolor='white',height=.62,label=lab[j] if i==[0,1,1,2][j] else None); a.text(x0+val/2,y,str(val),ha='center',va='center',fontsize=9,weight='bold',color='#333')
        x0+=val
    a.text(10.2,y,'named = on A\'s usual spot' if same else 'named ≠ on A\'s usual spot',va='center',fontsize=8.5,color='#555')
a.set(yticks=range(4),xlim=(0,14.5),xlabel='episodes (of 10), first object lifted, on the real Pi',
      title='Does the instruction decide which object is lifted? Mostly no: it goes to A\'s usual spot')
a.set_yticklabels([c[0] for c in cells][::-1],fontsize=9); a.legend(fontsize=8,ncol=2,loc='upper center',bbox_to_anchor=(.42,-.2),frameon=False)
a.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('/NAS/SJ/POSTECH/dl_imp/project/figures/xinst.png',dpi=150); print('ok')
