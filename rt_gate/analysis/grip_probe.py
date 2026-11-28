# Q10: can a linear probe on the policy's own encoder features (both cameras, at the lift step) see a slide-out grip? Rule in QUEUE.md Q10.
#   python grip_probe.py '/SSD/dl_imp_vla/rt/g62/*.json'
import json,glob,sys,re,numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0]); from grasp_failures import classify
from sklearn.decomposition import PCA; from sklearn.linear_model import LogisticRegression; from sklearn.model_selection import GridSearchCV,StratifiedKFold; from sklearn.metrics import roc_auc_score
X,Y,S=[],[],[]
for f in sorted(glob.glob(sys.argv[1])):
    sd=int(re.search(r'tr_s(\d)',f).group(1)); Z=np.load(f.replace('.json','.npz')); rows=json.load(open(f))['rows']
    for r in rows:
        F=Z['F'][Z['ep']==r['ep']]; assert len(F)==len(r['tr']),(f,r['ep'],len(F),len(r['tr']))
        if r['t_lift'] is not None and r['t_lift']<30: continue
        k=classify(r)[0]
        if k not in ('success','drop'): continue
        T=np.array(r['tr'],dtype=float); o=T[:,1:4]; g=T[:,7]; z0=o[0,2]; L=np.where(o[:,2]-z0>=0.03)[0]
        if not len(L): continue
        tl=int(L[0])
        if k=='drop':
            tp=tl+int(np.argmax(o[tl:,2])); fall=np.where(o[tp:,2]<o[tp,2]-0.01)[0]; tf=tp+int(fall[0]) if len(fall) else len(o)-1
            if (g[tl:tf+1]<=0).any(): continue
        X.append(F[tl].astype(np.float32).ravel()); Y.append(int(k=='drop')); S.append(sd)
X,Y,S=np.array(X),np.array(Y),np.array(S); print('episodes',len(Y),'slide-outs',Y.sum())
A=[]
for te in (0,1,2):
    tr=S!=te; p=PCA(32,random_state=0).fit(X[tr]); m=GridSearchCV(LogisticRegression(max_iter=5000,class_weight='balanced'),{'C':[0.01,0.1,1]},scoring='roc_auc',cv=StratifiedKFold(5,shuffle=True,random_state=0)).fit(p.transform(X[tr]),Y[tr])
    a=roc_auc_score(Y[~tr],m.predict_proba(p.transform(X[~tr]))[:,1]); A.append(a); print(f'test seed {te}: C {m.best_params_["C"]}, held-out AUC {a:.3f} ({Y[~tr].sum()} slide-outs)')
print(f'mean held-out AUC {np.mean(A):.3f}  -> {"GO" if np.mean(A)>=0.75 else "NO-GO"} (rule: >= 0.75)')
