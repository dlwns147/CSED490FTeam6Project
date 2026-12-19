# pose files for the task-5 swap: settled pose (p1) of the target bowl, per init, from our stack (p2b/ours_t5.json) and from the release env (p2b/relegl_t5.json)
import json
D = '/SSD/dl_imp_vla/work/E-0058/p2b'
for tag, f in (('ours', 'ours_t5.json'), ('rel', 'relegl_t5.json')):
    j = json.load(open(f'{D}/{f}')); tg = j['target']
    json.dump({i: {tg: u['p1'][tg]} for i, u in j['units'].items()}, open(f'{D}/pose_{tag}_t5.json', 'w')); print(tag, j['mujoco'], tg, len(j['units']))
