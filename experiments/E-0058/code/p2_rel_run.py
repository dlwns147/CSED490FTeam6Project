# Released evaluator, unchanged, plus ONE shim: INIT_OFF slices each task's init-state list (evaluator has no start index), so a task's 20 episodes can be split over processes. GPU = argv[1].
import sys, os, runpy, torch
from libero.libero.benchmark import Benchmark
OFF = int(os.environ.get('INIT_OFF', '0')); _o = Benchmark.get_task_init_states
Benchmark.get_task_init_states = lambda self, i: _o(self, i)[OFF:]
g = int(sys.argv[1]); torch.cuda.set_device(g); sys.argv = ['evaluate.py'] + sys.argv[2:]
runpy.run_path('/SSD/dl_imp_vla/baselines/turbovla/experiments/libero/evaluate.py', run_name='__main__')
