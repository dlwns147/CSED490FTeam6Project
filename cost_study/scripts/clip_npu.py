# Runs a Model Zoo CLIP image encoder on the Hailo-8L over labelled images and saves its embeddings.
import sys,os,time,glob,numpy as np
from PIL import Image
from hailo_platform import VDevice,HEF,ConfigureParams,HailoStreamInterface,InputVStreamParams,OutputVStreamParams,InferVStreams,FormatType
name,src,out=sys.argv[1:4]
hef=HEF(os.path.expanduser(f'~/llm_cost/hefs/{name}.hef'))
with VDevice() as dev:
    ng=dev.configure(hef,ConfigureParams.create_from_hef(hef,interface=HailoStreamInterface.PCIe))[0]
    iv=InputVStreamParams.make(ng,format_type=FormatType.UINT8); ov=OutputVStreamParams.make(ng,format_type=FormatType.FLOAT32)
    inp=hef.get_input_vstream_infos()[0]; H,W,C=inp.shape; print('input',inp.name,inp.shape,[ (o.name,o.shape) for o in hef.get_output_vstream_infos()],flush=True)
    fs=sorted(glob.glob(src+'/*')); E=[];names=[];T=[];Tp=[]
    with InferVStreams(ng,iv,ov) as pipe, ng.activate():
        for f in fs:
            t0=time.time(); im=Image.open(f).convert('RGB'); s=H/min(im.size); im=im.resize((round(im.width*s),round(im.height*s)),Image.BICUBIC)
            l,tp=(im.width-W)//2,(im.height-H)//2; a=np.array(im.crop((l,tp,l+W,tp+H)),dtype=np.uint8)[None]; t1=time.time()
            r=pipe.infer({inp.name:a}); t2=time.time()
            v=np.concatenate([np.asarray(x).reshape(-1) for x in r.values()]); E.append(v); names.append(os.path.basename(f)); T.append(t2-t1); Tp.append(t1-t0)
np.savez(out,E=np.stack(E),names=np.array(names),infer_s=np.array(T),pre_s=np.array(Tp),shape=np.array([H,W,C]))
print(name,'dim',E[0].shape,'median infer ms',1e3*np.median(T),'median preprocess ms',1e3*np.median(Tp),'norm',np.linalg.norm(E[0]))
