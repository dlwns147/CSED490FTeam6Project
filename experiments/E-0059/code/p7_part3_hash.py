# E-0059 p7 part 3: sha256 of every file the run loads (host side, Pi side listed from p5's preflight and loaded-file records); directory trees hashed by sorted relative path + file hash.
import os,sys,json,hashlib
R='/NAS/SJ/POSTECH/dl_imp/project/'; S='/SSD/dl_imp_vla/'; H='/SSD/huggingface/'; W='/SSD/dl_imp_vla/work_e59p7/'
def sha(f):
    h=hashlib.sha256()
    with open(f,'rb') as g:
        for b in iter(lambda:g.read(1<<24),b''): h.update(b)
    return h.hexdigest()
def tree(d):
    h=hashlib.sha256(); n=0; sz=0
    for root,_,fs in sorted(os.walk(d,followlinks=True)):
        for f in sorted(fs):
            p=os.path.join(root,f); h.update(os.path.relpath(p,d).encode()+sha(p).encode()); n+=1; sz+=os.path.getsize(p)
    return dict(tree_sha256=h.hexdigest(),files=n,bytes=sz)
F={'ours_host_head_ckpt':S+'ckpt/t2_ours_para_t.pt','ours_board_head_file_old_250':S+'handover/part1/t2_ours_para_t_pi_full.pt','ours_board_head_file_530_built':W+'t2_ours_para_t_pi_full_530.pt','ours_hef_x4dn3':S+'handover/part1/x4dn3.hef','ours_npu_server.py':S+'handover/part1/npu_server.py','ours_common.py':S+'handover/part1/common.py','ours_npu_client.py':S+'handover/part1/npu_client.py',
 'ours_x4dn3_test_ref':S+'handover/part1/x4dn3_test_ref.npy','ours_channel_map_sp_npu_map':S+'sp_npu_map.npz','ours_channel_map_npu_map':S+'npu_map.npz','ours_pca_x4dn3':S+'feat/x4dn3_pca.npz','ours_pi_names_g339':S+'rt/g339_names.json','ours_pi_names_530':R+'experiments/E-0059/results/probes/p7/names530.json','ours_text_table_530_npz':R+'experiments/E-0059/results/probes/p4/text_ours_extended.npz',
 'repo_rt_gate_pi_policy_server.py':R+'rt_gate/pi_policy_server.py','p7_pi_policy_server_p7.py':R+'experiments/E-0059/code/pi_policy_server_p7.py','p7_noise_rule.py':R+'experiments/E-0059/code/noise_rule.py','p7_harness_rt_eval_p7.py':R+'experiments/E-0059/code/rt_eval_p7.py','p5_harness_rt_eval_p5.py':R+'experiments/E-0059/code/rt_eval_p5.py','train_sp.py':R+'vla_gate/train_sp.py',
 'rival_ckpt_turbo_bcall.pth':S+'turbo_ft/turbo_bcall.pth','rival_onnx':S+'q_pi9_bc/turbovla_decision_text.onnx','rival_pi_turbovla_server.py':S+'q_pi9_bc/pi_turbovla_server.py','rival_ref.npz':S+'q_pi9_bc/ref.npz','rival_text.npz':S+'q_pi9_bc/text.npz','rival_text_index.json':S+'q_pi9_bc/text_index.json','rival_stats_libero_all4':S+'baselines/turbovla/experiments/libero/configs/libero_all4_stats.json','rival_serve_turbovla_pi.py':R+'baselines/serve_turbovla_pi.py','rival_p3_relay.py':R+'experiments/E-0059/code/p3_relay.py','sim_renv.sh':S+'renv.sh','sim_libero_config':S+'libero_cfg_plus/config.yaml','sim_task_text_p3_recovered_table':R+'experiments/E-0059/results/probes/p3/text_rival_recovered.npz'}
out={k:(dict(path=f.replace(R,'').replace(S,'ssd:'),sha256=sha(f),bytes=os.path.getsize(f)) if os.path.isfile(f) else dict(path=f,missing=True)) for k,f in F.items()}
T={'rival_dinov3_dir':H+'local/dinov3-vitb16-arch','rival_bert_dir':H+'google-bert/bert-base-uncased','rival_turbovla_package':S+'baselines/turbovla/turbovla'}
for k,d in T.items(): out[k]=dict(path=d.replace(S,'ssd:'),**tree(d)) if os.path.isdir(d) else dict(path=d,missing=True)
json.dump(out,open(R+'experiments/E-0059/results/probes/p7/part3_hashes.json','w'),indent=1); print(json.dumps({k:(v.get('sha256','')[:12] or v.get('tree_sha256','')[:12]) if not v.get('missing') else 'MISSING' for k,v in out.items()},indent=0))
