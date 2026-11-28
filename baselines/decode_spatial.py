# C23 prep: decode the LIBERO-Spatial demonstrations (both cameras, 256x256 uint8, as stored by LeRobot = the orientation TurboVLA
# was trained on) into one memmap for fine-tuning TurboVLA. Spatial only (~20 GB instead of ~107 GB for all 40 tasks).
#   python decode_spatial.py   ->  /SSD/dl_imp_vla/turbo_ft/spatial_{img,meta}.npy
import av,numpy as np,pandas as pd,glob,json,os,sys
from concurrent.futures import ProcessPoolExecutor
D='/SSD/dl_imp_vla/data/lerobot_libero'; O='/SSD/dl_imp_vla/turbo_ft'; os.makedirs(O,exist_ok=True)
E=pd.read_parquet(glob.glob(D+'/meta/episodes/chunk-000/*.parquet')[0])
T=pd.read_parquet(D+'/meta/tasks.parquet').sort_values('task_index'); names=list(T.index)
df=pd.concat([pd.read_parquet(f,columns=['episode_index','index','task_index','frame_index','observation.state','action']) for f in sorted(glob.glob(D+'/data/chunk-*/file-*.parquet'))]).sort_values('index').reset_index(drop=True)
SP=[i for i,n in enumerate(names) if n.startswith('pick up the black bowl') and 'place it on the plate' in n]; assert len(SP)==10,SP
eps=sorted(df[df.task_index.isin(SP)].episode_index.unique()); E=E.set_index('episode_index').loc[eps]
N=int(sum(E.dataset_to_index-E.dataset_from_index)); print('spatial episodes',len(eps),'frames',N,flush=True)
off=np.concatenate([[0],np.cumsum((E.dataset_to_index-E.dataset_from_index).values)]).astype(int)
img=np.lib.format.open_memmap(f'{O}/spatial_img.npy',mode='w+',dtype=np.uint8,shape=(N,2,256,256,3)); del img
def job(args):
    k,cam,ci,fi,t0,n,o=args
    c=av.open(f'{D}/videos/{cam}/chunk-{ci:03d}/file-{fi:03d}.mp4'); s=c.streams.video[0]
    c.seek(int(max(t0-0.5,0)/s.time_base),stream=s,backward=True); out=[]
    for fr in c.decode(s):
        ts=float(fr.pts*s.time_base)
        if ts<t0-1e-3: continue
        out.append(fr.to_ndarray(format='rgb24'))
        if len(out)==n: break
    c.close(); assert len(out)==n,(k,cam,len(out),n)
    m=np.load(f'{O}/spatial_img.npy',mmap_mode='r+'); m[o:o+n,0 if cam.endswith('image') else 1]=np.stack(out); m.flush(); return k
J=[]
for j,(e,r) in enumerate(E.iterrows()):
    n=int(r.dataset_to_index-r.dataset_from_index)
    for cam in ['observation.images.image','observation.images.image2']:
        J.append((e,cam,int(r[f'videos/{cam}/chunk_index']),int(r[f'videos/{cam}/file_index']),float(r[f'videos/{cam}/from_timestamp']),n,int(off[j])))
with ProcessPoolExecutor(16) as ex:
    for i,_ in enumerate(ex.map(job,J,chunksize=4)):
        if i%100==0: print('decoded',i,'/',len(J),flush=True)
rows=pd.concat([df[df.episode_index==e] for e in eps])
np.save(f'{O}/spatial_meta.npy',dict(episode=rows.episode_index.values,frame=rows.frame_index.values,task=[names[t] for t in rows.task_index.values],
        state=np.stack(rows['observation.state'].values).astype(np.float32),action=np.stack(rows['action'].values).astype(np.float32),offsets=off,episodes=np.array(eps)),allow_pickle=True)
print('done',N,flush=True)
