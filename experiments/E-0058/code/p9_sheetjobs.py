# E-0058 p9: sheet jobs = main.jobs lines of the chosen starts with --sheet. Usage: p9_sheetjobs.py WORK task:init ...
import sys, re
W = sys.argv[1]; S = set(sys.argv[2:]); out = []
for l in open(W + '/main.jobs'):
    t = re.search(r'--task (\d+)', l).group(1); i = re.search(r'--m_inits (\d+)', l).group(1); a = re.search(r'--arm (\w+)', l).group(1)
    if f'{t}:{i}' in S: out.append(l.strip().replace(f'{W}/main/{a}_pass_t{t}_i{i}.json', f'{W}/sheet/SH_{a}_t{t}_i{i}.json') + f' --sheet {W}/sheet/SH_{a}_t{t}_i{i}')
open(W + '/sheet.jobs', 'w').write('\n'.join(out) + '\n'); print(len(out), 'jobs')
