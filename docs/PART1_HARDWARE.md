# Part 1: hardware (3090 for one week + the Pi)

**Goal:** for each image encoder, find out how fast and how faithful it is on the real Hailo-8L chip. Then run the whole policy live on the Pi.

Your numbers become the x-axis of the headline figure in [README.md](CLAIMS.md). Part 2 trains and tests a policy at exactly the delay you measure.

```
 I send you            you compile (3090)          you measure (Pi)             you send back
 NAME_raw.onnx   ──►   NAME.hef  (~15-20 min)  ──►  speed + accuracy on chip ──►  NAME.hef, NAME_stats.json, NAME_chip.json
 NAME_test_ref.npy
```

## What you get

`handover/part1.tar` (about 994 MB, rebuilt 2026-11-12) is on GS11 at `/SSD/dl_imp_vla/handover/`. It contains:

| File | What it is |
|---|---|
| `rn50sp_raw.onnx` | The encoder already in use: CLIP ResNet-50 → 7×7 grid × 64 channels |
| `calib.npy` | 1,536 LIBERO frames (224×224, uint8), used to calibrate 8-bit quantization |
| `test.npy`, `NAME_test_ref.npy` | 512 held-out frames and the float (PyTorch) output of each encoder |
| `rn50l3_raw.onnx`, `rn50s160_raw.onnx`, `rn50x4_raw.onnx`, `calib160.npy`, `test160.npy` | The three new encoders (160-px frames for `rn50s160`) |
| `compile_hef.py` | ONNX → HEF, plus an accuracy check on the compiler's emulator |
| `chip_check.py` | On the Pi: speed and accuracy on the real chip |
| `pi_sp_e2e.py`, `sp_pi.pt`, `sp_npu_map.npz`, `npu_*.py`, `common.py` | The full policy on the Pi (starting point for the live loop) |

Logging in to the Pi and copying files: see [PI_ACCESS.md](PI_ACCESS.md).

## Day 1: reproduce the existing encoder end to end

```bash
# 1. compiler: Python 3.10 venv on the 3090 machine, wheel from lab6
python3.10 -m venv dfc && . dfc/bin/activate
pip install hailo_dataflow_compiler-3.34.0-py3-none-linux_x86_64.whl onnxsim    # 3.x, NOT 5.x (5.x rejects hailo8l)

# 2. compile (about 6 min optimizing + 14 min compiling)
cd part1 && python compile_hef.py rn50sp
#  -> {'emulator_err_over_var': 0.107, 'emulator_cos': 0.935, ...}   DONE ... 'hef_mb': 37.0

# 3. on the Pi
scp -P <PI_PORT> rn50sp.hef pi:~/llm_cost/hefs/          # or use the 'ssh pi' alias from PI_ACCESS.md
scp -P <PI_PORT> chip_check.py test.npy rn50sp_test_ref.npy pi:~/llm_cost/tmp_cc/
ssh pi 'cd ~/llm_cost/tmp_cc && python3 chip_check.py rn50sp'
```

You should get the numbers I measured on 2026-11-12:

```json
{ "batch1_ms_p50": 20.5, "batch2_ms_p50": 41.0, "chip_err_over_var": 0.107, "chip_cos": 0.935 }
```

How to read them:

- **`batch1_ms_p50`:** time for one camera frame. The policy uses two cameras, so 41 ms.
- **`chip_cos`:** how closely the 8-bit chip output matches PyTorch, where 1.0 is identical. At 0.935, closed-loop success did **not** drop (80-84% on the chip vs. 76-78% in PyTorch).

Remove `~/llm_cost/tmp_cc` afterwards to keep the card tidy (about 9 GB free).

## Days 2-4: encoder sweep

I export each encoder to ONNX with the same input and output contract: 224×224 RGB in, a grid × 64 channels out. You compile it and measure it.

| Name | Encoder | Expected | Why it matters |
|---|---|---|---|
| `rn50sp` | CLIP ResNet-50, 7×7 | done: 20.5 ms, cos 0.935 | the baseline point |
| `rn50l3` | ResNet-50 cut after layer 3, 14×14 | measured: 2.3× faster | does a smaller, sharper encoder help on moving objects? |
| `rn50s160` | ResNet-50 at 160×160 input, 5×5 | measured: **not** faster (the chip is limited by weight loading) | shows that resolution doesn't buy speed here |
| `rn50x4` | CLIP ResNet-50x4 at 224 px, 7×7 | about 2-3× slower | the "big end" of the curve |

Fill this table and send it back with the HEF files. I compiled two of them on GS11 to check the pipeline; please reproduce one of those to confirm your setup.

