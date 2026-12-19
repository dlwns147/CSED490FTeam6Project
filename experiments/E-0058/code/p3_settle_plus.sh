#!/bin/bash
# p3 D1 question: the 18 on-the-ramekin cells of E-0059's used 210 (init 0), no policy, in our LIBERO-Plus env (env_plus, MuJoCo 3.8.1) and in the release env (relenv, MuJoCo 2.3.7, OSMesa) with the LIBERO-Plus package in front. Usage: p3_settle_plus.sh ours|rel
W=/SSD/dl_imp_vla/work/E-0058; T=173,185,191,431,432,797,1172,1182,1189,1549,1577,1996,2003,2023,2029,2324,2329,2344; export TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONNOUSERSITE=1 LP_NUM_THREADS=1 OMP_NUM_THREADS=1
if [ $1 = ours ]; then . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
  /SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/code/p3_settle_plus.py $W/p3_plus_ours.json 0 $T
elif [ $1 = relegl ]; then R=$W/relenv; G=/SSD/dl_imp_vla/work/E-0043/gl_nv; export LD_LIBRARY_PATH=$R/lib:$G/lib:/SSD/dl_imp_vla/gl/lib:/SSD/dl_imp_vla/magick/lib MUJOCO_GL=egl PYOPENGL_PLATFORM=egl EGL_PLATFORM=surfaceless __EGL_VENDOR_LIBRARY_DIRS=$G/vendor MUJOCO_EGL_DEVICE_ID=${2:-4} LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" PYTHONPATH=$W/ovp; cd /tmp
  $R/bin/python -W ignore $W/code/p3_settle_plus.py $W/p3_plus_relegl.json 0 $T
else R=$W/relenv; export LD_LIBRARY_PATH=$R/lib:/SSD/dl_imp_vla/magick/lib MUJOCO_GL=osmesa PYOPENGL_PLATFORM=osmesa LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" PYTHONPATH=$W/ovp; cd /tmp
  $R/bin/python -W ignore $W/code/p3_settle_plus.py $W/p3_plus_rel.json 0 $T; fi
