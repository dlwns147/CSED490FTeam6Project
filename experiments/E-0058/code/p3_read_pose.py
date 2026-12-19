# p3 pose swap read-out: per arm and init: success (evaluator log), pose before/after the injection (cm shift), first object lifted >= 2 cm, nearest bowl at the first close command
import json, re, collections
W = '/SSD/dl_imp_vla/work/E-0058'; pat = re.compile(r'task=5 episode=(\d+) success=(True|False)'); out = {}
for a in ('A_ours_none', 'B_ours_relpose', 'C_rel_none', 'D_rel_ourspose'):
    ok = {int(m.group(1)): m.group(2) == 'True' for m in pat.finditer(open(f'{W}/rel/p3_pose_{a}.log').read())}
    tr = {r['init']: r for r in map(json.loads, open(f'{W}/pose/trace_{a}.jsonl'))}; rows = []
    for i in range(10):
        r = tr[i]; sh = 100 * sum((x - y) ** 2 for x, y in zip(r['pose_before'], r['pose_after'])) ** .5
        fl = r['first_lift']['obj'] if r['first_lift'] else None; fc = r['first_close']['nearest'] if r['first_close'] else None
        rows.append(dict(init=i, ok=ok[i], inject_shift_cm=round(sh, 2), first_lift=fl, nearest_bowl_at_first_close=fc, close_step=r['first_close']['step'] if r['first_close'] else None, steps=r['steps']))
    out[a] = rows; print(a, f'{sum(ok.values())}/10', 'first lifted:', dict(collections.Counter(x['first_lift'] for x in rows)), 'nearest bowl at first close:', dict(collections.Counter(x['nearest_bowl_at_first_close'] for x in rows)), 'mean inject shift cm', round(sum(x['inject_shift_cm'] for x in rows) / 10, 2))
    print('   per init (ok, lifted):', ' '.join(f"{x['init']}:{int(x['ok'])},{(x['first_lift'] or '-').replace('akita_black_bowl_','b')}" for x in rows))
json.dump(out, open(f'{W}/p3_pose_read.json', 'w'))
