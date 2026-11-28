# Same architectures as the NPU HEFs, on the CPU through ONNX Runtime. Random weights: timing only.
import sys, json, time, os, torch, torchvision as tv, onnxruntime as ort
from torchvision.models.vision_transformer import VisionTransformer as V
name, out = sys.argv[1], sys.argv[2]
torch.manual_seed(0)
mk = {'mobilenet_v2': lambda: tv.models.mobilenet_v2(weights=None),
      'resnet50': lambda: tv.models.resnet50(weights=None),
      'vit_tiny': lambda: V(224,16,12,3,192,768,num_classes=1000),
      'vit_small': lambda: V(224,16,12,6,384,1536,num_classes=1000),
      'vit_base': lambda: V(224,16,12,12,768,3072,num_classes=1000)}[name]
m = mk().eval(); macs = [0]
def lin(mod,i,o): macs[0]+= i[0].numel()/i[0].shape[-1]*mod.in_features*mod.out_features if hasattr(mod,'in_features') else 0
def conv(mod,i,o): macs[0]+= o.numel()*mod.kernel_size[0]*mod.kernel_size[1]*mod.in_channels/mod.groups
def mha(mod,i,o):
    N,d=i[0].shape[1],i[0].shape[2]; macs[0]+= 4*N*d*d + N*N*d   # QKV + out projections + attention matmul
for x in m.modules():
    if isinstance(x,torch.nn.Conv2d): x.register_forward_hook(conv)
    elif isinstance(x,torch.nn.MultiheadAttention): x.register_forward_hook(mha)
    elif isinstance(x,torch.nn.Linear) and not isinstance(x,torch.nn.modules.linear.NonDynamicallyQuantizableLinear): x.register_forward_hook(lin)
d = torch.randn(1,3,224,224)
with torch.inference_mode(): m(d)
macs_once = float(macs[0])  # ONNX export below runs forward again and would double the count
params = sum(p.numel() for p in m.parameters())
p = f'/tmp/{name}.onnx'; torch.onnx.export(m,d,p,opset_version=17,do_constant_folding=True)
so = ort.SessionOptions(); so.intra_op_num_threads=4
s = ort.InferenceSession(p,so,providers=['CPUExecutionProvider']); n = s.get_inputs()[0].name; x = d.numpy()
for _ in range(3): s.run(None,{n:x})
ts=[]; t0=time.time(); start=t0
while time.time()-t0<30 and len(ts)<500:
    t=time.time(); s.run(None,{n:x}); ts.append(time.time()-t)
ts.sort(); os.remove(p)
json.dump({'name':name,'params':int(params),'macs':macs_once,'infer_start':start,'infer_end':time.time(),'runs':len(ts),'p50_ms':ts[len(ts)//2]*1e3,'fps':1/ts[len(ts)//2],'ort':ort.__version__},open(out,'w')); print(name,int(params),macs_once,1/ts[len(ts)//2])
