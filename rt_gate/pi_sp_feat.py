# On the Pi: runs saved frames through the compiled spatial encoder on the real chip and saves the outputs.
import sys,os,time,numpy as np
from hailo_platform import VDevice,HEF,ConfigureParams,HailoStreamInterface,InputVStreamParams,OutputVStreamParams,InferVStreams,FormatType
B=os.path.expanduser('~/llm_cost/tmp'); hef=HEF(os.path.expanduser('~/llm_cost/hefs/rn50sp.hef'))
with VDevice() as dev:
    ng=dev.configure(hef,ConfigureParams.create_from_hef(hef,interface=HailoStreamInterface.PCIe))[0]
    iv=InputVStreamParams.make(ng,format_type=FormatType.UINT8); ov=OutputVStreamParams.make(ng,format_type=FormatType.FLOAT32); i=hef.get_input_vstream_infos()[0]; o=hef.get_output_vstream_infos()[0]; print(i.name,i.shape,o.name,o.shape,flush=True)
    with InferVStreams(ng,iv,ov) as pipe, ng.activate():
        for n in ('test','calib'):
            x=np.load(f'{B}/{n}.npy',mmap_mode='r'); Y=[]; L=[]
            for k in range(0,len(x),32):
                a=np.array(x[k:k+32]); t=time.perf_counter(); r=pipe.infer({i.name:a})[o.name]; L.append((time.perf_counter()-t)/len(a)); Y.append(np.asarray(r).reshape(len(a),49,64).astype(np.float32))
            np.save(f'{B}/{n}_chip.npy',np.concatenate(Y)); print(n,len(x),'batch32 ms/frame',round(1e3*np.median(L),2),flush=True)
        for bs in (1,2,4):
            a=np.array(x[:bs]); pipe.infer({i.name:a}); L=[]
            for _ in range(40):
                t=time.perf_counter(); pipe.infer({i.name:a}); L.append(time.perf_counter()-t)
            print('batch',bs,'call ms',round(1e3*np.median(L),1),flush=True)
