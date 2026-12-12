#!/bin/bash
# E-0025 board repeat: deployed BCall (Q-Pi39 head + x4dn3 HEF), 30 Language + 30 Robot-init frozen cells x seeds 5101 5207 5349, 180 episodes, one job at a time.
# Seed path: --reset-seed 5000 -> env.reset(seed=[5000+ep]) (scene reset = original cell); --seed S -> torch/np seeds (client side). Pi flow-noise rng is default_rng(0) at server start (not seeded by the client).
. /NAS/SJ/POSTECH/dl_imp/project/pi.env
K="-o BatchMode=yes -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST"
H=t2_ours_dagger3bcall_q39_pi_full.pt
mkdir -p /SSD/dl_imp_vla/rt/g380
RE=/NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py
grep -q "A.reset_seed" $RE || { echo "rt_eval_exp.py has no --reset-seed" > /SSD/dl_imp_vla/rt/g380.fail; exit 3; }
M=/SSD/dl_imp_vla/rt/g380/manifest.txt
scp -o BatchMode=yes -i $PI_KEY -P $PI_PORT /SSD/dl_imp_vla/handover/part1/$H $PI_USER@$PI_HOST:llm_cost/vla_rt/ < /dev/null
sha256sum /SSD/dl_imp_vla/handover/part1/$H /SSD/dl_imp_vla/handover/part1/x4dn3.hef | awk '{print $1, "local", $2}' > $M
sha256sum $RE | awk '{print $1, "runner", $2}' >> $M
ssh $K "sha256sum ~/llm_cost/vla_rt/$H ~/llm_cost/hefs/x4dn3.hef" < /dev/null | awk '{print $1, "pi", $2}' | sed 's#/home/[^/]*/#~/#' >> $M
# stop here if local and Pi hashes differ from the frozen deployment
[ "$(awk '$2=="local"{print $1}' $M | tr '\n' ' ')" = "$(awk '$2=="pi"{print $1}' $M | tr '\n' ' ')" ] || { echo "HASH MISMATCH local vs pi" > /SSD/dl_imp_vla/rt/g380.fail; exit 4; }
grep -q 8ecc2aec91f776a414f7828246f251192b5093e02c8d828dc9437e872041f1fa $M && grep -q e68560fc574f8286655c1ac2d9661bd1564d289148b5be5fb5b4d86c3070ec79 $M || { echo "HASH != FROZEN" > /SSD/dl_imp_vla/rt/g380.fail; exit 5; }
ssh $K 'cd ~/llm_cost && (NPU_SERVER_HOURS=7 setsid nohup ~/hailo-venv/bin/python npu_server.py x4dn3 > npu_server_e25.log 2>&1 < /dev/null &); sleep 10' < /dev/null
ssh $K "cd ~/llm_cost/vla_rt && (PI_SERVER_HOURS=7 setsid nohup ~/hailo-venv/bin/python pi_policy_server.py $H > pi_policy_server_e25.log 2>&1 < /dev/null &); sleep 20" < /dev/null
timeout 25200 ssh -o BatchMode=yes -o ServerAliveInterval=30 -i $PI_KEY -N -L 9912:127.0.0.1:9912 -p $PI_PORT $PI_USER@$PI_HOST & TUN=$!; sleep 5
cd /SSD/dl_imp_vla/rt; export PI_NAMES=/SSD/dl_imp_vla/rt/g339_names.json; export PI_HEAD=$H
RUN='/SSD/dl_imp_vla/rt_run_plus.sh "$@" > "$(echo "$@" | sed "s/.*--out //;s/json$/log/")" 2>&1'
cp g380.jobs g380.run.jobs
xargs -P 1 -L 1 sh -c "$RUN" _ < g380.run.jobs
ssh $K 'for n in pi_policy_server.py npu_server.py; do P=$(pgrep -f "^/home/team6/hailo-venv/bin/python $n"); [ -n "$P" ] && kill $P; done; rm -f ~/llm_cost/npu_server_e25.log ~/llm_cost/vla_rt/pi_policy_server_e25.log ~/llm_cost/vla_rt/t2_ours_dagger3bcall_q39_pi_full.pt; pgrep -fa "^/home/team6/hailo-venv" || echo pi servers stopped' < /dev/null
kill $TUN; sleep 3; date > /SSD/dl_imp_vla/rt/g380.done
