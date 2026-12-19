# p5: remove the files this call put on the Pi (~/llm_cost/e43), only if no server of ours / E-0059 runs there (pgrep), via board_py.sh stdin.
import os, shutil, subprocess
o = subprocess.run("pgrep -af 'npu_server|pi_policy|pi_tv_|hailortcli' | grep -v pgrep", shell=True, capture_output=True, text=True).stdout.strip()
if o: print('BUSY, left in place:', o[:200])
else:
    d = os.path.expanduser('~/llm_cost/e43'); n = sorted(os.listdir(d)) if os.path.isdir(d) else []; shutil.rmtree(d, ignore_errors=True); print('removed ~/llm_cost/e43:', n, '| exists now:', os.path.exists(d))
    s = os.statvfs(os.path.expanduser('~')); print('free MB', s.f_bavail * s.f_frsize // 2**20)
