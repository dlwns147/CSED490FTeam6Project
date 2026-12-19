#!/bin/bash
# p3 A.3: one change at a time from the passing release env (control = the frozen p2 run, OSMesa, mujoco 2.3.7, torch 2.3.1, same units). Tasks 0, 5, 8; inits 0-9 (slices of 5 for the slow OSMesa arms).
# egl: hardware EGL (renderer); mj337: mujoco 3.3.7 (newest for py3.9; ours is 3.8.1, not installable on py3.9); torch271: torch 2.7.1+cu126 and transformers 4.57.6 (ours).
W=/SSD/dl_imp_vla/work/E-0058; s=$(date +%s); echo "START $s $(hostname)"; n=0
for t in 0 5 8; do
  GL=egl bash $W/code/p3_rel_eval.sh $((4+n%4)) $t 10 p3_a3_egl_t$t bf16 > $W/rel/p3_a3_egl_t$t.out 2>&1 & n=$((n+1))
  for o in 0 5; do
    GL=osmesa OV=mj337 INIT_OFF=$o bash $W/code/p3_rel_eval.sh $((4+n%4)) $t 5 p3_a3_mj337_t${t}_o$o bf16 > $W/rel/p3_a3_mj337_t${t}_o$o.out 2>&1 & n=$((n+1)); sleep 2
    GL=osmesa OV=torch271 INIT_OFF=$o bash $W/code/p3_rel_eval.sh $((4+n%4)) $t 5 p3_a3_torch271_t${t}_o$o bf16 > $W/rel/p3_a3_torch271_t${t}_o$o.out 2>&1 & n=$((n+1)); sleep 2
  done
done
wait; e=$(date +%s); echo "EXIT 0 $e"
