# p3 harness v1 shared: states from the replay files, observation / feature / command path of the incumbent head (policy.py), seeds as run_cell.py.
import sys, os, json, glob, numpy as np, torch
sys.path.insert(0, os.environ['E42CODE']); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W = '/SSD/dl_imp_vla/work/E-0042/p3work'; TR = '/SSD/dl_imp_vla/work/E-0042/out/full'; DEV = 'cuda:4'
CELLS = [685, 736, 744, 800, 817, 827, 877, 920, 934, 950, 971, 982, 1012, 1047, 1090]
TASK = {685: 'soup+tomato', 736: 'stove+moka', 744: 'stove+moka', 800: 'bowl-drawer', 817: 'bowl-drawer', 827: 'bowl-drawer', 877: 'book-caddy', 920: 'book-caddy',
        934: 'mug+pudding', 950: 'mug+pudding', 971: 'soup+cheese', 982: 'soup+cheese', 1012: 'soup+cheese', 1047: 'two-moka', 1090: 'mug-microwave'}
TASKS = sorted(set(TASK.values())); CH = slice(2, 8)  # committed chunk: plan[2:8] (a plan from the observation of step t is used from t+2; the next decision, 6 steps later, replaces it)
def desc_of(cell):
    from libero.libero import benchmark; return benchmark.get_benchmark_dict()['libero_10']().tasks[cell].language
def load_states():
    S = []
    for c in CELLS:
        z = np.load(f'{W}/pairs/c{c}.npz'); M = json.loads(str(z['meta']))
        for k, m in enumerate(M): S.append(dict(m, task=TASK[c], P=z['P'][k], C=z['C'][k], WP=z['WP'][k], WC=z['WC'][k], rs=z['rs'][k]))
    return S
def obs(h, pic, wr, rs):
    f = lambda k: __import__('policy').observation({'agentview': pic[k], 'robot0_eye_in_hand': wr[k]}, (rs[k][:3], rs[k][3:7], rs[k][7:9])); return f(0), f(1)
def seed_of(m, extra=0): return (m['seed'] * 100003 + m['t'] + extra)
def command(h, Z, st, seed): return h.sample(Z, st, 1, seed)[0][CH]  # (6, 7)
