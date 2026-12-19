# p5 Part 3: Pi file hashes (listing) against the host sources named by E-0043 board.sh files(); prints rows, writes JSON. Usage: p5_pi_compare.py PI_LISTING.json OUT.json
import sys, json, hashlib, os
E43 = '/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0043/code'; W = '/SSD/dl_imp_vla/work/E-0043/tv'
def sha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 22), b''): h.update(b)
    return h.hexdigest()
P = json.load(open(sys.argv[1])); rows = []
src = {'llm_cost/e43/pi_policy_server43.py': E43 + '/pi_policy_server43.py', 'llm_cost/e43/pi_tv_server43.py': E43 + '/pi_tv_server43.py', 'llm_cost/e43/tv_io.py': E43 + '/tv_io.py', 'llm_cost/e43/aux_rel.npz': W + '/aux_rel.npz', 'llm_cost/e43/aux_bc.npz': W + '/aux_bc.npz',
       'llm_cost/e43/tv_rel.onnx': '/SSD/dl_imp_vla/q_pi9/turbovla_decision_text.onnx', 'llm_cost/e43/tv_bc.onnx': '/SSD/dl_imp_vla/q_pi9_bc/turbovla_decision_text.onnx'}
pins = {'llm_cost/vla_rt/t2_ours_para_t_pi_full.pt': '6ff9e84f2926090eedf26a939f3a56e528e6cd9d1ff642206127f549fa8f18ac', 'llm_cost/hefs/x4dn3.hef': 'e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79'}
for k, v in sorted(P.items()):
    if k in src: h = sha(src[k]); rows.append(dict(pi=k, size=v['size'], match_host_source=(h == v['sha256']), host_size_equal=os.path.getsize(src[k]) == v['size'], sha256=v['sha256'][:16], source=src[k]))
    elif k in pins: rows.append(dict(pi=k, size=v['size'], match_pinned_E43_hash=(pins[k] == v['sha256']), sha256=v['sha256'][:16], source='pin in E-0043 board.sh start'))
rows.append(dict(note='expected but absent on the Pi', missing=[k for k in list(src) + list(pins) if k not in P]))
json.dump(rows, open(sys.argv[2], 'w'), indent=1)
for r in rows: print(r)
