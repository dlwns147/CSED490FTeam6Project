# P-Q (QUEUE 2026-11-26): fake int8 quantization of the flow head, to screen whether moving the head onto the Hailo-8L (int8 only) would hurt
# closed-loop control. Every nn.Linear gets per-output-channel symmetric int8 weights and per-tensor symmetric int8 inputs, with the input
# scale fixed by calibration (max |input| over calibration states, as a post-training NPU compiler does). LayerNorm / GELU stay float.
import numpy as np,torch,torch.nn as nn
def lin_names(p): return [n for n,m in p.named_modules() if isinstance(m,nn.Linear)]
def quant_w(m):
    w=m.weight.data; s=w.abs().amax(1,keepdim=True).clamp(min=1e-8)/127.0; m.weight.data=(w/s).round().clamp(-127,127)*s
def apply_fq(p,scales):
    # scales: {linear name: max |input|}; quantise weights in place and register an input fake-quant hook per Linear
    for n,m in p.named_modules():
        if isinstance(m,nn.Linear):
            quant_w(m); s=float(scales[n])/127.0
            m.register_forward_pre_hook(lambda mod,inp,s=s:((inp[0]/s).round().clamp(-127,127)*s,))
    return p
def calibrate(p,run):
    # run(): executes the head on calibration inputs; returns {linear name: max |input| seen}
    mx={}; hs=[]
    for n,m in p.named_modules():
        if isinstance(m,nn.Linear): hs.append(m.register_forward_pre_hook(lambda mod,inp,n=n: mx.__setitem__(n,max(mx.get(n,0.0),float(inp[0].abs().max())))))
    with torch.no_grad(): run()
    for h in hs: h.remove()
    return mx
