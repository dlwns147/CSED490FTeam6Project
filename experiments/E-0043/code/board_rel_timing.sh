#!/bin/bash
# p2: released checkpoint on the Pi, FP32, 4 threads, same server; 61 real decisions parity + 20 min steady use (one request per 1.8 s). Runs in the dlimp container, GPU from CUDA_VISIBLE_DEVICES, from experiments/E-0043.
# Starts the board servers (board.sh start rel 1), fetches the board's logs (board.sh stop), removes everything from the Pi (board.sh clean).
. code/env.sh; W=/SSD/dl_imp_vla/work/E-0043/out; mkdir -p results/boardlogs_tv_rel
bash code/board.sh start rel 1 || { echo "start failed"; bash code/board.sh clean; exit 6; }
bash code/board.sh status
$PY code/tv_board_test.py rel cuda:1 results/tv_board_rel.json 20 0 > results/boardlogs_tv_rel/test.out 2>&1; rc=$?
bash code/board.sh stop; cp -r $(ls -dt $W/boardlogs/*/ | head -1). results/boardlogs_tv_rel/ ; bash code/board.sh clean
exit $rc
