# Site smoke: one LIBERO env reset + 5 steps with EGL rendering, and torch on the GPU (run with an asset venv python).
import numpy as np, torch
from libero.libero import benchmark, get_libero_path
from libero.libero.envs import OffScreenRenderEnv
import os
print("cuda", torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else "-")
suite = benchmark.get_benchmark_dict()["libero_spatial"]()
task = suite.get_task(0)
bddl = os.path.join(get_libero_path("bddl_files"), task.problem_folder, task.bddl_file)
env = OffScreenRenderEnv(bddl_file_name=bddl, camera_heights=128, camera_widths=128)
env.seed(0); obs = env.reset()
for _ in range(5): obs, r, d, _ = env.step(np.zeros(7))
print("sim ok", task.language, obs["agentview_image"].shape)
env.close()
