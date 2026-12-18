W=/SSD/dl_imp_vla/work/E-0031; G=$W/gl_nv; mkdir -p $W/out/img; . /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; export LIBERO_CONFIG_PATH=/SSD/dl_imp_vla/libero_cfg_plus TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 MAGICK_HOME=/SSD/dl_imp_vla/magick WAND_MAGICK_LIBRARY_SUFFIX="-7.Q16HDRI" LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/SSD/dl_imp_vla/magick/lib; cd /tmp
for T in 531 1208 463; do
 (/SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/code/imgdump.py $T $W/out/img/cpu_$T.npz 2>&1 | tail -1)
 (unset LIBGL_ALWAYS_SOFTWARE MESA_LOADER_DRIVER_OVERRIDE; export __EGL_VENDOR_LIBRARY_DIRS=$G/vendor LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$G/lib MUJOCO_EGL_DEVICE_ID=${E31_GPU:-0}; /SSD/dl_imp_vla/env_plus/bin/python -W ignore $W/code/imgdump.py $T $W/out/img/gpu_$T.npz 2>&1 | tail -1)
 /SSD/dl_imp_vla/env_plus/bin/python -I $W/code/imgcmp.py $W/out/img/cpu_$T.npz $W/out/img/gpu_$T.npz
done > $W/out/img/cmp.txt 2>&1
date > $W/out/img/done