| Name | Compile OK? | ms / frame (p50, p95) | chip cos | emulator cos | HEF MB | notes |
|---|---|---|---|---|---|---|
| rn50sp | yes | 20.5 / 20.5 | 0.935 | 0.935 | 37 | |
| rn50l3 | yes (GS11) | 8.9 / 8.9 | 0.970 | 0.970 | 17 | measured 2026-11-12 |
| rn50s160 | yes (GS11) | 19.9 / 19.9 | 0.935 | 0.935 | 36 | no faster: same weights as rn50sp |
| rn50x4 | yes (GS11) | 57.2 / 57.2 | 0.952 | 0.952 | 95 | predicted 55-60 ms before measuring |
| **x4d** (distilled student) | yes (GS11) | 9.9 / 9.9 | 0.996 | 0.996 | 21 | best policy for the board: use with `x4si_pi.pt` |

If a model fails to compile or `chip_cos` is below about 0.9, try `python compile_hef.py NAME 3` (more optimization) before giving up, and note the error.

## Days 4-6: live loop on the Pi

Today's 60-74 ms assumes the previous frame was already encoded. Make that true with two threads: the chip encodes the newest frame while the CPU computes actions from the last features.

```python
# sketch: pi_live.py
latest = None                                   # newest features from the chip
def npu_thread():                               # runs continuously
    while running:
        f = camera.next()                       # no camera on the Pi: replay recorded frames at 20 Hz
        latest = (time.now(), encode_on_chip(f))
def control_loop():                             # 20 Hz
    while running:
        t, feat = latest
        actions = head(feat, state, instruction)        # NumPy head from pi_sp_e2e.py, 4 or 8 flow steps
        log(now - t)                            # age of the features when the action is ready = real latency
```

Measure and report:

- **Latency:** the age of the features when an action is ready, as p50, p95 and p99 over at least 1,000 decisions.
- **Loop timing:** how often the 50 ms control step is missed.
- **Power:** `vcgencmd pmic_read_adc` once per second; the sum of current × voltage over rails. Measure idle first, then running.
- **Temperature:** `vcgencmd measure_temp` at the start and end. Above about 80 °C the Pi throttles.

Expected: about 60 ms at 4 flow steps and 74 ms at 8. If it's much higher, the two threads are probably fighting over the CPU, so pin them with `taskset`.

## Recipe to run live (added 2026-11-13)

Simulation picked **`rn50x4` + self-imitation** as the best policy for the board (60% vs. 55% for the current one on moving objects, 3 seeds). It has the same 7×7 × 64 output as `rn50sp`, so `pi_sp_e2e.py` and the live-loop sketch work unchanged with two swaps:

| Swap | From | To |
|---|---|---|
| Encoder (already on the Pi) | `~/llm_cost/hefs/rn50sp.hef` | `~/llm_cost/hefs/x4d.hef` (9.9 ms/frame, distilled; same features as `rn50x4.hef`, 57.2 ms) |
| Head weights (already on the Pi) | `~/llm_cost/vla_rt/sp_pi.pt` | `~/llm_cost/vla_rt/x4si_pi.pt` |

For timing, the chip-to-PyTorch channel map (`sp_npu_map.npz`) doesn't matter. Two frames take about 115 ms on the chip, so expect **about 135 ms per decision** with 4 flow steps. That is delay 3, still inside the safe range found in simulation (the cliff starts above about 200 ms). **Please measure the real latency, how often the 50 ms step is missed, and power, for both `rn50sp` and `rn50x4`.**

## Which files to run live (updated 2026-11-18)

| Use | Encoder (on the chip) | Policy head | Notes |
|---|---|---|---|
| **recommended** | `x4dn3.hef` (9.6 ms) | `x4dn3si3v_pi_full.pt` (copied to the Pi 2026-11-19: `~/llm_cost/vla_rt/x4dn3si3v_pi_full.pt`) | same encoder and head size as below, one more self-imitation round: LIBERO-Spatial 5 cm/s 75 vs. 70; LIBERO-Object unchanged (94 / 75 / 74 vs. 96 / 72 / 74). Run it with **4 flow steps** (~45 ms; 2 steps lose 6.5 points at 10 cm/s, g93). Same timing as the previous head, checked on the Pi in the loop (2026-11-19: median 35 ms per decision, success 96 / 79% still / 5 cm/s vs. 98 / 81% for the previous head, n ≈ 45 per cell). **Camera caveat (Q20):** as good under 2% noise, but 6 points worse under 1.5 px blur on still objects (mostly one training seed); if the real camera is blurry (Q1), use the previous head |
| previous | `x4dn3.hef` (9.6 ms) | `x4dn3_pi_full.pt` | trained with noise; keeps object identity (LIBERO-Object 93 / 78 / 69) |
| do not use for varied objects | `x4dnb3.hef` (9.8 ms) | `x4dnb3_pi_full.pt` | robust to blur but cannot tell items apart (LIBERO-Object 30 / 18 / 12) |

Run with `pi_policy_server.py <policy file>` after `npu_server.py <encoder>`; see [rt_gate/pi_policy_server.py](../rt_gate/pi_policy_server.py).

## Rules

- The Pi is shared. Part 2 needs it only for short chip checks, so tell me when you're running timing tests and I'll stay off it.
- Ask before installing anything system-wide or changing CPU settings. Check `df -h /` before copying large files.
