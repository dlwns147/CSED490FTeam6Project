# p5 Part 3: read-only listing of the deployed files on the Pi (size, sha256, mtime) for the identity check; run through board_py.sh (stdin; nothing written on the Pi).
import os, hashlib, glob, json, time
H = os.path.expanduser('~'); out = {}
def sha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 22), b''): h.update(b)
    return h.hexdigest()
pats = ['llm_cost/vla_rt/t2_ours_para_t_pi_full.pt', 'llm_cost/hefs/*.hef', 'llm_cost/npu_server.py', 'llm_cost/vla_rt/pi_policy_server.py', 'llm_cost/e43/*', 'llm_cost/*.json', 'llm_cost/*.npz']
for p in pats:
    for f in sorted(glob.glob(os.path.join(H, p))):
        if os.path.isfile(f): out[os.path.relpath(f, H)] = dict(size=os.path.getsize(f), sha256=sha(f), mtime=time.strftime('%Y-%m-%dT%H:%M', time.localtime(os.path.getmtime(f))))
print(json.dumps(out, indent=1))
