# p5 Part 1: one start of the official openpi direct path (policy.infer, default settings), 20 recorded observations, noise from key (7,i) as p4 smoke. Usage (openpi venv): p5_direct.py GPU OUT.npz
import sys, os
os.environ['CUDA_VISIBLE_DEVICES'] = sys.argv[1]; os.environ['OPENPI_DATA_HOME'] = '/SSD/dl_imp_vla/work/E-0058/openpi_data'
import numpy as np, time
from openpi.training import config as _config; from openpi.policies import policy_config; from openpi_client import image_tools
Z = np.load('/SSD/dl_imp_vla/work/E-0058/b/timing_a_obs20.npz'); cfg = _config.get_config('pi05_libero'); CK = '/SSD/dl_imp_vla/work/E-0058/openpi_data/openpi-assets/checkpoints/pi05_libero'
P = policy_config.create_trained_policy(cfg, CK); H, D = cfg.model.action_horizon, cfg.model.action_dim; out = []
for i in range(len(Z['task'])):
    k = (7 * 100003 + i) % (2 ** 32); noise = np.random.default_rng(k).standard_normal((H, D)).astype(np.float32)
    ex = {'observation/image': image_tools.convert_to_uint8(image_tools.resize_with_pad(Z['img1'][i], 224, 224)), 'observation/wrist_image': image_tools.convert_to_uint8(image_tools.resize_with_pad(Z['img2'][i], 224, 224)), 'observation/state': np.asarray(Z['state'][i], np.float32), 'prompt': str(Z['task'][i])}
    out.append(np.asarray(P.infer(ex, noise=noise)['actions'], np.float32))
np.savez(sys.argv[2], chunks=np.stack(out)); print('done', np.stack(out).shape, flush=True)
