# E-0038 (a): on the Pi, run the float encoder (x4dn3_raw.onnx) on 16 held-out build frames and compare with the build's float reference (x4dn3_test_ref.npy), and time it
import numpy as np,time,sys,os
os.environ.setdefault('E38_ENC','float'); exec(open(os.path.expanduser('~/llm_cost/e38/floatenc_def.py')).read())
z=np.load(os.path.expanduser('~/llm_cost/e38/ft16.npz')); fe=FloatEnc(); t=[];cs=[];mx=[]
for i in range(16):
    t0=time.perf_counter(); y=fe.embed(z['x'][i]); t.append(time.perf_counter()-t0); r=z['r'][i].reshape(49*64)  # ref saved as (N,7,7,64)
    cs.append(float((y*r).sum()/(np.linalg.norm(y)*np.linalg.norm(r)))); mx.append(float(np.abs(y-r).max()))
print('float enc ms/frame median',1e3*np.median(t[1:]),'max',1e3*max(t[1:]),'cos vs build ref min/median',min(cs),np.median(cs),'max abs diff',max(mx))
