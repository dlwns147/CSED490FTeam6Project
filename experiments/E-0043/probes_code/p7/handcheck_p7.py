"""E-0043 probe p7 step 4b: hand check of one solved and one failed OURS episode (task 0), printing raw log rows next to the derived numbers."""
import sys, json, numpy as np
sys.path.insert(0, 'probes_code/p6'); sys.path.insert(0, 'probes_code/p7')
from p6_lib import load_arm, CI
from p7_lib import *
us = [u for u in load_arm('OURS', 'mov') if u['task'] == 0]
sel = {'solved': next(u for u in us if u['row']['ok']), 'failed': next(u for u in us if not u['row']['ok'])}
for nm, u in sel.items():
    row = u['row']; e = episode(row, u['task'], u['init'] + u['ep']); st = e['st']
    print(f"=== {nm}: task {u['task']} unit {e['unit']} ok {row['ok']} recorded t_ok {row['t_ok']} steps {e['steps']} ({e['steps']*DT:.2f} s); release cmds {row['m']['ev']['rel']}; breaks {row['stay']['breaks']}; acc3 {row['stay']['acc'].get('3')}")
    r1 = e['r1']; print(f"first release cmd r1={r1}; wsB={e['wsB']} (k = j+1, j = first step >= r1 with grip<=0 and opening>0.02); so ceiling time = {e['wsB']*DT:.2f} s vs recorded {e['steps']*DT:.2f} s")
    print('rows j, grip_cmd, opening, c_bg(hand), c_bp, c_bt(table), plate_y, bowl_y, vrel_step, upz, offset_cm  around r1..r1+8:')
    for j in range(r1 - 1, min(r1 + 8, len(st))): s = st[j]; print(f"  j={j} grip={s[CI['grip']]:+.0f} open={s[CI['opening']]:.3f} hand={s[CI['c_bg']]:.0f} bp={s[CI['c_bp']]:.0f} tab={s[CI['c_bt']]:.0f} py={s[CI['py']]:.4f} by={s[CI['by']]:.4f} vrel={s[CI['vrel_step']]:.4f} upz={s[CI['upz']]:.3f} off={feats(st,j)[2]:.2f}")
    for c in contact_windows(e)[:2]:
        a = c['jc'] - WIN; print(f"first contacts: stay {c['si']} start j0={c['j0']} contact jc={c['jc']} full={c['full']} window j={a}..{c['jc']-1}: {c['win']}")
        for j in (a, c['jc'] - 1, c['jc']): s = st[j]; print(f"  j={j} hand={s[CI['c_bg']]:.0f} vrel={s[CI['vrel_step']]:.4f} upz={s[CI['upz']]:.3f} off={feats(st,j)[2]:.2f}")
