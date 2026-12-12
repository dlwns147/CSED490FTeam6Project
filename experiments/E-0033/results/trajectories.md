# Paired trajectories (summary from per-episode records; full per-step traces in results/full_raw/*.json rows[].tr)

## ours L0 succeeds, TurboVLA (stop-and-think 1.2 s) fails, F1 v15
- v15 task 0 ep 4
  - L0: ok=True phase=None t_lift=48 t_ok=66 steps=66 holds=1 n_dec=9 dmin=2.2cm disp_tgt(obs->act)=1.0cm disp@close=0.85cm
  - TV: ok=False phase=transport t_lift=298 t_ok=None steps=856 holds=576 n_dec=24 dmin=0.2cm disp_tgt(obs->act)=4.17cm disp@close=12.0cm
- v15 task 2 ep 1
  - L0: ok=True phase=None t_lift=95 t_ok=174 steps=174 holds=1 n_dec=22 dmin=0.3cm disp_tgt(obs->act)=0.83cm disp@close=0.86cm
  - TV: ok=False phase=transport t_lift=155 t_ok=None steps=856 holds=576 n_dec=24 dmin=0.6cm disp_tgt(obs->act)=2.24cm disp@close=13.72cm
- v15 task 4 ep 1
  - L0: ok=True phase=None t_lift=3 t_ok=122 steps=122 holds=1 n_dec=16 dmin=2.9cm disp_tgt(obs->act)=0.41cm disp@close=0.44cm
  - TV: ok=False phase=transport t_lift=3 t_ok=None steps=856 holds=576 n_dec=24 dmin=2.0cm disp_tgt(obs->act)=0.17cm disp@close=0.0cm
## TurboVLA succeeds, ours L0 fails, F1 v25
- v25 task 2 ep 0
  - L0: ok=False phase=transport t_lift=112 t_ok=None steps=281 holds=1 n_dec=35 dmin=1.5cm disp_tgt(obs->act)=0.89cm disp@close=1.57cm
  - TV: ok=True phase=None t_lift=176 t_ok=396 steps=396 holds=264 n_dec=11 dmin=0.5cm disp_tgt(obs->act)=3.89cm disp@close=15.68cm
- v25 task 2 ep 3
  - L0: ok=False phase=transport t_lift=27 t_ok=None steps=281 holds=1 n_dec=35 dmin=5.0cm disp_tgt(obs->act)=1.23cm disp@close=27.42cm
  - TV: ok=True phase=None t_lift=27 t_ok=462 steps=462 holds=312 n_dec=13 dmin=1.6cm disp_tgt(obs->act)=1.53cm disp@close=0.15cm
- v25 task 4 ep 1
  - L0: ok=False phase=transport t_lift=2 t_ok=None steps=281 holds=1 n_dec=35 dmin=2.4cm disp_tgt(obs->act)=0.15cm disp@close=Nonecm
  - TV: ok=True phase=None t_lift=2 t_ok=639 steps=639 holds=432 n_dec=18 dmin=3.0cm disp_tgt(obs->act)=1.81cm disp@close=0.0cm
