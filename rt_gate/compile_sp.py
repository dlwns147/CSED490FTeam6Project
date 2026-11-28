# ONNX -> quantized HAR -> HEF for the Hailo-8L, then checks the quantized features against the float reference on held-out frames.
import numpy as np,os,sys,time,json
import onnx
from onnxsim import simplify
from hailo_sdk_client import ClientRunner,InferenceContext
O='/SSD/dl_imp_vla/dfc'; os.chdir(O); lvl=int(sys.argv[1]) if len(sys.argv)>1 else 2; st={}
g,ok=simplify(onnx.load('rn50sp_raw.onnx')); assert ok; onnx.save(g,'rn50sp.onnx')
r=ClientRunner(hw_arch='hailo8l'); t=time.time(); r.translate_onnx_model('rn50sp.onnx','rn50sp',net_input_shapes={'input':[1,3,224,224]}); st['parse_s']=time.time()-t; r.save_har('rn50sp.har')
m=[0.48145466*255,0.4578275*255,0.40821073*255]; s=[0.26862954*255,0.26130258*255,0.27577711*255]
r.load_model_script(f"normalization1 = normalization({m}, {s})\nmodel_optimization_flavor(optimization_level={lvl}, compression_level=0)\n")
c=np.load('calib.npy').astype(np.float32); t=time.time(); r.optimize(c); st['optimize_s']=time.time()-t; r.save_har('rn50sp_q.har'); print('optimized',st,flush=True)
x=np.load('test.npy').astype(np.float32); ref=np.load('test_ref.npy')
def em(k):
    with r.infer_context(k) as cx: return np.array(r.infer(cx,x,batch_size=32)).reshape(ref.shape)
for k,n in [(InferenceContext.SDK_NATIVE,'native'),(InferenceContext.SDK_QUANTIZED,'quant')]:
    y=em(k); st[n+'_err_var']=float(((y-ref)**2).mean()/ref.var()); st[n+'_cos']=float(np.mean((y*ref).sum(-1)/(np.linalg.norm(y,axis=-1)*np.linalg.norm(ref,axis=-1)+1e-9))); print(n,st,flush=True); np.save(f'test_{n}.npy',y)
t=time.time(); h=r.compile(); st['compile_s']=time.time()-t; open('rn50sp.hef','wb').write(h); st['hef_mb']=len(h)/1e6; json.dump(st,open('stats.json','w'),indent=1); print('DONE',st,flush=True)
