## 1 identity mark, task 984
marks(984,0): ['train(control head only):dagger_sp_canon (g376)', 'train:dagger_sp_para (g375, text table bcall_text_para)']
by hand, g375.jobs line: --task 984 --eps 1 --seed 5000 --init0 0 | --rec /SSD/dl_imp_vla/turbo_ft/dagger_sp_para/p_t984.npz
bcall_text_para dagger_sp_para has key 984: True ; g339 panel contains 984: False
marks(15,0): ['eval:g338(E-0001,E-0027)', 'eval:g339(E-0001,E-0006,E-0017)', 'eval:g340(?)', 'eval:g359(E-0006)', 'eval:g360(E-0006,E-0027)'] | marks(15,1): none (task 15 is a g339 panel Background variant: eval at init 0, dev at 40, E-0049 at its fresh init; hand: g339.jobs has --task 15 --init0 0 --eps 1)
## 2 paired cell task 167 ours g379 {'ep': 0, 'ok': False, 't': 282, 't_ok': None, 't_lift': 57}
## 2 paired cell task 167 BCall ref_g339 {'ep': 0, 'ok': True, 't': 90, 't_ok': 90, 't_lift': 56}
audit text: new lifted at step 57, failed after 280 actions; BCall lifted at 56, succeeded at 90 (t_ok counts ticks incl. 2 holds in the record)
## 3 interval code, cases with known answers (200000 draws)
a) all cells +1: expect point 1, base [1,1], family [1,1]: (1.0, array([1., 1.]), array([1., 1.]))
b) 6 of 10 base tasks +1 (every family): expect point 0.6; base cluster means 6 ones, 4 zeros: exact 2.5% quantile of Binomial(10,0.6)/10 follows
   exact lower 0.3 exact upper 0.9
   code: point 0.6 base interval [0.3 0.9] | family clusters all equal 0.6 -> expect family [0.6,0.6]: [0.6 0.6]
c) 2 of 10 base tasks +1: expect lower bound 0 (P(no good cluster)=0.9^10=0.349 > 0.025) code: [0.  0.5]
## 4 E-0029 pairs (ours - BCall board): point 0.07142857142857142 (+20 / -5 of 210); resample base tasks once [0.01376147 0.14220183] ; resample families once [0.01904762 0.13333333] (E-0029 audit: equal-family stratified bootstrap [+2.86,+11.43] points)
