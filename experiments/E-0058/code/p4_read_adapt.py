import json, sys, numpy as np
for ck in ('rel', 'bc'):
    d = json.load(open(f'/SSD/dl_imp_vla/work/E-0058/p4/adapt_{ck}.json')); R = d['rows']
    print(f'== {ck}: rows {len(R)}; weight hashes ours/ref/ref-fp32vision {d["hash_ours"]} {d["hash_ref"]} {d["hash_ref_fp32vis"]}; rt dtype {d["rt"].get("dtype")}')
    print(' text: stored vs live max abs (10 tasks):', max(x['tt'][0] for x in d['text']), ' masks equal:', all(x['kpm_eq'] and x['sam_eq'] for x in d['text']))
    print(' instruction in stored names (all rows):', all(r['desc_in_names'] for r in R))
    mx = lambda k, j=0: max(r[k][j] if isinstance(r[k], list) else r[k] for r in R)
    print(f' pictures raw-vs-runner max abs: {max(max(p[0] for p in r["pic_raw_vs_runner"]) for r in R)}; state max abs {mx("state_raw_vs_runner")}')
    print(f' floor ref vs itself {mx("floor_ref_vs_ref")}')
    print(f' normalised chunk, ours vs evaluator(fp32 as released, DINO bf16 autocast) same stored input: max {mx("ours_vs_ref_samein"):.2e}; mean-of-means {np.mean([r["ours_vs_ref_samein"][1] for r in R]):.2e}')
    print(f' normalised chunk, ours vs evaluator with vision fp32: max {mx("ours_vs_ref_vis32"):.2e}')
    print(f' ours (runner obs) vs evaluator on its own raw obs: max {mx("ours_vs_ref_raw"):.2e}')
    print(f' executed env actions ours vs evaluator: max {mx("env_ours_vs_ref"):.2e}; arm in normalised units {max(r["env_arm_norm_ours_vs_ref"] for r in R):.2e}; vs vis32 env {mx("env_ours_vs_vis32"):.2e}; gripper sign flips: evaluator {sum(r["grip_sign_diff"] for r in R)}, vis32 {sum(r["grip_sign_diff_vis32"] for r in R)} of {12*len(R)}')
    print(' per cell (task,init,t): ours-vs-eval norm-chunk max | env arm norm max | grip flips')
    for r in R: print(f'  {r["task"]},{r["init"]},{r["t"]}: {r["ours_vs_ref_samein"][0]:.2e} | {r["env_arm_norm_ours_vs_ref"]:.2e} | {r["grip_sign_diff"]}')
