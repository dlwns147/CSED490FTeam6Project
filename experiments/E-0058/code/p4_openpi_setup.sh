#!/bin/bash
# p4 Part 3: official openpi (clone at 215abfb) venv + official pi05_libero checkpoint again (as b_openpi_setup.sh); the uv cache is removed before the 12 GB download so the folder stays under 40 GB.
W=/SSD/dl_imp_vla/work/E-0058; cd $W/openpi_repo; git log -1 --format=%h; export UV_PROJECT_ENVIRONMENT=$W/openpi_venv GIT_LFS_SKIP_SMUDGE=1 UV_CACHE_DIR=$W/uv_cache OPENPI_DATA_HOME=$W/openpi_data
/opt/conda/bin/python3.11 -m venv $W/uv_boot && $W/uv_boot/bin/pip install -q uv && $W/uv_boot/bin/uv sync --python /opt/conda/bin/python3.11 2>&1 | tail -5; rc=${PIPESTATUS[0]}; echo "SYNC rc $rc"
rm -rf $W/uv_cache $W/uv_boot; du -sh $W
$W/openpi_venv/bin/python -c "
import os; os.environ['OPENPI_DATA_HOME']='$W/openpi_data'
from openpi.shared import download
p = download.maybe_download('gs://openpi-assets/checkpoints/pi05_libero'); print('CKPT', p)" 2>&1 | tail -3; du -sh $W
