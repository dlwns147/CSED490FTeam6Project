"""Step 1: hand-check one success, one failure and one reversal step by step (OURS), and recompute every episode's stay intervals from the columns."""
import sys, json, collections
sys.path.insert(0, 'probes_code/p6')
import numpy as np, p6_lib as L
CI = L.CI
out = open('results/probes/p6_out/handcheck.txt', 'w')
def P(*a): print(*a, file=out); print(*a)

# (a) recompute every OURS/PI0/TV/TV0/TV7 episode's intervals and releases from columns; compare with the recorded ones
tot = 0; bad = []
for arm in ['OURS', 'PI0', 'TV', 'TV0', 'TV7']:
    for kind in ('mov', 's0'):
        for u in L.load_arm(arm, kind):
            row = u['row']; st = np.array(row['st'], float); tr = np.array(row['tr'], float); tot += 1
            rl = L.release_steps(tr, row['z0'], row['t_lift']); br, acc = L.stay_recompute(st, tr, row['z0'], v0=row['m']['v'] > 0)
            rec_acc = row['stay']['acc'].get('3')
            okrel = rl == row['m']['ev']['rel']; okbr = br == [list(b) for b in row['stay']['breaks']][:len(br)]; nb_rec = len(row['stay']['breaks'])
            okacc = (acc == rec_acc) or (acc is None and rec_acc is None)
            if not (okrel and okbr and okacc): bad.append((arm, kind, u['task'], u['init'], u['ep'], 'rel_ok=%s' % okrel, 'breaks_ok=%s' % okbr, 'acc_ok=%s' % okacc, len(rl) - len(row['m']['ev']['rel'])))
P('recompute vs recorded over', tot, 'episodes: mismatches', len(bad), '; of which releases only', sum(1 for b in bad if b[5]=='rel_ok=False' and b[6]=='breaks_ok=True' and b[7]=='acc_ok=True'), '; breaks or acc', sum(1 for b in bad if b[6]!='breaks_ok=True' or b[7]!='acc_ok=True'), '; release-count diff values', dict(collections.Counter(b[8] for b in bad))); [P('  ', b) for b in bad[:12]]

def table(u, j0, j1):
    st = np.array(u['row']['st'], float); tr = np.array(u['row']['tr'], float)
    P('  j | grip_cmd(a_j) plate_y   bowl_y   e_ax   cmd_v  c_bg c_bp c_bt n_bp opening ez-bz | tr[j+1].bowl_y')
    for j in range(j0, j1):
        P('%4d | %5.1f   %8.4f %8.4f %7.4f %6.2f %3d %3d %3d %3d %7.4f %6.3f | %8.4f' % (j, tr[j, 7], st[j, CI['py']], st[j, CI['by']], st[j, CI['by']] - st[j, CI['py']], st[j, CI['cmd_v']], st[j, CI['c_bg']], st[j, CI['c_bp']], st[j, CI['c_bt']], st[j, CI['n_bp']], st[j, CI['opening']], st[j, CI['ez']] - st[j, CI['bz']], tr[j + 1, 2]))

def describe(u, att):
    row = u['row']
    P('episode', u['arm'], 'task', u['task'], 'init', u['init'], 'ep', u['ep'], 'ok', row['ok'], 't', row['t'], 'z0', row['z0'], 'recorded breaks', row['stay']['breaks'][:8], 'acc', row['stay']['acc'], 'dispatch/arrival steps', u['steps'][:8])
    for a in att[:12]:
        s = a.get('src_f'); P('  rel r=%d j_free=%s phase=%s dir=%s e_ax=%.3f D=%s src_f=%s stay=%s/%.2fs %s' % (a['r'], a.get('j_free'), a.get('phase_free'), a.get('dir'), a.get('e_ax', np.nan), '%.3f' % a['D'] if 'D' in a else None, (s['s'], s['i']) if s else None, a.get('stay_end'), a.get('stay_s', 0), a.get('hand_mode', '')))

U = L.load_arm('OURS', 'mov')
# success: first OURS success with a single clean placement
succ = [u for u in U if u['row']['ok']]; fail = [u for u in U if not u['row']['ok']]
cl = [u for u in succ if len(L.episode_attempts(u)) <= 2][0]
P('\n=== (b) SUCCESS ==='); att = L.episode_attempts(cl); describe(cl, att)
a = [x for x in att if x.get('stay_end') == 'ok'][0]; table(cl, a['r'] - 3, a['j_free'] + 4)
P('  passing window recorded', cl['row']['stay']['acc'], '-> stay interval j', a['stay_j0'], '..', a['stay_jend'], '; cmd_v over the window (every 10 steps):', [round(float(x), 2) for x in np.array(cl['row']['st'])[a['stay_j0']:a['stay_jend'] + 1:10, CI['cmd_v']]])
P('\n=== (c) FAILURE ===')
fu = [u for u in fail if any(x.get('stay_end') in ('table', 'air') for x in L.episode_attempts(u))][0]
att = L.episode_attempts(fu); describe(fu, att)
a = [x for x in att if x.get('stay_end') in ('table', 'air')][0]; table(fu, a['r'] - 3, a['stay_jend'] + 4)
P('\n=== (d) FAILURE ended by hand ===')
fh = [u for u in fail if any(x.get('stay_end') == 'hand' for x in L.episode_attempts(u))][0]
att = L.episode_attempts(fh); describe(fh, att); a = [x for x in att if x.get('stay_end') == 'hand'][0]; P('  hand info', a.get('hand_info'), 'push_dx', a['push_dx'], 'bridge_pass', a['bridge_pass']); table(fh, a['stay_jend'] - 4, a['stay_jend'] + 6)
P('\n=== (e) REVERSAL: a success whose placement is released within 0.5 s of a plate turn ===')
rv = None
for u in succ:
    for x in L.episode_attempts(u):
        if x.get('stay_end') == 'ok' and x.get('turn_between'): rv = (u, x); break
    if rv: break
u, x = rv; describe(u, L.episode_attempts(u)); st = np.array(u['row']['st'], float)
a_, b_ = x['stay_j0'], x['stay_jend']; table(u, x['src_f']['s'] - 3 if x['src_f'] else x['r'] - 6, x['j_free'] + 3)
rev = L.reversals(st[:, CI['cmd_v']]); P('  full reversals (a,b) in this episode', rev, '; passing window j', a_, '..', b_)
out.close()
