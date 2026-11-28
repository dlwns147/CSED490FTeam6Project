# Velocity-level ("logit-level") teacher queries for on-policy flow distillation (P-V2, QUEUE 2026-11-26), used by serve_pi05.py.
# A request {'vel': True, images, state, task, 'xs': (K,16,7) float32, 'ts': (K,) float32, 'seed': int} returns
#   v     (K,16,7): pi0.5's velocity field at the query points, first 16 steps x 7 action dims, in pi0.5's normalised action space
#                   (MEAN_STD, see below) and pi0.5's time convention (t = 1 noise, t = 0 data; x_t = t n + (1 - t) a;
#                   v = dx/dt = n - a, integrated with dt < 0);
#   a     (16,7):  pi0.5's own clean sample (normalised) from noise drawn with `seed`, which also fills the rest of each 50 x 32 query
#                  (steps 16-49 and the padded dims) as t n + (1 - t) a, i.e. the teacher's own path at that time;
#   chunk (50,7):  the same sample in environment units (the usual DAgger label), so one call gives token- and logit-level labels;
#   mean, std (7,): the action statistics that define the normalised space. NOTE: the config says QUANTILES, but the checkpoint's saved
#                   post-processor uses MEAN_STD for actions (verified: post(0) = mean, post(+-1) = mean +- std), so z = (a - mean) / std.
import copy,numpy as np,torch
from lerobot.policies.pi05.modeling_pi05 import make_att_2d_masks
from lerobot.utils.constants import OBS_LANGUAGE_TOKENS,OBS_LANGUAGE_ATTENTION_MASK
def action_norm(post):
    st=[x for x in post.steps if hasattr(x,'_tensor_stats')][0]; mode=str([v for k,v in st.norm_map.items() if 'ACTION' in str(k)][0])
    assert 'MEAN_STD' in mode, mode
    S=st._tensor_stats['action']; return np.asarray(S['mean'].cpu(),np.float32),np.asarray(S['std'].cpu(),np.float32)
@torch.no_grad()
def teacher_vel(pol,pre,post,m,dev):
    b={k:torch.from_numpy(v).permute(2,0,1)[None].float().div(255) for k,v in m['images'].items()}
    b['observation.state']=torch.from_numpy(m['state'])[None]; b['task']=[m['task']]; b=pre(b)
    M=pol.model; images,img_masks=pol._preprocess_images(b); tokens,masks=b[OBS_LANGUAGE_TOKENS],b[OBS_LANGUAGE_ATTENTION_MASK]
    pe,ppm,pam=M.embed_prefix(images,img_masks,tokens,masks); p2=make_att_2d_masks(ppm,pam); pos=torch.cumsum(ppm,dim=1)-1
    M.paligemma_with_expert.paligemma.language_model.config._attn_implementation='eager'
    _,pkv=M.paligemma_with_expert.forward(attention_mask=M._prepare_attention_masks_4d(p2),position_ids=pos,past_key_values=None,inputs_embeds=[pe,None],use_cache=True)
    g=torch.Generator(device=dev).manual_seed(int(m.get('seed',0)))
    n=torch.randn((1,M.config.chunk_size,M.config.max_action_dim),generator=g,device=dev,dtype=torch.float32)
    S=M.config.num_inference_steps; dt=-1.0/S; x=n.clone()
    for s in range(S): x=x+dt*M.denoise_step(prefix_pad_masks=ppm,past_key_values=pkv,x_t=x,timestep=torch.full((1,),1.0+s*dt,device=dev))
    a=x; out=dict(a=a[0,:16,:7].float().cpu().numpy(),chunk=post(a[:,:,:7]).float().cpu().numpy()[0])
    if m.get('xs') is not None:
        xs=torch.as_tensor(np.asarray(m['xs'],dtype=np.float32),device=dev); ts=torch.as_tensor(np.asarray(m['ts'],dtype=np.float32),device=dev); K=len(ts)
        X=ts[:,None,None]*n+(1-ts[:,None,None])*a; X[:,:16,:7]=xs
        pk=copy.deepcopy(pkv); pk.batch_repeat_interleave(K)
        V=M.denoise_step(prefix_pad_masks=ppm.repeat(K,1),past_key_values=pk,x_t=X,timestep=ts)
        out['v']=V[:,:16,:7].float().cpu().numpy()
    return out
