# P-PRO (QUEUE 2026-11-27 14:29): memorisation index for --initpos runs. At the first close command, is the hand (xy) nearer the
# target's ORIGINAL position p0 (memorised layout) than its displaced position p1?   python pro_mem.py g238/oursSp_pro8 [...]
import sys,json,glob,numpy as np
R='/SSD/dl_imp_vla/rt/'
for pat in sys.argv[1:]:
    E=[]
    for f in sorted(glob.glob(R+pat+'_sc*_t*.json')):
        for r in json.load(open(f))['rows']:
            ip=r.get('initpos') or {}; fc=r.get('first_close')
            if not ip.get('u') or fc is None: E.append((r['ok'],None,None,None)); continue
            tr={x[0]:x for x in r['tr']}; h=np.array(tr[fc['t']][4:6]); p0,p1=np.array(ip['p0']),np.array(ip['p1'])
            E.append((r['ok'],float(np.linalg.norm(h-p0)<np.linalg.norm(h-p1)),float(np.linalg.norm(h-p0)),float(np.linalg.norm(h-p1))))
    moved=[e for e in E if e[1] is not None]; fail=[e for e in moved if not e[0]]
    print(f"{pat}: n {len(E)}, success {100*np.mean([e[0] for e in E]):.1f}, moved+closed {len(moved)}; first close nearer OLD position: "
          f"{100*np.mean([e[1] for e in moved]) if moved else float('nan'):.1f}% (failures {100*np.mean([e[1] for e in fail]) if fail else float('nan'):.1f}%, n {len(fail)}); "
          f"median hand-new {100*np.median([e[3] for e in moved]) if moved else float('nan'):.1f} cm, hand-old {100*np.median([e[2] for e in moved]) if moved else float('nan'):.1f} cm")
