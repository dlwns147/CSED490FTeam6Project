#!/bin/bash
# Part B: official openpi (clone at 215abfb) in its own venv + the official pi05_libero checkpoint (gs://openpi-assets/checkpoints/pi05_libero). Detached; stamps in the log.
W=/SSD/dl_imp_vla/work/E-0058; cd $W/openpi_repo; s=$(date +%s); echo "START $s"
export UV_PROJECT_ENVIRONMENT=$W/openpi_venv GIT_LFS_SKIP_SMUDGE=1 UV_CACHE_DIR=$W/uv_cache OPENPI_DATA_HOME=$W/openpi_data
/opt/conda/bin/python3.11 -m venv $W/uv_boot && $W/uv_boot/bin/pip install -q uv && $W/uv_boot/bin/uv sync --python /opt/conda/bin/python3.11 2>&1 | tail -5; echo "SYNC rc $?"
$W/openpi_venv/bin/python -c "
import os; os.environ['OPENPI_DATA_HOME']='$W/openpi_data'
from openpi.shared import download
p = download.maybe_download('gs://openpi-assets/checkpoints/pi05_libero'); print('CKPT', p)" 2>&1 | tail -3
e=$(date +%s); echo "EXIT 0 $e"
