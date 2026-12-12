#!/bin/bash
# on the Pi: choose up to 80 requests per family from dump_A.bin (seed//... family via sd), evenly spaced; then replay. Usage: replay_select.sh
cd ~/llm_cost/vla_rt
~/hailo-venv/bin/python - <<'P' > ~/llm_cost/e38/sel.txt
import os,struct,collections
FR=224*224*3; MSG=8+4*FR+64; REC=MSG+16; fn=os.path.expanduser('~/llm_cost/e38/dump_A.bin'); N=os.path.getsize(fn)//REC
fam=collections.defaultdict(list)
with open(fn,'rb') as f:
    for k in range(N):
        f.seek(k*REC+MSG); sd,ix=struct.unpack('<qq',f.read(16)); fam[(sd//1000003)-6100].append(k)
sel=[]
for fi in sorted(fam):
    v=fam[fi]; step=max(1,len(v)//80); sel+=v[::step][:80]
import sys; print(','.join(map(str,sel)),file=sys.stdout); print({k:len(v) for k,v in fam.items()},file=sys.stderr)
P
E38_ENC=hef E38_REPLAY=$HOME/llm_cost/e38/dump_A.bin E38_SEL=$(cat ~/llm_cost/e38/sel.txt) E38_REPLAY_OUT=$HOME/llm_cost/e38/replay_A.npy PI_SERVER_HOURS=1 ~/hailo-venv/bin/python pi_policy_server38.py t2_ours_para_t_pi_full.pt
