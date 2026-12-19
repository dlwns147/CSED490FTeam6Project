import glob,json,os,numpy as np
from PIL import Image,ImageDraw
O='/SSD/dl_imp_vla/work/mainmv/vid/'
J=lambda n:json.load(open(O+n+'.json'))['rows'][0]
for f in sorted(glob.glob(O+'*_swap_t*.json')):
    b=os.path.basename(f)[:-5]; o=b.replace('_swap',''); 
    if not os.path.exists(O+o+'.json'): continue
    s,q=J(b),J(o); T=np.array([x[:7] for x in s['tr']]); Q=np.array([x[:7] for x in q['tr']])
    old=Q[0,1:3]; new=T[0,1:3]; e=T[:,4:6]; c=s['first_close']; 
    d_old=np.linalg.norm(e-old,axis=1).min(); d_tgt=np.linalg.norm(e-T[:,1:3],axis=1).min()
    k=next((i for i in range(1,len(T)) if s['tr'][i][7]>0 and s['tr'][i-1][7]<=0),None)
    ci=f"first grasp t{k}: hand to old place {100*np.linalg.norm(e[k]-old):.1f} cm, to target now {100*np.linalg.norm(e[k]-T[k,1:3]):.1f}" if k else 'never closes'
    print(b,s['target'],'| swap ok',s['ok'],'lift',s['t_lift'],'| orig ok',q['ok'],'| target start moved',round(100*np.linalg.norm(new-old),1),'cm | closest hand to old place',round(100*d_old,1),'| to target',round(100*d_tgt,1),'|',ci,'| first_close',c)
    print('    rise',{a:v for a,v in (s.get('rise') or {}).items() if abs(v)>.01}); 
    P0,P1=J(o)['poi'],s['poi']; print('    poi orig/swap',P0,P1)
    rows=[]
    for n in(o,b):
        z=np.load(O+n+'.npz')['fr']; ix=np.linspace(0,min(len(z)-1,110),7).astype(int); rows.append(np.concatenate([z[i] for i in ix],1))
    Image.fromarray(np.concatenate(rows,0)).resize((7*224,448)).save(O+b+'.png')
