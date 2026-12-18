# Sanity 1, clean reference: E-0032's runner, unchanged, on the LIBERO-Plus fork's unperturbed scene of a cell with the cell's own instruction text.
# ref_clean.py <rt_eval_exp.py args>   (--task = the cell id; only the scene file of that task is replaced by the unperturbed one)
import sys, re, runpy
from libero.libero import benchmark as B
c = int(sys.argv[sys.argv.index('--task') + 1]); K = B.BENCHMARK_MAPPING['libero_10']; mk = K._make_benchmark
def patched(s):
    mk(s); t = s.tasks[c]; s.tasks[c] = t._replace(bddl_file=re.split(r'_table_\d|_tb_\d|_view_', t.name)[0] + '.bddl')
K._make_benchmark = patched
sys.argv[0] = '/NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py'; sys.path.insert(0, '/NAS/SJ/POSTECH/dl_imp/project/rt_gate'); runpy.run_path(sys.argv[0], run_name='__main__')
