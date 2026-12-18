# E-0043 p3: runtime identity of a policy, read from the running process (never from configuration): the device of every parameter and buffer of the loaded modules,
# the GPU name and UUID the CUDA runtime reports for it, and the sha256 of the checkpoint files that were loaded. Logging only: called once at load time.
import hashlib, os
def sha256(p, cache={}):
    if p not in cache:
        h = hashlib.sha256()
        with open(p, 'rb') as f:
            for b in iter(lambda: f.read(1 << 24), b''): h.update(b)
        cache[p] = h.hexdigest()
    return cache[p]
def identity(modules, files):
    """modules: loaded torch modules (or tensors); files: checkpoint paths that were loaded. -> dict(devices, device, gpu_index, gpu_name, gpu_uuid, ckpt_files, ckpt_sha256)"""
    import torch
    devs = set()
    for m in modules:
        ts = [m] if isinstance(m, torch.Tensor) else list(m.parameters()) + list(m.buffers())
        devs |= {str(t.device) for t in ts}
    dev = sorted(devs)[0] if len(devs) == 1 else 'mixed:' + ','.join(sorted(devs)); x = dict(devices=sorted(devs), device=dev, gpu_index=None, gpu_name=None, gpu_uuid=None)
    if len(devs) == 1 and dev.startswith('cuda'):
        i = torch.device(dev).index if torch.device(dev).index is not None else torch.cuda.current_device(); pr = torch.cuda.get_device_properties(i); x.update(gpu_index=i, gpu_name=pr.name, gpu_uuid=str(getattr(pr, 'uuid', None)))
        try:  # the uuid string of NVML, the one nvidia-smi prints
            import subprocess; x['gpu_uuid_nvml'] = subprocess.run(['nvidia-smi', '-i', str(i), '--query-gpu=uuid', '--format=csv,noheader'], capture_output=True, text=True, timeout=30).stdout.strip()
        except Exception: pass
    x['ckpt_files'] = {os.path.abspath(f): sha256(f) for f in files}; x['ckpt_sha256'] = '+'.join(x['ckpt_files'].values()); x['torch'] = torch.__version__; return x
