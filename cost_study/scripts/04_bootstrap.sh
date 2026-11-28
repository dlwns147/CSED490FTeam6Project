#!/bin/bash
# Round 3 setup: multimodal CLI, small VLMs, CLIP encoders for the NPU. No system or CPU settings are changed.
set -u
R=~/llm_cost; cd $R; rm -f boot3.done
cmake --build llama.cpp/build --target llama-mtmd-cli llama-batched-bench -j4 > boot3_build.log 2>&1; echo build $? 
mkdir -p vlm hefs
hf(){ [ -s vlm/$2 ] || curl -sfL --retry 3 -o vlm/$2 https://huggingface.co/$1/resolve/main/$2; echo $2 $?; }
hf ggml-org/SmolVLM2-256M-Video-Instruct-GGUF SmolVLM2-256M-Video-Instruct-Q8_0.gguf
hf ggml-org/SmolVLM2-256M-Video-Instruct-GGUF mmproj-SmolVLM2-256M-Video-Instruct-Q8_0.gguf
hf ggml-org/SmolVLM2-500M-Video-Instruct-GGUF SmolVLM2-500M-Video-Instruct-Q8_0.gguf
hf ggml-org/SmolVLM2-500M-Video-Instruct-GGUF mmproj-SmolVLM2-500M-Video-Instruct-Q8_0.gguf
hf LiquidAI/LFM2-VL-450M-GGUF LFM2-VL-450M-Q8_0.gguf
hf LiquidAI/LFM2-VL-450M-GGUF mmproj-LFM2-VL-450M-Q8_0.gguf
hf LiquidAI/LFM2.5-VL-1.6B-GGUF LFM2.5-VL-1.6B-Q4_K_M.gguf
hf LiquidAI/LFM2.5-VL-1.6B-GGUF mmproj-LFM2.5-VL-1.6b-Q8_0.gguf
B=https://hailo-model-zoo.s3.eu-west-2.amazonaws.com/ModelZoo/Compiled/v2.14.0/hailo8l
for m in clip_resnet_50 clip_resnet_50x4 clip_vit_b_16; do [ -s hefs/$m.hef ] || curl -sf --retry 3 -o hefs/$m.hef $B/$m.hef; echo $m $?; done
df -h / | tail -1; ls -la vlm hefs
date > boot3.done
