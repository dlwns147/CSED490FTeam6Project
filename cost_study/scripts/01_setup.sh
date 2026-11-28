#!/bin/bash
# Build llama.cpp and fetch models/HEFs under ~/llm_cost. No system packages are installed.
R=$HOME/llm_cost; mkdir -p $R/models $R/hefs $R/results; cd $R
rm -f setup.done
python3 -m venv $R/venv && $R/venv/bin/pip -q install cmake
[ -d llama.cpp ] || git clone --depth 1 https://github.com/ggml-org/llama.cpp
git -C llama.cpp rev-parse --short HEAD > results/llama_cpp_commit.txt
$R/venv/bin/cmake -S llama.cpp -B llama.cpp/build -G Ninja -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON -DLLAMA_CURL=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_SERVER=OFF -DLLAMA_BUILD_TOOLS=ON
$R/venv/bin/cmake --build llama.cpp/build -j4 --target llama-bench llama-cli
ls -la llama.cpp/build/bin/
H=https://huggingface.co
get(){ [ -s models/$1 ] || curl -fL -m 3000 --retry 3 -o models/$1 "$H/$2"; ls -la models/$1; }
get qwen3-0.6b-q4km.gguf unsloth/Qwen3-0.6B-GGUF/resolve/main/Qwen3-0.6B-Q4_K_M.gguf
get llama32-1b-q4km.gguf bartowski/Llama-3.2-1B-Instruct-GGUF/resolve/main/Llama-3.2-1B-Instruct-Q4_K_M.gguf
get llama32-1b-q8.gguf bartowski/Llama-3.2-1B-Instruct-GGUF/resolve/main/Llama-3.2-1B-Instruct-Q8_0.gguf
get llama32-3b-q4km.gguf bartowski/Llama-3.2-3B-Instruct-GGUF/resolve/main/Llama-3.2-3B-Instruct-Q4_K_M.gguf
get lfm2-1.2b-q4km.gguf LiquidAI/LFM2-1.2B-GGUF/resolve/main/LFM2-1.2B-Q4_K_M.gguf
get llama31-8b-q4km.gguf bartowski/Meta-Llama-3.1-8B-Instruct-GGUF/resolve/main/Meta-Llama-3.1-8B-Instruct-Q4_K_M.gguf
Z=https://hailo-model-zoo.s3.eu-west-2.amazonaws.com/ModelZoo/Compiled/v2.14.0/hailo8l
for m in mobilenet_v2_1.0 resnet_v1_50 yolov8s vit_tiny vit_small vit_base; do [ -s hefs/$m.hef ] || curl -fL -m 600 -o hefs/$m.hef $Z/$m.hef; done
ls -la hefs; df -h ~ | tail -1
touch setup.done
