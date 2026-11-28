# Demonstration videos: the same LIBERO scene and moving-belt seed played by our on-board policy and the baselines, each at its
# deployment latency, side by side (third-person + wrist view per policy, step counter, gripper state, outcome).
#
# Every arm is one episode of the evaluation harness (rt_gate/rt_eval_exp.py) with --frames, so the videos show exactly what the
# reported success rates count. Remote baselines need their servers running (see run_demo.sh).
#
#   python make_demo.py --suite libero_spatial --task 0 --seed 5000 --v 10 --out demo_spatial_t0.mp4 [--arms ours,turbo_cpu,turbo_npu,pi05]
import argparse,json,os,subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
import imageio.v2 as imageio
a=argparse.ArgumentParser(); a.add_argument('--suite',default='libero_spatial'); a.add_argument('--task',type=int,default=0); a.add_argument('--seed',type=int,default=5000)
a.add_argument('--init0',type=int,default=0); a.add_argument('--v',type=float,default=10.0); a.add_argument('--belt',default='rand'); a.add_argument('--out',required=True)
a.add_argument('--arms',default='ours,turbo_cpu,turbo_npu,pi05'); a.add_argument('--every',type=int,default=2); a.add_argument('--dev',default='cuda:3')
a.add_argument('--turbo_port',type=int,default=10050); a.add_argument('--pi05_port',type=int,default=10450); a.add_argument('--work',default='/tmp/claude-0/-NAS-SJ/c84a52fb-5b5b-4328-a900-85a1a6b308c6/scratchpad/demo')
A=a.parse_args(); os.makedirs(A.work,exist_ok=True)
OURS={'libero_spatial':'t2_ours_dagger2_w512.pt','libero_object':'t2_obj_dagger2.pt','libero_goal':'t2_goal_dagger2.pt','libero_10':'t2_l10_dagger2.pt'}[A.suite]
# label, harness arguments (deployment latency in 50 ms steps: ours = board-measured 32-47 ms -> async delay 2 with 8 executed actions;
# TurboVLA CPU = 1.18 s measured on the Pi -> stop-and-think delay 24; TurboVLA with NPU vision = the 0.35 s estimate -> delay 7;
# pi0.5 = server at zero latency, the upper reference that cannot run on the board; SmolVLA = 30 s per decision on the Pi CPU)
ARMS={
 'ours':('Ours: 21M, Pi NPU+CPU, ~40 ms',f'--policy sp --ckpt {OURS} --E 8 --d 2 --mode async --nfe 4'),
 'turbo_cpu':('TurboVLA 216M, Pi CPU, 1.2 s',f'--policy remote --rport {A.turbo_port} --E 12 --d 24 --mode sync'),
 'turbo_npu':('TurboVLA 216M, NPU est. 0.35 s',f'--policy remote --rport {A.turbo_port} --E 12 --d 7 --mode sync'),
 'pi05':('pi0.5 3.6B, GPU server, 0 ms',f'--policy remote --rport {A.pi05_port} --E 5 --d 0 --mode sync'),
 'smol':('SmolVLA 450M, Pi CPU, 30 s',f'--policy smolvla --E 50 --d 600 --mode sync --wallcap 3000'),
}
common=f'--suite {A.suite} --belt {A.belt} --v {A.v} --rel 0.03 --grel 0.06 --task {A.task} --eps 1 --seed {A.seed} --init0 {A.init0} --dev {A.dev} --frames_every {A.every} --frames_wrist 1'
tiles=[]
for k in A.arms.split(','):
    lab,args=ARMS[k]; base=f'{A.work}/{A.suite}_t{A.task}_s{A.seed}_v{int(A.v)}_{k}'
    if not os.path.exists(base+'.npz'):
        cmd=f'/SSD/dl_imp_vla/rt_run_exp.sh {args} {common} --frames {base}.npz --out {base}.json'
        print('running',k,flush=True); subprocess.run(cmd,shell=True,stdout=open(base+'.log','w'),stderr=subprocess.STDOUT)
    z=np.load(base+'.npz'); r=json.load(open(base+'.json'))['rows'][0]
    tiles.append(dict(label=lab,fr=z['fr'],ok=bool(r['ok']),t_ok=r['t_ok'],t=r['t'],dd=r.get('dd')))
    print(k,'ok',r['ok'],'t',r['t'],'frames',len(z['fr']),flush=True)
try: font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16); small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
except Exception: font=small=ImageFont.load_default()
n=max(len(t['fr']) for t in tiles); H,W=tiles[0]['fr'].shape[1:3]; HB=46
def tile(t,i):
    f=t['fr'][min(i,len(t['fr'])-1)]; done=i>=len(t['fr'])-1; step=min(i,len(t['fr'])-1)*A.every
    img=Image.new('RGB',(W,H+HB),(20,20,20)); img.paste(Image.fromarray(f),(0,HB)); d=ImageDraw.Draw(img)
    d.text((8,4),t['label'],fill=(255,255,255),font=font)
    st=('SUCCESS at step %d'%t['t_ok'] if t['ok'] else 'FAILED (%d steps)'%t['t']) if done else 'step %d  (%.1f s sim time)'%(step,step*0.05)
    col=((80,220,120) if t['ok'] else (240,90,90)) if done else (200,200,200); d.text((8,25),st,fill=col,font=small)
    return np.asarray(img)
cols=2 if len(tiles)>2 else len(tiles); rows=(len(tiles)+cols-1)//cols
with imageio.get_writer(A.out,fps=20//A.every,codec='libx264',quality=7,macro_block_size=None) as w:
    for i in range(n+int(2*20/A.every)):   # hold the last frame ~2 s
        ims=[tile(t,i) for t in tiles]+[np.zeros_like(tile(tiles[0],0))]*(rows*cols-len(tiles))
        w.append_data(np.concatenate([np.concatenate(ims[r*cols:(r+1)*cols],1) for r in range(rows)],0))
print('wrote',A.out,flush=True)
