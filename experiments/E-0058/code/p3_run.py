# Released evaluator unchanged + INIT_OFF slice shim (as p2_rel_run.py) + the pose shim. Usage: p3_run.py GPU <evaluate.py args>
import sys, os, runpy, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import p3_pose_shim
from libero.libero.benchmark import Benchmark
OFF = int(os.environ.get('INIT_OFF', '0')); _o = Benchmark.get_task_init_states
Benchmark.get_task_init_states = lambda self, i: _o(self, i)[OFF:]
g = int(sys.argv[1]); torch.cuda.set_device(g); sys.argv = ['evaluate.py'] + sys.argv[2:]
runpy.run_path('/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/evaluate.py', run_name='__main__')
