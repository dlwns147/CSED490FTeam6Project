W=/SSD/dl_imp_vla/work/mainmv; cd $W/nd; C=/SSD/dl_imp_vla/work/E-0059b/experiments/E-0059/code/rt_eval_p4.py; X=/NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_pro MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
one(){ export XDG_RUNTIME_DIR=$(mktemp -d /tmp/xdg-nd-XXXX); s=$(date +%s); P4_NODRAW=$2 /SSD/dl_imp_vla/env_pro/bin/python -W ignore $1 --policy sp --ckpt $6 --dev cuda:$7 --nfe 4 $9 --d $4 --suite libero_$3 --belt rand --v 10 --rel 0.03 --grel 0.06 --task $5 --eps 1 --seed 5000 --init0 0 --trace 1 --out $W/nd/$8.json > $W/nd/$8.log 2>&1 < /dev/null; echo "$8 rc=$? $(( $(date +%s)-s ))s"; rm -rf $XDG_RUNTIME_DIR; }
S="--E 12 --mode sync"; Y="--E 8 --mode async"
one $C 1 spatial_object 24 1 t2_ours_para_t.pt 5 A_fast "$S" &
one $C 1 object_swap 24 3 t2_obj_dagger3bcall.pt 6 B_fast "$S" &
one $C 1 object_object 606 2 t2_obj_dagger3bcall.pt 7 C_fast "$S" &
one $C 1 10_object 24 4 t2_l10_dagger3bcall.pt 5 D_fast "$S" &
one $C 1 spatial_object 2 1 t2_ours_para_t.pt 6 E_fast "$Y" &
one $X 0 spatial_object 2 1 t2_ours_para_t.pt 6 E_old "$Y" &
one $C 1 10_object 2 4 t2_l10_dagger3bcall.pt 7 F_fast "$Y" &
one $X 0 10_object 2 4 t2_l10_dagger3bcall.pt 7 F_old "$Y" &
wait; echo ALLDONE
