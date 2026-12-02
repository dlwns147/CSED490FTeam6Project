# E-0014 pre-fit audit of the named-target bank (Codex round 27): coverage, paired-start identity, named-coordinate distinctness,
# row/col alignment (projected named position vs. the object's pixel mask in the reset dump is not available here -> checked on paired starts:
# A and B episodes at the same reset must give different tg at frame 0 that match the two objects), and within-slot variation across resets.
import glob,sys,os,numpy as np,collections
B=sys.argv[1]; Z={}
for f in sorted(glob.glob(f'{B}/x*_t*.npz')):
    c=os.path.basename(f)[1:3]; t=int(f.split('_t')[1].split('.')[0]); Z[(t,c)]=np.load(f,allow_pickle=True)
print('files',len(Z),'| tg present in all:',all('tg' in z.files for z in Z.values()))
cov=collections.Counter(); pre=collections.Counter()
for (t,c),z in Z.items():
    e=z['ep']; cl=z['act'][:,6]>0
    for x in np.unique(e):
        m=e==x; fc=np.where(cl&m)[0]; n_pre=(fc.min()-np.where(m)[0].min()) if len(fc) else m.sum(); cov[(c)]+=1; pre[c]+=n_pre
print('episodes per cell',dict(cov),'| mean pre-close frames per episode',{c:round(pre[c]/cov[c],1) for c in cov})
same=[];dist=[];slotvar=collections.defaultdict(list)
for t in range(10):
    for lay in '01':
        a,b=Z[(t,lay+'A')],Z[(t,lay+'B')]
        for k,(xa,xb) in enumerate(zip(np.unique(a['ep']),np.unique(b['ep']))):
            ia=np.where(a['ep']==xa)[0][0]; ib=np.where(b['ep']==xb)[0][0]
            same.append(float(np.abs(a['F'][ia].astype(np.float32)-b['F'][ib].astype(np.float32)).max()+np.abs(a['st'][ia]-b['st'][ib]).max()))
            dist.append(float(np.linalg.norm(a['tg'][ia]-b['tg'][ib])))
            slotvar[(t,lay,'A')].append(a['tg'][ia]); slotvar[(t,lay,'B')].append(b['tg'][ib])
print('paired starts',len(same),'identical policy inputs (non-text):',sum(x==0 for x in same),'| named-coordinate separation A vs B at frame 0: median %.3f, min %.3f (image fractions)'%(np.median(dist),min(dist)))
sv=[np.linalg.norm(np.std(np.array(v),0)) for v in slotvar.values()]
print('within-slot spread of the named object across the 10 resets (std, image fractions): median %.4f, min %.4f, max %.4f'%(np.median(sv),min(sv),max(sv)))
print('slot-only predictor baseline error (predict the slot mean) vs A-B separation: median spread / separation = %.3f'%(np.median(sv)/np.median(dist)))
