# Connecting to the Raspberry Pi

How to log in to the team's Raspberry Pi 5, where things are on it, and how to use its Hailo-8L NPU from the GPU server (GS11). Checked 2026-11-10.

## The board

| | |
|---|---|
| Hostname | `csed490f` |
| Hardware | Raspberry Pi 5 Model B, 8 GB RAM, 4 cores, Hailo-8L NPU (PCIe) |
| OS | Raspberry Pi OS 12 (bookworm), kernel 6.12 |
| HailoRT | 4.20.0. HEF files must be compiled for this version (Dataflow Compiler 3.x, not 5.x) |
| Storage | 29 GB SD card, about 9 GB free (cleaned 2026-11-12) |
| Camera, microphone | None |

## Log in

```bash
ssh -i ~/.ssh/<PI_KEY> -p <PI_PORT> <PI_USER>@<PI_HOST>
```

- **User:** `<PI_USER>`, which can use `sudo`.
- **Port:** SSH listens on **<PI_PORT>**, not 22.
- **Key:** on GS11 the key is `/root/.ssh/<PI_KEY>`. Keep it private: don't copy it into this shared folder or a git repository. Anyone else on the team should ask for their own public key to be added to `~team6/.ssh/authorized_keys`.

To type just `ssh pi`, add this to `~/.ssh/config`:

```
Host pi
    HostName <PI_HOST>
    Port <PI_PORT>
    User <PI_USER>
    IdentityFile ~/.ssh/<PI_KEY>
```

**Copying files.** `scp` takes the port as a capital `-P`:

```bash
scp -P <PI_PORT> -i ~/.ssh/<PI_KEY> file.py <PI_USER>@<PI_HOST>:~/llm_cost/vla_rt/
rsync -av -e "ssh -p <PI_PORT> -i ~/.ssh/<PI_KEY>" dir/ <PI_USER>@<PI_HOST>:~/llm_cost/dir/
```

With the `ssh pi` entry these become `scp file.py pi:~/llm_cost/vla_rt/` and `rsync -av dir/ pi:~/llm_cost/dir/`.

## Python on the Pi

| Interpreter | Has | Use for |
|---|---|---|
| `~/hailo-venv/bin/python` | torch 2.4.1, numpy 1.24.2 | Policy and model code |
| `python3` (system) | `hailo_platform` 4.20.0 | Anything that opens the NPU, such as `npu_server.py` |
| `~/llm_cost/venv` | No numpy | Not useful for model code |

## Where things are

| Path | Contents |
|---|---|
| `~/llm_cost/` | All project work |
| `~/llm_cost/hefs/` | Compiled NPU models: `rn50sp.hef` (our spatial encoder) and `clip_resnet_50.hef` (Hailo Model Zoo, global-feature policy) |
| `~/llm_cost/vla_rt/` | Real-time policy scripts and weights: `pi_sp_e2e.py` (full spatial policy with the NPU), `pi_e2e2.py`, `pi_head2.py`, `npu_client.py`, `sp_pi.pt`, `sp_npu_map.npz` |
| `~/llm_cost/npu_server.py` | Serves NPU outputs over a local socket (see below) |
| `~/llm_cost/llama.cpp`, `models/` | LLM cost study. Only `llama32-1b-q4km.gguf` is left; Lab 7's Ollama model points to it |
| `~/lab6/` | Class lab files |

Copies of the scripts live in this folder: `rt_gate/` and `vla_gate/`.

## Use the NPU from GS11

The simulator runs on GS11, but the image encoder runs on the Pi's NPU. A small server on the Pi holds the chip, and an SSH tunnel carries frames to it and embeddings back.

**1. Start the server on the Pi.** The argument is the HEF name without `.hef`. It stops by itself after `NPU_SERVER_HOURS` (default 12).

```bash
ssh pi 'cd ~/llm_cost && NPU_SERVER_HOURS=5 nohup python3 npu_server.py rn50sp > npu_server.log 2>&1 &'
ssh pi 'tail -n 2 ~/llm_cost/npu_server.log'    # should print "ready"
```

**2. Open the tunnel on GS11.** The `timeout` closes it after 5 hours, so no process has to be stopped by hand.

```bash
timeout 18000 ssh -o BatchMode=yes -i ~/.ssh/<PI_KEY> -N -L 9911:127.0.0.1:9911 -p <PI_PORT> <PI_USER>@<PI_HOST> &
```

**3. Call it from Python on GS11.**

```python
from npu_client import NPU            # vla_gate/npu_client.py
npu = NPU(n=49*64*4)                  # n = reply size in bytes: 4 per float32 output
emb = npu.embed(frame_uint8_224x224x3).reshape(49, 64)
```

`n` must match the HEF's output: `49*64*4` for `rn50sp`, `1024*4` for `clip_resnet_50`. Each call sends one 224×224×3 `uint8` frame.

## Rules

- **Ask first** before installing anything system-wide or changing CPU settings (clock speed, governor).
- **Disk space.** Check `df -h /` before downloading. On 2026-11-12 we removed the finished cost-study models (four LLM and four VLM GGUFs, SmolVLA, eight Model Zoo HEFs; about 8.6 GB); all can be downloaded again. Don't delete other people's files, including the preinstalled Wolfram (5.2 GB), without asking.
- **One program on the NPU at a time.** While `npu_server.py` holds the chip, other NPU programs will probably fail to open it. Check with `pgrep -af npu_server`.
- **For timing runs,** keep the Pi otherwise idle and check temperature with `vcgencmd measure_temp`. Above about 80 °C it throttles.

## Troubleshooting

| Symptom | Cause, fix |
|---|---|
| `Connection refused` on port 22 | Use `-p <PI_PORT>` (`-P <PI_PORT>` for `scp`) |
| `Permission denied (publickey)` | Wrong key, or your key isn't in `authorized_keys` |
| `ModuleNotFoundError: torch` | Use `~/hailo-venv/bin/python`, not `python3` |
| `ModuleNotFoundError: hailo_platform` | Use system `python3` |
| Client hangs or `Connection refused` on 9911 | Server not running (check `npu_server.log`) or tunnel closed. Restart both |
| HEF won't load | Compiled with Dataflow Compiler 5.x; recompile with 3.x for HailoRT 4.20 |
