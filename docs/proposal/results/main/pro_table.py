# Table of the LIBERO-PRO moving-object runs on the Pi. usage: pro_table.py DIR [swap] (swapped positions are left out of the main table: user, 2026-12-20; pass swap to include them) (DIR holds {arm}_{suite}_{kind}_t{task}_r{round}.json)
# Success and median time to success (completions per minute dropped: user, 2026-12-19). Compares on the starts every listed policy has finished.
import sys,glob,os,json,re,statistics as S
D={}; MS={}
for f in glob.glob(sys.argv[1]+'/*_r?.json'):
    a,s,k,t,r=re.match(r'(\w+?)_(spatial|object|10)_(object|lan|swap)_t(\d)_r(\d)',os.path.basename(f)).groups()
    if k=='swap' and 'swap' not in sys.argv[2:]: continue
    for x in json.load(open(f))['rows']: D.setdefault(a,{})[(s,k,int(t),int(r))]=(bool(x['ok']),(x['t_ok'] or 0)/20); MS.setdefault(a,[]).append(x.get('dd') or x.get('ms'))
def line(a,c):
    v=[D[a][q] for q in c]; n=len(v); ok=[t for o,t in v if o]
    return f'{a:6s} {len(ok):3d}/{n:<3d} {100*len(ok)/n:5.1f}%  median {S.median(ok) if ok else float("nan"):5.1f} s'
arms=[a for a in('ours','turbo','smol') if a in D]; print({a:len(D[a]) for a in arms})
for grp in [arms[:i] for i in range(1,len(arms)+1)][-2:]:
    c=sorted(set.intersection(*[set(D[a]) for a in grp])); print('== starts finished by',grp,len(c))
    for nm,sel in [('all',lambda q:1)]+[(k,lambda q,k=k:q[1]==k) for k in('object','lan','swap')]+[('suite '+s,lambda q,s=s:q[0]==s) for s in('spatial','object','10')]:
        cc=[q for q in c if sel(q)]
        if cc: print(nm); [print('  ',line(a,cc)) for a in grp]
