# Released evaluator, unchanged, started with the policy's default CUDA device set to GPU argv[1] (evaluate.py has no device flag). Usage: rel_run.py GPU <evaluate.py args>
import sys, runpy, torch
g = int(sys.argv[1]); torch.cuda.set_device(g); sys.argv = ['evaluate.py'] + sys.argv[2:]
runpy.run_path('/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/evaluate.py', run_name='__main__')
