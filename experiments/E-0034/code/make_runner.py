# Builds code/rt_eval_e34.py from E-0033's rt_eval_e33b.py: episode ends only at success or env step 1200 (no 280-action cap; holds count as env steps, t_ok = env step of first success).
src=open('experiments/E-0033/code/rt_eval_e33b.py').read()
o="maxs=env.call('_max_episode_steps')[0]; w=env.envs[0]; R=w._env.env; R.horizon=10**8"
assert src.count(o)==1
src=src.replace(o,o+"; maxs=10**9  # E-0034: no action cap; the loop is bounded by --wallcap (env steps incl. holds)")
open('experiments/E-0034/code/rt_eval_e34.py','w').write(src); print('ok')
