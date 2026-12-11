# Dec 2 2026 00:50 UTC. P-REACH (g345 panel, 272 eligible frames; expert control g353), QUEUE 00:40. C_plan = both names' first-8-action plans hit their own objects on the identical frame.
# (a) schematic only: directions drawn from the measured summary (expert switches; students cos(plan_A, plan_B) ~0.97, BCall 0.89).
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
Gr='#009E73'; Or='#E69F00'; B='#0072B2'; G='#999'
fig,(s,b)=plt.subplots(1,2,figsize=(10.4,3.7),gridspec_kw={'width_ratios':[1,1.35]})
for xo,title in [(0,'privileged expert'),(3.2,'student heads')]:
    A=np.array([xo+.6,1.6]); Bo=np.array([xo+2.0,1.4]); g=np.array([xo+1.2,0])
    s.add_patch(plt.Circle(A,.17,color=B)); s.add_patch(plt.Circle(Bo,.17,color=Or))
    s.text(*A+[0,.3],'A',ha='center',fontsize=9); s.text(*Bo+[0,.3],'B',ha='center',fontsize=9)
    s.plot(*g,'ks',ms=7)
    if xo==0:
        s.annotate('',A-(A-g)*.15,g,arrowprops=dict(arrowstyle='->',color=B,lw=2)); s.annotate('',Bo-(Bo-g)*.15,g,arrowprops=dict(arrowstyle='->',color=Or,lw=2))
        s.text(xo+1.2,-.45,'"pick A" → A, "pick B" → B',ha='center',fontsize=8)
    else:
        d=(A+Bo)/2-g+[-.35,0]; s.annotate('',g+d*.95,g,arrowprops=dict(arrowstyle='->',color=B,lw=2)); s.annotate('',g+d*.95+[.07,0],g+[.07,0],arrowprops=dict(arrowstyle='->',color=Or,lw=2,ls='--'))
        s.text(xo+1.2,-.45,'same reach for either name\n(cos 0.89-0.99 measured)',ha='center',fontsize=8)
    s.text(xo+1.2,2.25,title,ha='center',fontsize=9,weight='bold')
s.plot([],[],color=B,lw=2,label='plan for "pick A"'); s.plot([],[],color=Or,lw=2,label='plan for "pick B"')
s.legend(fontsize=7.5,frameon=False,loc='lower center',bbox_to_anchor=(.5,-.28),ncol=2)
s.set(xlim=(-.3,5.7),ylim=(-.9,2.5),aspect='equal',title='(a) Schematic: first 8 planned actions'); s.axis('off')
heads=['expert\n(control)','deployed\nhead','fine-tuned\nρ = 1','fine-tuned\nρ = 0']
L0=[1.00,.23,.09,.06]; L1=[.96,0,0,.07]; x=np.arange(4); w=.36
b.bar(x-w/2,np.array(L0)*100,w,color=G,label='original layout'); b.bar(x+w/2,np.array(L1)*100,w,color='#555',label='A↔B swapped')
for i in x:
    for dx,v in [(-w/2,L0[i]),(w/2,L1[i])]: b.text(i+dx,v*100+2,f'{v*100:.0f}',ha='center',fontsize=8)
b.axhline(60,color='#c0392b',ls='--',lw=1); b.text(3.6,62,'pass bar 60',fontsize=7.5,color='#c0392b',ha='right')
b.set(xticks=x,ylim=(0,112),ylabel='% of frames: plan follows the name\n(both names hit their own object)',title='(b) The name changes the plan only for the expert\n(simulation, 272 frames)')
b.set_xticklabels(heads,fontsize=8.5); b.legend(fontsize=8,frameon=False); b.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.savefig('name_plan.png',dpi=150); print('ok')
