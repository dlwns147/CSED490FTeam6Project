#!/bin/bash
# Detached inside the dlimp container. Usage: run_stage.sh NAME "GPUS" K [gen_jobs extra args...]   (servers up, jobs, servers down; own stamps)
# Resumable: finished jsons are skipped; no servers if no TV / PI0 job is pending. EXIT 0 = every json present; 4 = GPU lost (marker
# out/NAME/GPU_LOST); 5 = jobs failed with the GPUs fine (out/NAME/FAILED_JOBS); 3 = servers not ready.
N=$1; GP=$2; K=$3; shift 3; W=/SSD/dl_imp_vla/work/E-0039; C=/NAS/SJ/POSTECH/dl_imp/project/experiments/E-0039/code; O=$W/out/$N; mkdir -p $O
echo "START $(date +%s) $(hostname) GPUS=$GP K=$K"
fin() { rm -f $W/out/$N.pid; echo "NJSON $(ls $O/*.json 2>/dev/null | wc -l) of $(wc -l < $W/out/$N.jobs)"; echo "EXIT $1 $(date +%s)"; exit $1; }
echo $$ > $W/out/$N.pid; for m in GPU_LOST; do [ -e $O/$m ] && mv $O/$m $W/out/$N.$m.$(date +%s); done
python3 $C/${E39_GEN:-gen_jobs.py} $W/out/$N.jobs --out-dir $O --gpus $(echo $GP | tr ' ' ',') --k $K "$@" || fin 2
for g in $GP; do bash $C/gpu_ok.sh $g || { echo "{\"time\": $(date +%s), \"gpu\": $g, \"note\": \"GPU lost before the start\"}" > $O/GPU_LOST; echo "GPU_LOST gpu $g before the start"; fin 4; }; done
NT=0; NP=0; while read -r l; do o=${l##*--out }; [ -s "$o" ] && continue; case "$l" in *"--rport 104"*) NP=$((NP+1)); NT=$((NT+1));; *"--policy remote"*) NT=$((NT+1));; esac; done < $W/out/$N.jobs
if [ $NT -gt 0 ]; then PG=""; [ $NP -gt 0 ] && PG="$GP"; bash $C/servers.sh stop; bash $C/servers.sh start "$GP" $K "$PG" || { bash $C/servers.sh stop; fin 3; }; fi
python3 $C/pool.py $W/out/$N.jobs; rc=$?
[ $NT -gt 0 ] && bash $C/servers.sh stop
[ $rc = 0 ] && [ $(ls $O/*.json | wc -l) != $(wc -l < $W/out/$N.jobs) ] && rc=6
fin $rc
