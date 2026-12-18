#!/bin/bash
# GPU liveness test: exit 0 if GPU $1 answers NVML, 1 if the container lost it (3 tries, 5 s apart). E38_FAKE_LOST=<file>: test hook, lost while the file exists.
for i in 1 2 3; do
  [ -n "$E38_FAKE_LOST" ] && [ -e "$E38_FAKE_LOST" ] && exit 1
  timeout 30 nvidia-smi -i ${1:-0} --query-gpu=index --format=csv,noheader >/dev/null 2>&1 && exit 0
  sleep 5
done; exit 1
