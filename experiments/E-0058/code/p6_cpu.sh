#!/bin/bash
# p6: run a command CPU-only inside the actquant image with the project at /NAS/SJ/POSTECH/dl_imp/project and the SSD at /SSD. Usage: p6_cpu.sh <cmd...>
ROOT=/login2-data/leesangjun/SJ/POSTECH/dl_imp/project
singularity exec --cleanenv -B /data-store1/leesangjun/dl_imp_vla/ssd:/SSD -B $ROOT:/NAS/SJ/POSTECH/dl_imp/project --pwd /NAS/SJ/POSTECH/dl_imp/project /data-store1/leesangjun/dl_imp_vla/img/actquant_261212.sif "$@"
